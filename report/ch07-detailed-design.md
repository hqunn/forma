# Chapter 7 - Detailed Design

:::lead
This chapter gives the design at the level of types, flows and state. It shows
the classes, the path a session takes, the sequence from one frame to one cue,
the two state machines, what is written to storage, and where that storage
is in each phase.
:::

## 7.1 Class Design

![The types in the two modules, and the single dependency between them](figures/out/fig-7-1-classes.png)

**Figure 7.1** The two modules, with every dependency between them pointing in one direction. Nothing on the left can name a type on the right.

The left frame of Figure 7.1 is the assessment module, which is plain Kotlin,
and its two columns are the specification as loaded and the machinery that
runs a set. The right frame is the Android client. There is one edge between
the two frames and it points leftward, from the client to the library.

**The specification, as loaded.**

**Table 7.1** The specification as loaded

| Type | Role |
|---|---|
| `ExerciseSpec` | The parsed file. Landmarks, framing, driver, phases, faults, cues, trigger, exclusions |
| `SpecLoader` | Parses and validates. Eleven rules, each failing with the rule named |
| `Landmarks` | Name to index, and the mirror of a name. The only type that knows the engine's layout |
| `Measurements` | The eight measurement functions, and the normalisers |

**The live assessment.**

**Table 7.2** The live assessment

| Type | Role |
|---|---|
| `AssessmentSession` | The one object the client talks to. Takes a frame, returns a `SessionUpdate` |
| `Segmenter` | Driver, smoothing, hysteresis, phases, counts and hold duration |
| `FaultEvaluator` | Continuous faults: the streak over the declared phases |
| `TriggerPolicy` | Which raised fault, if any, becomes a cue |
| `RepOutcome` | What one repetition came to, emitted at every closing boundary |

**The client.**

**Table 7.3** The client

| Type | Role |
|---|---|
| `SessionViewModel` | Sequences a session and holds the state the interface renders |
| `PoseEngine` | Loads the model, runs inference, drops a frame that arrives while busy |
| `FrameAdapter` | Letterbox and un-pad, presence floor, tensor to named landmarks |
| `CuePlayer`, `Narrator`, `StageTones` | Audio: the fault cues, the spoken stages, the non-verbal markers |

Two aspects of the arrangement carry most of its value.

**`AssessmentSession` is the only entry point.** The client does not reach
into the segmenter or the evaluator. It calls `onFrame` and receives a phase,
a count, the raised faults, and at most one cue. This is what makes the
assessment layer replaceable in one place, and it is what the offline replay
harness substitutes for.

**`Landmarks` is the only type that knows the engine's output layout.** The
specifications name landmarks as strings and every measurement resolves them
through this one table. Changing the pose engine changed this file and the
adapter, and reached no specification and no rule.

## 7.2 Activity Flow

![A session from launch to a written record](figures/out/fig-7-2-session-activity.png)

**Figure 7.2** One session. Nothing before the set can send the trainee backwards; the only loop is the frame loop.

The flow in Figure 7.2 has no gate in it. Before the set the system does two things and
blocks on neither: it shows how the exercise is performed, and it reports the
framing conditions in the specification, which are the required landmarks
visible above the floor and the body occupying a usable part of the frame.
When a condition fails the system names the correction needed on screen and
goes on naming it. Starting remains one tap throughout. Nothing is spoken
before the set except the line confirming it has started: the correction is
the same sentence the guide already shows, and a product that reads its own
screen aloud while the trainee is standing at it has misread who is where.

An earlier design refused to start until the framing passed. What defeats it
is the physical loop: the trainee presses start at the phone and then walks
into position, so the framing a pre-set gate measures is the framing of
somebody standing beside the camera. The gate was close to free of
information and it cost the product the posture of deciding whether a person
may train. What the condition genuinely bounds is what the assessment can
see, and that is handled where it bites: an unmeasurable landmark makes the
faults that need it unmeasured for those frames, which the record states, and
the set summary reports what was and was not seen.

Once the set starts it runs without interaction. The trainee's hands are
occupied and the screen faces away from them, so everything between the start
and the end of a set is audio, which NFR-U1 and NFR-U2 require.

At the end the system stops the pipeline, writes the record, and shows the
summary. The summary is the first thing in the whole flow that assumes the
trainee is looking at the screen.

