package ai.forma.app

import android.content.Context
import androidx.annotation.DrawableRes
import ai.forma.assessment.ExerciseSpec
import ai.forma.assessment.SpecLoader
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.util.UUID

/**
 * What the exercise list and the settings screen show.
 *
 * Every field is read from the specification file rather than written into
 * the application, which is the claim those two screens are making. If a
 * fault is added to a file, the count on the list changes with no code
 * touched here.
 */
data class ExerciseEntry(
    val asset: String,
    val spec: ExerciseSpec,
) {
    val displayName get() = spec.displayName
    val version get() = spec.version
    val faultCount get() = spec.faults.size
    val isHold get() = spec.repDriver.reports.type == "duration"
    val kind get() = if (isHold) "Hold" else "Repetitions"

    /**
     * The photograph shown before the set.
     *
     * Keyed by the specification's id, and the only place in the client that
     * has to know an exercise by name. A picture cannot be generated from a
     * measurement rule, so this is where the data-driven claim stops, and
     * FR-19 AC3 names the boundary rather than leaving it to be found.
     *
     * Null where there is no photograph of that exercise. Showing another
     * exercise's picture instead would be the product guessing, which is the
     * one thing FR-27 says it does not do, and a trainee reading a squat
     * photograph above a lunge is worse served than one reading none. The
     * screen builds its row with `listOfNotNull`, so an absence costs the
     * illustration and nothing else.
     *
     * These replaced line drawings. The drawings were built to show the line
     * each rule measures against, which is a good thing for a diagram to do
     * and not what somebody about to train wants to look at.
     */
    @get:DrawableRes
    val figure: Int?
        get() = when (spec.id) {
            "bodyweight-squat" -> R.drawable.fig_squat
            "push-up" -> R.drawable.fig_pushup
            "plank" -> R.drawable.fig_plank
            else -> null
        }

    /**
     * A second photograph, where one position does not describe the movement.
     *
     * The push-up is the case: the top and the bottom are different shapes
     * and the fault is about the line held between them, so a single frame
     * of either one teaches half of it. The squat and the plank each have
     * one position worth showing.
     */
    @get:DrawableRes
    val figureSecond: Int?
        get() = if (spec.id == "push-up") R.drawable.fig_pushup_b else null

    /**
     * Who took the photograph, where it came from and under what licence.
     *
     * Null where none is owed, which is the push-up: that frame is from the
     * project's own recordings. The plank is CC BY and the credit is a
     * condition of using it at all, so it is rendered with the picture
     * rather than filed somewhere a reader would have to go looking.
     */
    val figureCredit: String?
        get() = when (spec.id) {
            "bodyweight-squat" -> "Photo: Matt Moloney, StockSnap (CC0)"
            "plank" -> "Photo: nenadstojkovicart, Flickr (CC BY 2.0)"
            else -> null
        }

    /**
     * What this exercise watches for, in the trainee's words.
     *
     * Built from the cue each fault speaks rather than from a table here, so
     * it cannot fall out of step with what they will actually hear. A version
     * number told them nothing; the correction they might get tells them what
     * the app is for.
     */
    val checks: String
        get() {
            val lines = spec.faults.mapNotNull { spec.cues[it.code]?.text?.trimEnd('.') }
            return if (lines.isEmpty()) "No corrections yet"
            else "Listens for: " + lines.joinToString("  ·  ")
        }
}

/**
 * Whether the trainee still wants the guide before a set.
 *
 * Per exercise, not per app: someone who knows the squat may still want the
 * plank explained. Nothing else is stored here, and the default is to show
 * it, so a cleared install starts by explaining itself.
 */
object GuidePrefs {
    private const val FILE = "forma"

    private fun prefs(context: Context) =
        context.getSharedPreferences(FILE, Context.MODE_PRIVATE)

    fun hidden(context: Context, specId: String): Boolean =
        prefs(context).getBoolean("guide_hidden_" + specId, false)

    fun setHidden(context: Context, specId: String, hidden: Boolean) {
        prefs(context).edit().putBoolean("guide_hidden_" + specId, hidden).apply()
    }
}

object Catalog {
    private var cache: List<ExerciseEntry>? = null

    /**
     * Every exercise specification the build put in the assets.
     *
     * Nothing here names an exercise, which is what FR-19 AC1 requires. The
     * assets root is `docs/specs` as the build file wires it, so a
     * specification authored there is offered on the next build with nothing
     * else touched and no list to remember.
     *
     * Files that are not exercise specifications sit in the same directory.
     * They are excluded by failing to load rather than by a list kept here:
     * `SpecLoader` rejects anything without the eight blocks, which is the
     * same check that keeps a malformed specification away from a trainee.
     * Using it for both means there is one definition of what an exercise
     * file is, and it is the one the evaluator enforces.
     *
     * The order is read from the specifications too. Counted movements come
     * before holds and each group is alphabetical, which is a property of
     * what the exercises are rather than of the order someone listed them in.
     */
    fun load(context: Context): List<ExerciseEntry> {
        cache?.let { return it }
        val out = (context.assets.list("") ?: emptyArray())
            .filter { it.endsWith(".json") }
            .mapNotNull { asset ->
                try {
                    val text = context.assets.open(asset).bufferedReader().use { it.readText() }
                    ExerciseEntry(asset, SpecLoader.load(text))
                } catch (_: Exception) {
                    // Not an exercise specification, or one that will not
                    // load. Either way it is not offered, and it would fail
                    // at the same point a moment later with less explanation.
                    null
                }
            }
            .sortedWith(compareBy({ it.isHold }, { it.displayName }))
        cache = out
        return out
    }
}

