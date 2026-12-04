# Chapter 5 - System Architecture

:::lead
This chapter assembles the decisions of Chapter 4 into one structure. It names
the architectural style, describes the layers, the deployment, the modules and
the paths data takes through them, and shows where the second phase attaches.
:::

## 5.1 Architectural Overview

**FORMA is a client-server system in two parts, and its client is layered in
four.** 4.7 compares that against the alternatives and gives the reason for
each one set aside. This chapter takes it as settled and shows what it looks
like.

![The two deployable parts and the one path with a deadline](figures/out/fig-5-1-architecture.png)

**Figure 5.1** The shaded column is the live path. It runs entirely inside one process on the handset; the dashed line is the only crossing, and it carries records, not movement.

Figure 5.1 shows the two deployable parts and the one property worth
protecting.

The handset carries the whole of what happens during a set: the camera, the
pose model, the assessment layer, and the sound. The server holds the account
and the session history. Between them runs a single boundary that is crossed
only between sets, and only by derived records.

The property being protected is the one 3.4.1 derives: 300 ms from a fault
appearing in the movement to the trainee hearing about it. Everything in the
arrangement above follows from refusing to put anything in that path that
cannot be bounded. There is no network call on it, no file read, no model
load, and no step whose duration depends on anything outside the process.

Two consequences follow, and both are deliberate.

**A set is complete without a network.** The trainee can train with the phone
in aeroplane mode and lose nothing: the count, the faults, the cues and the
record are all produced locally. Synchronisation adds durability across
devices and is not the price of using the product.

**The video never leaves the device.** Frames are read from the camera, passed
to the model, and released. Where the trainee asked for the set to be
recorded, the recording is held in storage private to the application, and the
part of the system that synchronises does not depend on the part that holds
it. That makes NFR-S6 a structural claim, not a policy: a build that tried to
send a recording would not compile, which a reviewer can establish from the
module declarations without reading a line of the implementation.

## 5.2 Layers and Responsibilities

Four layers. Each one is defined as much by what it is forbidden to know as by
what it does, because that is what keeps the evaluator testable without a
device.

**Table 5.1** The layers, what each owns, and what each is not allowed to know

| Layer | Owns | Must not know |
|---|---|---|
| Perception | Camera frames, the pose model, the output tensor | What an exercise is |
| Adaptation | Model output to the assessment layer's frame type | What the model is |
| Assessment | Segmentation, measurement, verdicts, the trigger policy | That Android exists |
| Presentation | The screen, the spoken cue, the session record | How a verdict was reached |

**Perception has no vocabulary for exercise.** It produces seventeen points
with scores, at whatever rate the camera and the delegate allow. It does not
know that a squat exists, and swapping the model changes nothing above it.

**Adaptation is the only layer that knows both sides.** It converts the
model's output tensor into the assessment layer's frame type: undoing the
letterbox, applying the presence floor, and mapping index to landmark name.
4.2.4 records what this layer costs when it is wrong, which is why it has a
layer of its own instead of being folded into either neighbour.

**Assessment is pure Kotlin with no Android dependency at all.** This is the
load-bearing constraint in the whole arrangement. It takes a frame of named
landmarks and a timestamp, and returns a phase, a count and a verdict. Because
it imports nothing from the platform, a recorded landmark sequence can be
replayed through it as an ordinary unit test, which is what makes NFR-A4
checkable and what 10.2 is built on.

**Presentation owns everything the trainee experiences** and none of the
reasoning behind it. It receives a fault code and plays the clip that code
names. It cannot compute a verdict and has no access to the geometry, so a
change to how a fault is decided cannot reach the interface by accident.

## 5.3 Deployment View

![What is installed on each of the two parts, and what the one connection carries](figures/out/fig-5-2-deployment.png)

**Figure 5.2** The handset holds everything the assessment needs. The server holds the profile and the history. The dashed edge is the only connection between them, and it runs between sets.