## 7.3 Sequence Diagram: Frame to Cue

![The call sequence for a single frame, including the paths that end in silence](figures/out/fig-7-3-frame-to-cue.png)

**Figure 7.3** One frame. Most frames take one of the early exits.

The sequence in Figure 7.3 is worth reading for its exits, not its happy
path. A
frame can stop at the busy check, at the pose result, at the visibility floor,
at the phase scope, at the confirmation streak, at the confidence floor, or at
the rate limit. Each is a different reason, and the common case is that a
frame stops at one of them.

Three points in the sequence decide the latency the trainee experiences.

**The timestamp is taken at capture, not at arrival.** Everything downstream
measures from when the camera saw the movement, so a queueing delay cannot
hide inside the figure.

**The cue is a clip already in memory.** `CuePlayer.preload` loads every asset
the specification names when the session begins, so the path from a confirmed
fault to the first audible sample is a map lookup and a play call. There is no
file read and no synthesis in it, which is what makes the allocation in 3.4.1
met by construction.

**The record of what was spoken is taken from the audio layer**, not from the
decision to speak. The two differ whenever the policy suppresses, and keeping
them separate is what lets a set report six faults raised and two cues spoken
without the two numbers contradicting each other.

## 7.4 State Machines

![The counting segmenter and the hold segmenter, side by side](figures/out/fig-7-4-segmenters.png)

**Figure 7.4** The same machine twice. Only the entry comparison and what is reported at the end differ.

As Figure 7.4 shows, the segmenter is one state machine with two
configurations.

**Counting.** Idle until the driver falls below the entry bound; engaged until
it rises past the completion bound. On completion, the elapsed time is checked
against the declared bounds and the count advances if it passes. Within the
engaged state the phase is resolved from the direction of travel: falling is
the descent, rising is the ascent, and a driver that has stopped moving within
a band of its own extreme is the bottom.

**Holding.** The same machine with the entry comparison reversed. Entered when
the driver rises past its bound, left when it falls back under the other, and
the time accumulated, not counted.

Three details in the implementation are worth naming.

**Stillness is tested against the measurement's own noise.** The bottom phase
is where the driver has stopped moving, which requires a threshold for what
counts as movement. That threshold has to sit above the frame-to-frame noise
of the pose estimate or the phase is never entered at all. It is a property of
the engine, not of the movement, and 4.2.5 records what happened when it was
carried across an engine change unchanged.

**An unmeasurable driver does not reset the machine.** At the bottom of a
squat the ankle can leave the frame, and the driver stops resolving. The
segmenter holds its state and reports the phase it was in, instead of treating
a missing measurement as a return to idle. This is why the per repetition
evaluation mode samples every engaged frame instead of the frames at the
driver's extreme.

**The duration bounds are applied at the close, not during.** A segment is
only rejected once its length is known, so a trainee pausing mid-repetition is
not cut off partway through; the repetition simply does not count when it ends.

### 7.4.1 The Phase Conditions at Runtime

The specification describes each phase in prose: the bottom is *"driver at
local minimum, within 10 degrees of it"*. The evaluator does not parse that
sentence. The band is a constant in the segmenter, and the phase names in the
file are matched to roles by position.

This is a real gap between what the format appears to declare and what the
evaluator reads, and it is recorded, not closed. The effect is bounded: a new
exercise in either supported category gets the same phase behaviour as the
existing ones whatever its prose says, and an exercise needing different phase
semantics needs an evaluator change, not only a file.

It is stated here because a reviewer reading the specification would otherwise
reasonably believe the sentence was executable.

## 7.5 Data Model

One record per set, written locally when the set ends.

![The session record, its four repeating parts, and what it cannot hold](figures/out/fig-7-5-data-model.png)

**Figure 7.5** The record is a document, so the four repeating parts are owned by the root. `spec_version` is marked because it is what makes a record readable after a threshold has moved.

Figure 7.5 draws the record with the four repeating parts it owns. Three of
the four exist to qualify the counts: what was measured, what was suppressed,
and how far each measurement travelled.

**Table 7.4** The set record written when a set ends