/** One completed set, as it was written to disk when the set ended. */
data class SetRecord(
    val file: String,
    /**
     * The record's own identity, minted on the device when the set was
     * written. Empty on a record written before the field existed, which is
     * the case 7.6.4's migration mints one for.
     */
    val recordId: String,
    val written: String,
    val exercise: String,
    val specId: String,
    val specVersion: String,
    val reps: Int,
    val holdS: Double,
    val repsWithFault: Int,
    val cuesSpoken: Int,
    val poseRate: Double,
    /** How long the set ran. Zero on a record written before this release. */
    val durationS: Double,
    /** Fault code to the number of repetitions it was raised on. */
    val faultCounts: Map<String, Int>,
    /** Fault code to the number of times it was actually spoken. */
    val cueCounts: Map<String, Int>,
) {
    val isHold get() = holdS > 0.0 && reps == 0

    /** `20261105-091500` to something a person reads. */
    val day get() = if (written.length >= 8) written.substring(0, 8) else written
    val clock
        get() = if (written.length >= 13) {
            written.substring(9, 11) + ":" + written.substring(11, 13)
        } else ""

    val result get() = if (isHold) fmt1(holdS) + " s held" else "$reps reps"

    /** `92.4` seconds as `1:32`, and empty where it was never recorded. */
    val clockLength: String
        get() {
            if (durationS <= 0.0) return ""
            val t = durationS.toInt()
            return "%d:%02d".format(t / 60, t % 60)
        }
}

private fun fmt1(v: Double) = String.format(java.util.Locale.US, "%.1f", v)

/**
 * The session history, read back from the files the client wrote.
 *
 * There is no database. A set is one JSON file in the application's own
 * external files directory, which is what 5.3 describes and what the pull
 * script in Appendix A collects. Reading them back is enough for a history
 * list, and it keeps one representation of a set rather than two.
 */
object SessionStore {

    /** Where the sets live, which is the one place this object writes. */
    fun dir(context: Context): File = File(context.getExternalFilesDir(null), "sets")

    /**
     * A new record's identity.
     *
     * FR-16 requires an identifier the server did not invent, so it is minted
     * where the record is written. 7.5 carries the field and 7.6.4 describes
     * the one pass that fills it in for records written before it existed.
     */
    fun newRecordId(): String = UUID.randomUUID().toString()

    fun all(context: Context): List<SetRecord> {
        val files = dir(context).listFiles { f -> f.name.endsWith(".json") } ?: return emptyList()
        return files.sortedByDescending { it.name }.mapNotNull { parse(it) }
    }

    fun latest(context: Context): SetRecord? = all(context).firstOrNull()

    /**
     * Remove one set from the device. FR-15.
     *
     * Returns whether the record is gone, which is what FR-15 AC1 requires
     * the interface to report on. A false return is FR-15 AC2's case: the
     * caller says so and the set stays listed, because it is still there.
     *
     * The name is checked rather than trusted. It arrives from a record this
     * object itself read out of [dir], so a separator in it cannot happen by
     * accident, and a delete that walks out of the directory on the day it
     * does is not a failure worth risking for the one line it saves.
     */
    fun delete(dir: File, fileName: String): Boolean {
        if (fileName.isEmpty() ||
            fileName.contains('/') ||
            fileName.contains('\\') ||
            fileName == "." ||
            fileName == ".."
        ) return false
        val f = File(dir, fileName)
        return try {
            if (!f.exists()) false else f.delete()
        } catch (_: Exception) {
            false
        }
    }

    fun delete(context: Context, record: SetRecord): Boolean =
        delete(dir(context), record.file)

    private fun parse(f: File): SetRecord? = parse(f.readText(), f.name)

    /**
     * One record from the text of its file, separated from the file itself so
     * that what the reader does with a field can be tested without a device.
     */
    fun parse(text: String, fileName: String): SetRecord? = try {
        val o = JSONObject(text)

        val faultCounts = mutableMapOf<String, Int>()
        val reps = o.optJSONArray("reps_detail") ?: JSONArray()
        for (i in 0 until reps.length()) {
            val raised = reps.getJSONObject(i).optJSONArray("raised") ?: continue
            for (j in 0 until raised.length()) {
                val code = raised.getString(j)
                faultCounts[code] = (faultCounts[code] ?: 0) + 1
            }
        }

        val cueCounts = mutableMapOf<String, Int>()
        val cues = o.optJSONArray("cues") ?: JSONArray()
        for (i in 0 until cues.length()) {
            val code = cues.getJSONObject(i).optString("code")
            if (code.isNotEmpty()) cueCounts[code] = (cueCounts[code] ?: 0) + 1
        }

        SetRecord(
            file = fileName,
            recordId = o.optString("record_id"),
            written = o.optString("written"),
            exercise = o.optString("exercise", "-"),
            specId = o.optString("spec_id"),
            specVersion = o.optString("spec_version"),
            reps = o.optInt("reps"),
            holdS = o.optDouble("hold_s", 0.0),
            repsWithFault = o.optInt("reps_with_fault"),
            cuesSpoken = o.optInt("cues_spoken"),
            poseRate = o.optDouble("pose_rate", -1.0),
            durationS = o.optDouble("duration_s", 0.0),
            faultCounts = faultCounts,
            cueCounts = cueCounts,
        )
    } catch (_: Exception) {
        // A record this version cannot read is skipped rather than guessed
        // at. The file stays on disk.
        null
    }
}