Figure 5.2 draws the same two parts as artefacts. The handset node has no
edge it depends on, which is the whole of the deployment claim: everything
the assessment needs is inside the bundle, so the server is optional and the
connection is occasional.

**Table 5.2** Where each part runs, what it holds, and how it is reached

| | Runs on | Holds | Reached |
|---|---|---|---|
| Client | The handset | The specifications, the model, the cue bank, the local record | Always |
| Server | A single service | Accounts and the session history | Between sets, when signed in and connected |

The client is self-contained. The three specification files, the model and
every audio clip ship inside the application bundle, so a first run needs no
download and a set can begin seconds after install. Nothing is fetched at
runtime.

The server has one job, which 4.3.3 settles: hold the profile and reconcile it
with a device that may have been offline for a week. It is deliberately small.
It does no pose estimation, no assessment and no scoring, and it never receives
an image.

**What crosses the boundary is the list in FR-22 and nothing else.** Counts,
fault codes, the values measured against each threshold, timestamps and the
specification version in force when the set was performed. The last of those is what lets a record be read correctly later: a
fault code means what the specification of that version said it meant, and a
record that did not carry its version would become uninterpretable the first
time a threshold moved.

## 5.4 Module Structure

Two Gradle modules, and the dependency runs one way.

![The module graph, with the one dependency the build refuses](figures/out/fig-5-3-modules.png)

**Figure 5.3** Solid boxes are built in this phase; dashed boxes are declared for the recording feature and belong to the second. The struck edge is NFR-S6: the module that sends cannot see the module that holds recordings, and a build that adds that dependency does not compile.

Figure 5.3 draws that graph, including the two modules the recording feature
adds. The edge struck through it is the one the build refuses, and what it
enforces is NFR-S6.

**Table 5.3** The two modules, and the dependency that runs one way between them

| Module | Depends on | Contains |
|---|---|---|
| `assessment` | kotlinx-serialization only | The specification model, the segmenter, the measurement vocabulary, the evaluator, the trigger policy |
| `app` | `assessment`, Android, CameraX, TFLite, Compose | Camera, model, adapter, interface, audio, storage |

**The recording feature extends this graph without changing its rule.**
A recording is held by a module of its own, and the module that synchronises
is declared without a dependency on it. The rule is not that the sender
chooses not to read a recording. The rule is that it cannot name one, because
the only type it can serialise is the session record. That is NFR-S6, and the
compiler is what checks it.

**`assessment` has no Android dependency, and this is enforced, not merely
intended.** It is a plain Kotlin library. If someone adds an Android import to
it, the module stops compiling, so the boundary cannot erode quietly through a
convenient import.

Three things follow from it. The assessment layer runs on a desktop JVM, so
its tests need no emulator and no device, and they run in seconds as part of
an ordinary build. The same code runs unchanged under the offline replay
harness in 9.3, which is what allows a recorded video to be scored by exactly
the logic that runs on the phone. And the layer most likely to be reused in
the second phase is the one with the fewest dependencies.

The module's tests load **the real specification files** from `docs/specs`,
not copies of them. A specification edited into an invalid state fails the
build, which is the only arrangement under which the schema rules stay true of
the files that actually ship.

## 5.5 Data Flow

### 5.5.1 Threading Model

The whole of a frame's journey, from the camera callback to the play call,
happens on the analyzer's own thread inside one process. Two properties of the
architecture follow from that and nothing else in this chapter depends on the
steps in between.

**The timestamp is taken at capture and carried.** Every stage downstream
measures from when the camera saw the movement, so a queueing delay cannot
hide inside a latency figure. 7.3 gives the sequence and names the three
points where that matters.

**The path crosses no module boundary until it is over.** Perception,
adaptation and assessment are all on one side of the line 5.4 draws, and the
record written at the end is the only thing that crosses it. That is why the
whole of the path can be bounded by 3.4.1 at all: there is nothing in it whose
duration depends on anything outside the process.