| Field | Contents |
|---|---|
| `record_id` | The record's identity, minted on the device when the set ends |
| `exercise`, `spec_id`, `spec_version` | Which exercise, and the version of the file in force |
| `started_at`, `ended_at`, `duration_s` | When the set ran, and how long it took |
| `reps` or `hold_s` | The result, by the exercise's declared scoring mode |
| `reps_with_fault` | How many repetitions carried any fault |
| `faults`, `cues` | Every fault raised, and every cue actually spoken, each with its timing |
| `reps_detail` | One row per repetition: its number, the measured value behind each per-repetition fault, and what was raised |
| `cues_spoken` | How many the trainee actually heard |
| `suppressed` | Why a raised fault did not become a cue, counted by reason |
| `measured` | Per fault, the range of values seen and how many frames were measurable |
| `pose_rate`, `fps` | The coverage behind the whole record |

**`record_id` is minted where the record is written.** FR-16 requires that
repeating a synchronisation leaves the profile holding one copy of each set,
and that needs an identity the server did not invent. Minting it on the device
means a set keeps the same identity whether it has ever reached a server or
not, which is also what lets a deletion made offline name the thing it
deleted. The shipped build does not write the field yet, and 9.2 records that
against what was built.

**`spec_version` is what makes an old record readable.** A fault code means
what the specification of that version said it meant. A record without its
version becomes uninterpretable the first time a threshold moves, and
thresholds in this project have moved.

**`reps_detail` stores the value for every repetition, including the ones that
passed.** A count of faults answers how many, not which, and it cannot
distinguish a set of repetitions that were comfortably correct from a set that
passed by a hair. The per-repetition value is what makes a later reader able
to tell those apart, and it is what the evaluation in 9.4 is computed from.

**`pose_rate` is kept because it qualifies everything else.** A set in which
the engine lost the body for a quarter of its frames has a repetition count
and a fault count that mean less than the same numbers from a set with full
coverage. Storing it means the qualification travels with the record instead
of being lost. `suppressed` and `measured` are there for the same reason from
the other direction: a quiet set and a set that detected nothing look
identical without them.

Nothing else about a session leaves the device: no frame, no still image and
no landmark sequence. A set the trainee asked to record keeps its recording on
the device, in the application's own directory, and the part of the system
that synchronises cannot reach it. That is what NFR-S1 and NFR-S6 assert
between them, and the second of the two is checked by the build.

## 7.6 Storage Design

7.5 gives the record. This section gives where it lives, in this phase and in
the next.

**Table 7.5** The three stores, and what each one holds

| Store | State | What it is | What it holds |
|---|---|---|---|
| Device, this phase | Built | One JSON document per set, in the application's own directory | The record of 7.5 |
| Device, second phase | Designed | SQLite through Room | The same record, and the state synchronisation needs |
| Server | Designed | SQLite behind FastAPI, decided in 4.3.3 | Profiles, sessions, deletions and the catalogue |

A set written in this phase lands under the directory Android gives the
application for its own files, named by the moment it ended. That directory
belongs to the application alone from Android 10 onward, which is the platform
guarantee NFR-S1 leans on. The build declares a minimum of Android 8, and on
the releases between the two an application holding the storage permission
could read it. The device in 4.1 is well past that line, so the gap is in the
declared range, not in anything this report measured.

### 7.6.1 Absence of a Database in This Phase

Four reasons, each about what the data does.

**Nothing is ever updated.** A record is written once, when the set ends, and
is never changed afterwards. What a database is mostly for is safe mutation
under concurrency, and there is none of that here.

**There is no query.** The history screen wants the most recent sets first.
The file name is the moment the set ended, so a sorted directory listing
answers it. No index, no predicate and no join.

**The record is a tree.** `reps_detail`, `faults`, `cues` and `measured` are
lists owned by one set, as Figure 7.5 draws them. Relationally they are four
child tables, joined back on every read to rebuild the document that was taken
apart to store it.

**The shape moves and old records have to survive it.** `spec_version` exists
because a threshold has already moved once in this project. A document carries
its own version, so a record scored under the old numbers stays readable. A
relational schema needs a migration for every field that changes, run on a
trainee's own device, which is where data gets lost.

### 7.6.2 Conditions for Introducing a Device Database

Two things arrive in the second phase and each needs more than a directory.

