package ai.forma.app

import android.app.NotificationManager
import android.content.Context
import android.media.AudioManager

/**
 * Whether the device can be heard, checked before the set rather than
 * discovered after it.
 *
 * The product corrects out loud. A trainee whose media volume is at two, or
 * whose phone is set not to interrupt, gets a set where the count advances,
 * the tracking indicator is green, the summary lists faults, and not one cue
 * is heard. Every indicator the application shows is correct and the
 * application has failed completely. That is the one failure here that is
 * invisible from inside the application, and both of its causes are readable
 * from the platform, so they are read.
 *
 * This reports and never blocks, which is principle P3 in 8.1: the trainee is
 * told what to fix and start stays available.
 */
object AudioReadiness {

    /** Below this share of the maximum, a cue two metres away is a gamble. */
    private const val QUIET = 0.25

    /**
     * A sentence to show on the set-up screen, or null when nothing is wrong.
     *
     * The interruption filter is only readable when the application has
     * notification policy access; without it the platform answers UNKNOWN,
     * which is treated as no finding rather than as a problem.
     */
    fun warning(context: Context): String? {
        val notifications = context.getSystemService(Context.NOTIFICATION_SERVICE)
            as? NotificationManager
        val filter = notifications?.currentInterruptionFilter
        if (filter != null &&
            filter != NotificationManager.INTERRUPTION_FILTER_UNKNOWN &&
            filter != NotificationManager.INTERRUPTION_FILTER_ALL
        ) {
            return "Your phone is set not to interrupt. You may not hear the cues."
        }

        val audio = context.getSystemService(Context.AUDIO_SERVICE) as? AudioManager
            ?: return null
        val max = audio.getStreamMaxVolume(AudioManager.STREAM_MUSIC)
        if (max <= 0) return null
        val now = audio.getStreamVolume(AudioManager.STREAM_MUSIC)
        if (now <= 0) {
            return "Media volume is off. You will not hear the cues."
        }
        if (now.toDouble() / max <= QUIET) {
            return "Media volume is low. You may not hear the cues from where you train."
        }
        return null
    }
}