7.3 walks the steps and draws the seven points at which a frame leaves the
path early, which is the common case.

### 5.5.2 Frame Dropping Under Load

The analyzer holds a single flag. If a frame arrives while the previous one is
still in the model, the new frame is released immediately and never enters the
pipeline.

The alternative is a queue, and a queue is wrong here in a way that gets worse
the longer the set runs. Frames arrive at a fixed rate; if the pipeline is
slower than that rate for even a short period, a queue grows and every frame
in it is older than the movement it describes. The trainee would be corrected
about a repetition finished several seconds earlier, and the lag would never
recover within the set.

Dropping keeps every frame that is assessed current. The cost is that the
effective frame rate is whatever the pipeline can sustain, not whatever the
camera offers, which is exactly the quantity NFR-P2 bounds and 4.2.3 measures.

### 5.5.3 The Frame Rate as a Floor

A dropped frame is not only a lost measurement. The confirmation window in
3.4.1 is counted in frames, so the frame rate sets how long confirmation takes
in wall-clock time.

At 30 fps, three frames of confirmation cost 100 ms. At the 22 fps floor they
cost 136 ms. At 15 fps they would cost 200 ms, which is two thirds of the
entire response budget spent before the cue is even selected.

This is why frame rate appears in the engine decision twice over, and why 4.2
treats it as reaching further than its own column suggests. Every frame per
second buys smoothness in the signal and response time in the cue.

### 5.5.4 Data Crossing the Module Boundary

A set produces one record, written locally when the set ends.

**Table 5.4** The fields of a set record, and why each one is kept

| Field | Why it is kept |
|---|---|
| Exercise and specification version | A fault code means what that version said it meant |
| Repetitions, or hold duration | The result the trainee asked for |
| Fault codes with counts | What was detected |
| Per-repetition detail | Which repetitions carried which verdict, and the value behind each |
| Cues spoken | What the trainee actually heard, which is not the same as what was detected |
| Timestamps | Ordering, and the elapsed time of the set |

The per-repetition detail is worth its space. A count of faults answers how
many; it does not answer which repetitions, or how close the others came to
the same verdict. The record stores the value behind every repetition,
whether or not it raised anything, so a later reader can tell a repetition
that was comfortably correct from one that passed by a hair.

**Cues spoken is recorded separately from faults raised**, because the two
differ by design. The trigger policy suppresses, and a set where six faults
were detected and two were spoken is the policy working, not the detector
failing. Reporting only one of the two numbers would hide which.

Synchronisation sends these records and nothing else. No frame, no landmark,
and no derived geometry. The server cannot reconstruct the movement from what
it holds, which is the point.

## 5.6 The Second Phase in the Architecture

The design in 5.1 to 5.5 is the whole of what this phase builds. The second
phase adds four components, and the question this section answers is where
they attach without disturbing anything already measured.

![What the second phase adds, and where the boundary holds it](figures/out/fig-5-4-second-phase-components.png)

**Figure 5.4** All four additions sit on the server. Both arrows out of the handset leave after a set has ended, and the reply comes back through the guard.

Figure 5.4 puts all four on the server side of the one boundary 5.3 draws.
None of them is on the handset, and none of them is reachable from the live
path.

**Identity is part of the profile and session service, not a component of
its own.** 8.3 gives the account the second phase offers; the architecture
only has to say where it lives, and it lives with the profile it identifies. Nothing on
the handset's live path reads it, which is what lets FR-20 hold: a set runs
to completion with no account and no connection, because the only thing an
account changes is where the record goes afterwards.

**Table 5.5** The four components the second phase adds