**Synchronisation needs state per record.** FR-16 needs the identifier, FR-17
needs a deletion to outlive the record it removed, and FR-18 needs to know
which records a device does not have. Holding that in files means a second
file listing what has been sent and what has been removed, which is a database
with none of a database's guarantees.

**A programme has to be adjusted from history.** O9 drives a programme from a
trainee's own progress, and a question like how squat depth has moved over a
month reads every file in the file design. It is the first question the
product asks that a directory listing cannot answer.

The device store therefore changes when those arrive and never before. The
expiry is part of the design, not an omission from it.

### 7.6.3 Second-Phase Storage

![The four entities the second phase stores, and the requirement each one answers](figures/out/fig-7-6-entities.png)

**Figure 7.6** Four tables, each fixed by a requirement that already exists. `Session.payload` is the document of Figure 7.5, kept whole.

Figure 7.6 gives the server's four entities. Each one exists because a
requirement needs it, and none of them was invented for the diagram.

**`Session.session_id` is minted on the device.** FR-16 AC2 requires that
running the same synchronisation twice leaves one copy of each set. A server
that assigned identity could not tell a second delivery of one set from a
first delivery of two.

**`Deletion` is a table, not a flag.** FR-17 AC3 requires that a later
synchronisation does not restore a set deleted offline. A row removed leaves
nothing behind to say it was removed on purpose, so the removal is recorded in
its own right and outlives the thing it removed.

**`spec_version` travels with the session.** FR-18 AC2 requires that records
restored on a new device carry the version each set was scored under. Without
it a restored history is a list of fault codes whose meanings are unknown.

**`Profile` carries the identity and never the password.** 8.3 gives an
account the product owns with a federated route beside it, so the row holds
the address, the moment it was verified, a verifier for the password where
one was set, and the provider's own identifier where that route was used.
The address is unique because it is what joins the two routes to one
profile, which is FR-11 AC3, and the verifier is what NFR-S8 requires in
place of the password itself.

**`Exercise` is the catalogue.** FR-30 downloads a specification the device
does not hold, and the version is part of the key, because two devices may
hold different versions of the same exercise and both of their records have to
stay readable.

The device holds the same four tables from the second phase onward.
Synchronisation reconciles the two sides by `session_id`.

### 7.6.4 Record Migration Between Stores

The record format is the contract. Where a record sits is not, and the design
depends on that distinction holding.

A record moves between the three stores without changing. Each JSON document
becomes one row, `record_id` becomes the primary key, `started_at` is already
in the document, and the document is kept whole as the row's payload. Nothing
is parsed into a column that nothing queries, so a field added to the record
later does not change the schema.

**The file name is identity today, and it is weak identity.** It resolves to
the second, so two sets ending in the same second would collide. No set in the
recorded corpus comes close, because a set takes longer than a second to end
and be written, but the design does not rest on that staying true.
`record_id` replaces it, and the migration mints one for every record written
before the field existed.

Nothing is lost in that move, which is the test of whether the file store was
the right choice for this phase.

### 7.6.5 The Retrieval Corpus

The coaching layer in O7 explains a fault in words, and what it is allowed to
say is bounded by what can be retrieved for that fault.

The corpus is not a new artefact. 6.4.2 records that the specification format
refuses a fault without the published criterion its definition came from and
the derivation of its threshold, so every fault in the system already carries
its source. That provenance, with the sources it names, is the corpus. The
retrieval key is the fault code the evaluator emits.

**Decision. A full-text index in the same database, through SQLite FTS5.** The
corpus is small and bounded by the number of faults declared, and the key is a
code, not a free-text question, so the part of retrieval that is usually hard,
deciding what a question is about, is already answered by the evaluator.

**What this costs.** A question that is not about a declared fault retrieves
nothing, and the coaching layer then has nothing to ground an answer in. That
is the behaviour O8 asks for, so the guard and the index turn out to be two
expressions of one bound.

**What would reverse it.** The corpus growing past the cited criteria into
general coaching material, where a fault code stops being a usable key and a
question has to be matched on its meaning instead.

:::lead
This chapter has specified the system in enough detail to be implemented. The
dependency between the two modules points one way, every exit from the
per-frame path is named, the record written at the end of a set holds no frame
and no landmark, and the three stores that record passes through are drawn
with the requirement behind each field.
:::
