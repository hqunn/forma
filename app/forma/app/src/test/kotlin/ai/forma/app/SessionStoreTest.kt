package ai.forma.app

import java.io.File
import java.nio.file.Files
import java.util.UUID
import kotlin.test.AfterTest
import kotlin.test.BeforeTest
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertNotEquals
import kotlin.test.assertTrue

/**
 * The two things a set's own file knows about itself: what it is called, and
 * how it is removed.
 *
 * Both run on the JVM with no device. The record's identity is a UUID and the
 * deletion is a file operation, so neither needs Android, and keeping them
 * free of it is what makes them testable at all. The reader that turns the
 * file's text into a record is not here: it is built on Android's own JSON
 * parser, which is a stub on this classpath.
 */
class SessionStoreTest {

    private lateinit var dir: File

    @BeforeTest
    fun setUp() {
        dir = Files.createTempDirectory("forma-sets").toFile()
    }

    @AfterTest
    fun tearDown() {
        dir.deleteRecursively()
    }

    private fun set(name: String): File =
        File(dir, name).apply { writeText("{}") }

    // ------------------------------------------------ record_id, FR-16

    @Test
    fun `a minted record id is a uuid`() {
        val id = SessionStore.newRecordId()
        assertEquals(36, id.length)
        assertEquals(4, id.count { it == '-' })
        // Parsing it back is the real check: the shape above would also
        // accept a string of the right length with hyphens in the places.
        assertEquals(id, UUID.fromString(id).toString())
    }

    @Test
    fun `two records never share an identity`() {
        // FR-16 AC2 requires that running the same synchronisation twice
        // leaves one copy of each set, which rests on this.
        val ids = (1..512).map { SessionStore.newRecordId() }
        assertEquals(ids.size, ids.toSet().size)
        assertNotEquals(SessionStore.newRecordId(), SessionStore.newRecordId())
    }

    // ------------------------------------------------ deletion, FR-15

    @Test
    fun `a set that is there is removed and reported gone`() {
        val f = set("set-20261205-101500.json")
        assertTrue(f.exists())

        // FR-15 AC1: gone from the device as soon as it is confirmed.
        assertTrue(SessionStore.delete(dir, f.name))
        assertFalse(f.exists())
    }

    @Test
    fun `deleting one set leaves the others alone`() {
        val a = set("set-20261205-101500.json")
        val b = set("set-20261205-102000.json")

        assertTrue(SessionStore.delete(dir, a.name))
        assertFalse(a.exists())
        assertTrue(b.exists())
    }

    @Test
    fun `a set that is already gone reports failure rather than success`() {
        // FR-15 AC2: where the record cannot be removed the system says so.
        // A record the reader listed and the writer has since lost is the
        // case this covers, and claiming success would leave the trainee
        // believing something was deleted that never existed.
        assertFalse(SessionStore.delete(dir, "set-20261205-110000.json"))
    }

    @Test
    fun `a name that walks out of the directory is refused`() {
        val outside = File(dir.parentFile, "forma-outside-" + UUID.randomUUID() + ".json")
        outside.writeText("{}")
        try {
            assertFalse(SessionStore.delete(dir, "../" + outside.name))
            assertFalse(SessionStore.delete(dir, "..\\" + outside.name))
            assertTrue(outside.exists())
        } finally {
            outside.delete()
        }
    }

    @Test
    fun `the directory itself is not a record`() {
        assertFalse(SessionStore.delete(dir, ""))
        assertFalse(SessionStore.delete(dir, "."))
        assertFalse(SessionStore.delete(dir, ".."))
        assertTrue(dir.exists())
    }
}