| Component | What it does | What it reads | Requirements |
|---|---|---|---|
| Retrieval index | Returns the published criterion and threshold derivation held for a fault code | The provenance the specification format already requires, 6.4.2 | FR-33 |
| Coaching generator | Turns a fault code and the values measured against it into an explanation, and answers a question between sets | The retrieved material, and the trainee's own session records | FR-32, FR-34, FR-36, FR-37 |
| Guard | Refuses a question outside what the system supports, and inspects the text produced before it is sent | The question, and the generated text | FR-35, NFR-S7 |
| Programme planner | Produces and adjusts a programme from the sessions under a profile | The profile and session service | FR-36, FR-37 |

**The corpus is not a new artefact and that is the strongest thing about this
part of the design.** 6.4.2 records that the specification format refuses a
fault without the published criterion its definition came from and the
derivation of its threshold. Every fault in the system therefore already
carries its source, keyed by the code the evaluator emits. A design that
specifies retrieval usually has to invent a corpus and then argue that it is
trustworthy. This one indexes material that is already cited in Chapter 6 and
already shown to the trainee by FR-14.

**The guard is drawn inline, not beside the generator.** A component drawn
next to another can be bypassed by the next person who adds a path. A
component the reply has to pass through cannot. That is why Figure 3.3 draws
it as an included use case and why Figure 5.4 puts it on the only edge that
leaves.

**Nothing here touches the live path, and that is what keeps Chapter 9 true.**
The measured figures in 9.4 are figures about a path that runs inside one
process on the handset with no network in it. Adding four server components
changes none of them, because the only arrows out of the handset in Figure 5.4
leave after a set has ended. 4.4 is where that constraint is argued; this is
where it is drawn.

**What the handset gains is a store, not a layer.** The device moves from one
document per set to the schema in 7.6, which 7.6.2 says arrives with
synchronisation. The four layers of 5.2 are unchanged, and the assessment
layer in particular gains nothing and loses nothing.

## 5.7 Requirements to Architecture

Every non-functional requirement in 3.4 is met by something in this chapter or
by something this chapter constrains. The table states which, so that a
requirement cannot be satisfied by nothing in particular.

**Table 5.6** Each non-functional requirement against the part of the architecture that meets it

| Requirement | What meets it | Where |
|---|---|---|
| NFR-P1 | The cue bank is pre-rendered and the trigger policy sits inside the assessment layer, so the path from a confirmed fault to audio holds no synthesis and no network call | 4.4, 7.3 |
| NFR-P2 | Perception owns the camera and the delegate, and the analyser keeps the newest frame and drops the rest, so the rate is bounded by inference, not by a queue | 5.5.1, 5.5.2 |
| NFR-P3 | The whole per-frame path runs in one process on the handset, with no boundary inside it to cross | 5.5.1 |
| NFR-P4 | The per-frame path is fixed cost: the same arithmetic on every frame, allocating nothing that grows across a session | 5.5.3 |
| NFR-P5 | The model, the specifications and the cue bank ship inside the bundle, so a first run fetches nothing | 5.3 |
| NFR-A1 | Faults are declared in the specification and applied by one evaluator, so a threshold is changed in a file, not in a branch | 5.2, 6.4 |
| NFR-A2 | The same arrangement, read from the other direction: a fault that is declared is evaluated on every frame of the phase it is scoped to | 5.2, 6.4 |
| NFR-A3 | One scalar driver per exercise, segmented with a hysteresis band and duration bounds | 6.3 |
| NFR-A4 | The assessment module has no Android dependency and no dependence on wall-clock time, so a recorded sequence replays to an identical verdict | 5.4, 10.1 |
| NFR-A5 | One process, one fixed-cost path, and no component that accumulates state across a session | 5.5.3 |
| NFR-A6 | Adaptation applies the presence floor and marks a landmark unreadable; assessment carries an explicit unmeasurable path and stays silent on it | 5.2, 6.5.1 |
| NFR-S1 | Presentation is the only layer with storage, and perception has no write path to reach it with | 5.2, 7.6 |
| NFR-S2 | The only type that crosses the boundary is the session record, and its fields are the FR-22 list | 5.3 |
| NFR-S3 | The client is self-contained. Nothing in the assessment path is fetched, so the path does not change when the network is absent | 5.3 |
| NFR-S4 | Records live in the application's own directory on the device and under the signed-in profile on the server, with no third location in the design | 5.3, 7.6 |
| NFR-S5 | A session and its recording are one unit in storage, so the delete that removes one removes the other | 7.6 |
| NFR-S6 | The module graph. The synchronising module does not depend on the module that holds recordings, and the build fails if that dependency is added | 5.4 |
| NFR-U1 | Presentation receives fault codes and plays clips; nothing in the live path asks the trainee for input | 5.2 |
| NFR-U2 | The cue bank is audio, authored as complete phrases, and the screen carries no instruction the audio omits | 4.4, 8.1 |
| NFR-U3 | The same bank. A cue is one pre-rendered clip, and its length is fixed when it is authored | 4.4 |
| NFR-U4 | The trigger policy holds the ceilings, declared per specification, so a hold can leave them open where a counting exercise cannot | 6.5 |
| NFR-U5 | The trigger policy selects one cue per decision and the audio path plays one clip at a time | 6.5, 7.3 |
| NFR-U6 | Nothing is fetched and no account is needed to train, so the path from launch to a set is local | 5.3, 8.3 |
| NFR-E1 | The evaluator holds no branch on any exercise name; what differs between exercises is the file it reads | 4.6, 5.2 |
| NFR-E2 | An exercise is one specification file and its audio assets, and the catalogue is the set of files the build supplies | 4.6, 5.3 |
| NFR-E3 | The loader validates against the schema before an exercise is offered, and a file that fails is not in the catalogue | 5.4, 6.1 |
| NFR-E4 | The provenance block is part of the format, so a fault without one fails validation and never reaches a trainee | 6.4.2 |
| NFR-P7 | The explanation is produced on the server after a set, so its bound is attention, not movement | 5.6 |
| NFR-A7 | The generator reads the retrieved material and the set record, and has no other input to draw a statement from | 5.6 |
| NFR-A8 | The guard and the suite that exercises it are one component and one gate, so a change to either is tested by the other | 5.6, 10.5 |
| NFR-S7 | The reply leaves through the guard, which is the only edge out of the generator | 5.6 |
| NFR-S8 | The verifier is held by the profile and session service and the password is not, so the only secret the server could lose is one it never had | 5.6, 7.6.3 |
| NFR-U7 | An explanation is a panel on a screen the trainee was already on, and dismissing it returns them to it | 5.6, 8.3 |

All thirty-three are covered. The last five are the second phase's, and they
are mapped to a design that exists even though nothing implements it yet.

**Three rows carry more weight than the rest.**

**NFR-S6 is met by the build, not by a reviewer.** Every other privacy
requirement in that list is checked by reading code and finding that something
is absent, which is the weakest kind of check available: a reader has to look
everywhere and find nothing. This one is checked by the compiler on every
build, because the synchronising module cannot see the type it would have to
serialise.

**NFR-A4 is what the testing in Chapter 10 is built on.** Determinism is not a
quality the assessment layer happens to have. It follows from the layer having
no platform dependency and no clock, and it is what lets 85 tests assert exact
verdicts without a device.

**NFR-E1 is met by an absence that can be checked.** The claim is that no code
names an exercise, and the way to check it is to search the assessment module
for the three exercise names and find nothing. 4.6.1 names the one place in the
client where that stops being true, and why a photograph cannot be generated
from a measurement rule.

:::lead
This chapter has shown a system in two deployable parts with a single boundary
between them, crossed only between sets and only by derived records. The live
path runs entirely on the handset, which is the property the rest of the design
exists to protect. 5.6 shows where the second phase attaches without reaching
into that path, and 5.7 names the part of the architecture that meets each
non-functional requirement in turn.
:::
