# Chapter 4 - Design Decisions

:::lead
This chapter records the decisions that shape the system, with the
alternatives considered and the reason each was set aside. It names the
architectural style they produce, and closes by showing how the decisions
constrain one another.
:::

## 4.1 Platform and Target Device

A constraint, not a decision, stated first because every figure in the chapter
depends on it.

The platform is Android: the development environment is Windows and an iOS
build needs a macOS toolchain that is not available. The device is the Samsung
Galaxy Z Flip5 named in 1.4.1, read from the handset with `adb shell getprop`,
not from a specification sheet. It was not selected against alternatives. It
is the handset this project had, which 3.5.1 records as C1, and every figure
below describes it and no other.

An emulator is useful during development and is not a target, because it
measures neither real camera behaviour nor thermal throttling, the two unknowns
the measurement exists to resolve.

## 4.2 Pose Estimation Engine

Pose estimation sets the ceiling for everything after it: a joint absent from
the model's output cannot be observed by any rule downstream.

**Latency decides, and it decides twice.** NFR-P3 bounds the 95th percentile
of the per-frame path at 65 ms, and NFR-P2 sets a frame-rate floor of 22 fps,
which 3.4.1 derives from the confirmation window. The second reaches further,
because that window is counted in frames, not in milliseconds, so every frame
per second buys response time as well as a smoother signal.

**Licence is a product constraint, not a formality.** A copyleft licence that
propagates to the application is a decision taken now whether or not it is
noticed now.

**Topology is headroom, not a requirement.** The COCO seventeen-keypoint layout
stops at the ankle, with no heel and no toe, and all six faults this project
retains are expressible in it. It eliminates nothing here, and 4.6 is what
makes the headroom matter.

### 4.2.1 Shortlisting on Published Evidence

**Table 4.1** Pose engines shortlisted on published evidence

| Engine | Topology | Licence | Android integration | Model swappable |
|---|---|---|---|---|
| MediaPipe Pose Landmarker | 33 landmarks, heel and foot index included | Apache 2.0 | First-class Tasks API | Yes |
| MoveNet | 17, COCO | Apache 2.0 | TFLite, with a sample application | Yes |
| RTMPose | 17 COCO, 26 in the Halpe variant | Apache 2.0 | ncnn export plus glue code | Yes |
| YOLO-pose | 17, COCO | AGPL-3.0, or a paid commercial licence | Export path required | Yes |
| ML Kit Pose Detection | 33 landmarks | Proprietary, free to use | Lowest, through Play Services | No |

**The list differs from the one in 2.2.5 and the difference is deliberate.**
That table surveys what the literature and the vendors publish, so it carries
BlazePose, which is the paper behind MediaPipe Pose Landmarker and is not
itself shipped as an engine. This table is a shortlist for selection, so it
carries the shipped form instead, and it adds YOLO-pose and ML Kit, which
enter on licence and integration, not on anything published about accuracy.

Published performance figures exist for some of these and are not used to
choose. The BlazePose figure is over 30 frames per second on a Pixel 2
(Bazarevsky et al., 2020), and the MoveNet figures are latency on a Pixel 5
(TensorFlow Blog, MoveNet, 2021). Neither device is the handset this project
targets, so those figures establish feasibility, which 2.2.5 covers, and they
settle no choice on this handset.

Three options fall on the table above. **YOLO-pose** carries a licensing risk
and offers nothing over the survivors, so the risk buys nothing. **RTMPose**
needs an ncnn export and glue, and the deployability of its 26-keypoint variant
here is unverified: a research task standing where a dependency should be. **ML
Kit** publishes no latency figures, no accuracy figures and no way to
substitute the model, and a system whose claim is that its behaviour can be
checked cannot rest its perception layer on one that publishes nothing about
its own. It is kept as a fallback.

Two candidates survive, and nothing on the table separates them. Deciding
between MediaPipe and MoveNet on inspection would be deciding on preference.

Published figures cannot settle it. The ones that exist are from a Pixel 2 and
a Pixel 5, which is the point 2.2.5 makes.

The client cannot settle it either. A frame rate measured inside the
application carries the application's own work inside it, so a comparison taken
there would weigh everything around the engine as heavily as the engine.

What the decision needed was a small instrument that runs one engine on one
device and records nothing else. That is the benchmark application: four
classes, fewer than fifteen hundred lines, no part of the product, and
described in 9.3.2. Both candidates were measured through it on the target
handset, in one run.

### 4.2.2 The Engine Benchmark

The instrument is described in 9.3.2 and its runs are kept in the repository
of Appendix A. Three points bear on the table below.

**The benchmark runs the engine, not the product.** It has no constraint
evaluation, no trigger policy and no audio, so NFR-P1 cannot be obtained from
it at all and the comparison against NFR-P3 is favourable to the pipeline by
whatever the missing stages cost.

**The device was not cold.** Battery temperature climbed from 34.1 C at the
start of the sweep to a peak of 39.0 C, so a configuration measured late began
warmer than one measured early. Here that runs against the winner.

**An earlier sweep measured a client defect and is superseded.** It put frame
preparation at 44 ms against an allocation of 15. That was not the engine: the analyzer was rotating each frame in software
when the engine accepts the rotation as a parameter. Removing it cut median
preparation to 10 ms on the identical MediaPipe Lite GPU configuration, left
median inference at 50 ms against 52, and took its frame rate from 17.70 to
29.84. An engine comparison taken while a fixed per-frame tax dominated every
row would have been a comparison of the tax.

### 4.2.3 Results of the Benchmark

**Table 4.2** The engine comparison as measured on the target device

| Engine | Delegate | Frames per second | Inference, median | Preparation, median | Total, 95th percentile | Knee jitter | Battery at start |
|---|---|---|---|---|---|---|---|
| MediaPipe Lite | CPU | 27.61 | 80 ms | 9 ms | 107 ms | not measured | 34.1 C |
| MediaPipe Lite | GPU | 29.84 | 50 ms | 10 ms | 71 ms | 0.00045 | 35.9 C |
| MediaPipe Full | CPU | 18.29 | 104 ms | 11 ms | 137 ms | 0.00040 | 36.9 C |
| MediaPipe Full | GPU | 29.85 | 55 ms | 11 ms | 76 ms | 0.00028 | 37.1 C |
| MediaPipe Heavy | CPU | 5.86 | 225 ms | 12 ms | 262 ms | 0.00045 | 37.7 C |
| MediaPipe Heavy | GPU | 23.99 | 91 ms | 11 ms | 124 ms | 0.00024 | 38.2 C |
| MoveNet Lightning | CPU | 26.89 | 20 ms | 7 ms | 36 ms | 0.00066 | 39.0 C |
| MoveNet Lightning | GPU | 29.57 | 13 ms | 7 ms | 27 ms | 0.00111 | 38.5 C |

The deciding sweep, on the device in 4.1, in the order printed, 60 measured
seconds each at 720 by 1280. The repository in Appendix A holds the run and
its data.
Total is preparation plus inference for one frame, the quantity NFR-P3 bounds
at 65 ms. Jitter is the mean frame-to-frame movement of the knee with the
subject still, in normalised units, and measures how quiet the model is, not
how accurate it is.

**One row is not a result.** The benchmark recorded that the framing gate timed
out on MediaPipe Lite CPU and that it ran without a confirmed subject, and its
knee detection rate is zero. Its timing columns measure the engine on an empty
scene; its landmark columns measure nothing. It is printed with the gap visible,
and at 107 ms it misses NFR-P3 by 42 ms whatever was in front of the camera.

**Frame rate no longer separates the top of the table.** Four configurations
sit between 26.89 and 29.85 fps, which is the camera's 30 fps ceiling, not a
property of any model. In the superseded sweep nothing reached it and frame
rate was the discriminator; here it is saturated, and what matters is the
latency headroom underneath.

**Two configurations meet NFR-P3 and both are MoveNet**, at 27 ms on the GPU
and 36 ms on the CPU. The best MediaPipe configuration is Lite on the GPU at 71
ms, and Full, Heavy and the two CPU variants follow at 76, 124, 137 and 262.

**MediaPipe Lite on the GPU straddles the bound instead of failing it.** The
same configuration and build returned 60 ms on a cold device in an earlier
run, 71 ms at 35.9 C here, and 79 ms at 36.8 C immediately afterwards. The
engine is not inconsistent; the device is warm. A configuration whose
compliance depends on the handset being cold complies at the start of a
session, not at minute ten, which is what NFR-P4 exists to catch. MoveNet on
the GPU has 2.4 times the bound in hand, and it ran last at 38.5 C, warmer
than every MediaPipe row, so the thermal confound favours the loser.

**What MoveNet gives up is jitter.** The knee moves 0.00111 of a normalised unit
per frame with the subject still against 0.00045 for MediaPipe Lite on the GPU,
making MoveNet the noisiest model in the table by 2.5 times. Two assumptions
turn that into judgeable units and neither is firm: the metric is a
straight-line distance in coordinates that 6.2.1 shows are not a length, giving
0.8 pixels horizontally and 1.4 vertically, and the angle conversion needs a
femur length the record does not store, taken at 256 pixels. The result is
roughly 0.3 degrees of knee angle per frame, an order of magnitude under the 6
and 10 degree thresholds it has to support, and that holds with both
assumptions wrong by a factor of two.

**Decision. MoveNet Lightning, on the GPU delegate.** Over MoveNet on the CPU
on latency headroom, 27 ms against 36, which leaves more of the handset free
for the rest of the pipeline. Over every MediaPipe configuration because none
meets the requirement on a warm device.

### 4.2.4 Verification of the Chosen Engine

The adapter between the output tensor and the assessment layer is written by
hand, and MoveNet emits each keypoint as row, column and score, not x, y and
score. Read in the obvious order, that transposes every landmark while leaving
every value inside its valid range, which is a system that fails silently.

The check is agreement with the other engine measured. Over four 60-second
runs of a subject standing still, three on MoveNet and one on MediaPipe Lite
on the GPU, every MoveNet knee median fell within 0.035 of frame width and
0.015 of frame height of where MediaPipe put the same joint, with left and
right on the correct sides. A transposed axis would have moved a knee by
several tenths. The four runs are in the repository of Appendix A, and the
medians are in their per-frame files.

This rules out a class of integration defect and nothing more. There is no
ground truth in it, so both engines could be wrong together. The subject also
stood between runs instead of holding one position, so part of the
disagreement is the subject.

### 4.2.5 Limits of the Benchmark

**NFR-P4 is not answered by this sweep.** Sixty seconds cannot show a thermal
limit that arrives in the ninth minute, and at the time this comparison was
made the only ten-minute runs on record were on MediaPipe, before the
preparation fix. 9.4.1 reports a ten-minute run on the configuration this
sweep chose.

**The jitter has a known cost and it was paid once already.** The segmenter
tests whether the rep driver has stopped moving in order to name the bottom of
a movement, and that threshold had been set at 0.05 degrees per frame against
MediaPipe. MoveNet's noise floor at the knee is six times that, so the test
could never be satisfied and the phase it gates was never entered: a recorded
set of ten deliberately shallow squats raised nothing at all. A
threshold calibrated against one engine's noise is a hidden dependency on that
engine, and swapping the engine exposed it where failure was silent.

**The jitter columns compare two scores that are not the same quantity.** The
benchmark counts a knee as present at a fixed floor of 0.5, while MediaPipe
reports a visibility and MoveNet a keypoint heatmap score; on the same standing
pose the knee scored 0.986 under one and 0.761 under the other. Both cleared
the floor standing, so the reading here holds, but it would not in a flexed
position where MoveNet's score falls further.

**Nothing here measures angular accuracy.** Jitter is repeatability with the
subject still, not correctness. The choice is supported on everything measured
and untested on that axis, which is the position 4.5.4 records for the
thresholds.

**The comparison is between two engines, not five.** The other three were
eliminated in 4.2.1 on licence, integration cost and disclosure, none of which
a benchmark would have changed.

**What would reverse it.** A ten-minute run showing MoveNet losing the
frame-rate floor under sustained load, which would promote MediaPipe Lite on
the GPU and make NFR-P3 unmeetable on this handset. Or the landmark noise
proving to change a verdict on recorded sets, which reopens the decision with
MediaPipe Full on the GPU at a cost of 49 ms of 95th-percentile latency.

## 4.3 Client and Backend Stack

Three questions settled together because they are one argument: what the client
is written in, what runs where, and what the server is for. The hot path is a
per-frame pipeline sustained for minutes, and every abstraction between the
camera and the pose engine costs a buffer copy or a serialisation step inside a
loop that 3.4.1 shows has no room.

### 4.3.1 Client Framework

**Table 4.3** Client frameworks compared

| Criterion | Native Kotlin | Flutter | React Native | Unity |
|---|---|---|---|---|
| Direct camera frame access | CameraX, first class | Through a channel, a copy per frame | Through a native module | Indirect |
| TFLite support on Android | First-class, the reference runtime | Community bindings | Community bindings | Limited |
| Overhead inside the per-frame path | None | A bridge crossing per frame | A bridge crossing per frame | Engine overhead |
| Control of the GPU delegate | Direct | Indirect | Indirect | Indirect |
| Benefit from being cross-platform | Not applicable | Unrealised | Unrealised | Unrealised |
| Interface capability for this product | Sufficient, with Compose | Strong | Strong | More than needed |

**Decision. Native Android in Kotlin: CameraX for capture, TFLite for pose,
Jetpack Compose for the interface, and one JSON file per set for the local
store.**

The cross-platform options are rejected on one sufficient ground. Their
principal benefit is serving iOS, which 4.1 excluded, while their principal
cost is a bridge crossing inside the one path with a hard deadline. That is not
a trade-off; it is one side of a trade with nothing on the other.

### 4.3.2 Location of the Computation

**Table 4.4** Where the computation runs: four placements compared

| Criterion | All on device | Pose on device, assessment on a server | Frames streamed to a server | On device, records synchronised |
|---|---|---|---|---|
| Satisfies NFR-P1 | Yes | No, the network is in the loop | No | Yes, the network is never in the loop |
| Image data leaves the device | No | No, landmarks only | Yes | No |
| Works with no connectivity | Yes | No | No | Yes, fully |
| History survives the device | No | Partly | Yes | Yes |
| Running cost per user | None | Per session | High | Per synchronisation |
| Load on the handset | Highest | Lower | Lowest | Highest |

The two middle options fail on the first row structurally, not as a matter of
tuning: a network round trip inside a 300 ms budget cannot be made reliable
over mobile data, and NFR-S3 is lost with it. The first and last differ on one
row only, and keeping everything local loses the history with the phone, so a
trainee who changes handsets after a year loses the year and FR-18 does not
hold.

**Decision. The live path runs entirely on the device. Session records
synchronise to a server-side profile when a connection exists and the trainee
is signed in.** The network is used between sets and after them, never during
one, and what crosses it is the derived list in FR-22 and nothing else.

### 4.3.3 The Server

The phase 1 server has one job: hold the profile and the session history, and
reconcile them with a device that may have been offline for a week.

**Decision. A single FastAPI service in Python over SQLite.** The workload that
follows this phase is language-model orchestration, retrieval and a safety test
suite, which is where the Python ecosystem is strongest, so choosing it now
costs nothing and avoids a rewrite at the boundary.

**What this costs.** The whole compute load sits on the handset, which is the
thermal risk 4.1 recorded, and nothing in this phase provides remote
diagnostics, so a failure on a user's device cannot be investigated remotely.

**What would reverse it.** iOS entering scope. Or the handset proving unable to
carry the load within its thermal envelope, which would force assessment onto
the server and reopen 4.4 with it.

## 4.4 Immediate Feedback Path

The product claim in 1.2 is a correction that arrives inside the repetition.
3.4.1 turns that into 300 ms from fault to first audible sample, of which 60 ms
is allocated to getting sound out of the device.

A language model cannot fit that allocation.

**Table 4.5** The cost assumed for each stage of the immediate feedback path

| Stage | Assumed cost | Basis |
|---|---|---|
| Network round trip | 50 to 300 ms | Mobile data, variable, occasionally much worse |
| Time to first token | 200 to 800 ms | A hosted model, typical range |
| Generation to the end of a short utterance | 200 to 600 ms | Streamed |
| Synthesis and the start of playback | 200 to 500 ms | Cloud or on-device speech |
| Total | roughly 0.65 to 2.2 s | |

**None of these is a measurement.** They are assumptions, recorded so the
reasoning can be inspected, as 3.5.1 C5 requires. The argument does not depend
on their precision: the optimistic end consumes most of a repetition and the
pessimistic end exceeds it entirely.

A second force has nothing to do with time. A generated utterance is not fixed
in advance, so nothing guarantees the wording stays inside what the system can
support, and for a product whose claim is that every cue traces to a published
criterion, free generation in the live path contradicts the claim.

**Table 4.6** Four ways to produce a spoken cue, compared

| Criterion | Hosted language model | On-device language model | Pre-authored cue bank | Template plus synthesis at playback |
|---|---|---|---|---|
| Worst-case fault to audio | Fails the allocation | Unknown, likely marginal | Bounded: a lookup and playback | Bounded by synthesis, longer than a lookup |
| Wording fixed in advance | No | No | Yes | Yes |
| Works with no network | No | Yes | Yes | Yes |
| Traceable to the fault taxonomy | Weak | Weak | By construction | Yes |
| Can say something outside its competence | Yes | Yes | No | No |
| Cost in the live path | Moderate | High, competes with pose inference | Negligible | Low |
| Cost to add a cue | None | None | Author and render one clip | Write one string |
| Adapts its phrasing to the user | Yes | Yes | No | No |

The on-device model competes for the scarcest resource, which 4.1 records as
the thermal risk, and synthesis at playback puts a variable cost inside a 60 ms
allocation for no gain over a clip rendered once.

**Decision. A bank of pre-authored cues with pre-rendered audio, keyed by a
discrete fault code. No language model takes part in the live path.**

The system is two-tier by design: the reflex tier fires on a confirmed fault
and is a dictionary lookup and a cached clip, while the deliberative tier
belongs to the second phase, runs between sets and has no hard deadline. With
no network call, no generation and no synthesis in the live path, the
allocation is met by construction, not by optimisation.

### 4.4.1 Costs and Benefits of a Pre-Rendered Bank

Rendering the bank exposed a defect in the wording of the requirement. The
synthesiser pads every utterance with silence before the first word, measured at
95 to 111 ms across the eight cues the bank held at the time. A file whose
first sample is silent satisfies a requirement written as time to the first
sample and fails the same requirement written as time to the first audible
sample, and the difference is roughly a third of the whole budget, hidden inside
a binary asset where no test would have found it. The lead-in is now cut when
the bank is generated, keeping 8 ms so playback does not begin mid-waveform, and
3.4.1 specifies the audible sample for this reason.

**What this costs.** What the system says during a set is fixed when the cue is
authored, with no adaptation to the trainee inside the repetition, and the
audio ships in the bundle.

**What it buys, beyond the latency.** The complete set of sentences the system
can ever say during a set is finite and reviewable before release. This was not
the reason for the decision.

**What would reverse it.** Measurement showing an on-device model produces
first audio inside the allocation with output constrained to the taxonomy. Or
measurement showing even the cached path misses the allocation, which would
force the trigger policy to fire earlier in the movement.

## 4.5 Movement Assessment Approach

The assessment layer takes a stream of landmarks per frame, and 4.4 fixes its
output: a discrete fault code from a closed set, plus a repetition count. A
design emitting only a continuous quality score cannot key the lookup.

Four forces. **There is no labelled training data and no budget to produce
it**, where a supervised classifier needs hundreds to thousands of labelled
examples per fault per exercise. **Every cue must trace to a documented
reason**, which is O6: a rule states its reason in its own text, a classifier
states a probability. **The live path shares silicon with pose estimation**,
which 4.1 flags as the scarce resource. And, cutting against the choice that
follows, **a geometric rule is not free of data**: a depth rule needs a number
to compare against, so the difference between the options is one of quantity,
not of kind.

**Table 4.7** Three approaches to movement assessment, compared

| Criterion | Learned classifier over sequences | Declared geometric constraints | Hybrid: rules segment, a model classifies | Self-supervised, with a small supervised head |
|---|---|---|---|---|
| Labelled data required | Hundreds to thousands per fault | Tens of clips to set a threshold | High | Moderate, and expert-labelled |
| Available to this project | No | Yes | No | No |
| States why it fired | No, a probability | Yes, the violated constraint | Partly | No |
| Traceable to the taxonomy | Weak | By construction | Partly | Weak |
| Cost in the live path | Model inference per repetition | Arithmetic per frame | Model inference | Model inference |
| Deterministic and unit-testable | No | Yes | Partly | No |
| Cost of a new exercise | Retraining, and new labels | Authoring a specification | Retraining | Retraining |
| Handles subtle or compound faults | Better | Only what the geometry shows | Better | Best |
| Published precedent | Common | Pose Trainer, in 2.2.6 | Common | Fitness-AQA, in 2.2.6 |

The second row decides it. Three options are stronger on the last row and all
three are unavailable, because each needs a labelled corpus that does not exist
here. Choosing one would mean either inventing labels or not evaluating the
result.

**Decision. Movement assessment is geometric constraints over landmark
trajectories, declared per exercise, with absolute thresholds that the system
states and the user is measured against.**

### 4.5.1 Origin of the Standard

The alternative is a per-user reference measured before the first set, and this
project built one before removing it. It answers a real objection: a trainee
whose ankle mobility does not permit a full squat will be told to go deeper on
every repetition by a system holding one number for everybody, and 3.4.3 records
that a cue the user cannot act on is the most damaging failure this product has.

It is answered in the wrong place, for three reasons in order of weight.

**A product that asks the user what correct looks like has inverted its own
premise.** The purpose in 1.1 is that the system knows what a correct
repetition is and the user does not. A calibration step grades the user against
their own demonstration, so a wrong demonstration becomes the standard and is
confirmed on every set afterwards. The failure is silent and it is worst for
exactly the users the product exists for.

**The published sources give absolute criteria**, so the calibration was
discarding evidence the project already had. The Functional Movement Screen
defines adequate squat depth as the femur below horizontal, a statement about
the body, not about a particular body. Implemented literally, that is the hip
landmark at or below the knee landmark.

**A fixed criterion removes a class of invented number.** A threshold expressed
as an offset from a calibration needs both the procedure and the offset, and
the offset has no source.

The objection the calibration was built for remains. The containment is not a
softer threshold. It is a different response: a trainee who cannot reach the
position should be told once, as an observation about mobility, instead of
being cued every repetition. That path is specified and not built, and 9.1 records it
among what this phase left out.

### 4.5.2 Criterion and Tolerance

A threshold of exactly zero would have the system speak about differences it
cannot resolve. Ten squats performed at a deliberately constant depth gave a
standard deviation of 0.0107 at the deepest point of each repetition and a
range of 0.0163 either side of its centre. At zero, those ten split six passes
to four faults, which is the measurement's own noise reported as a difference
in the trainee's form.

The threshold is set 0.0209 below the criterion, at which all ten pass. The
direction is the one 3.4.3 requires, since a false positive costs more than a
missed fault. In degrees of femur angle that is about six, a conversion needing
a femur length the recording does not store and which was taken at 256 pixels.
**The threshold itself is in recorded units and does not depend on that
assumption.**

Two further things this number is not. It is not from a source, and the
specification records its threshold source as empty instead of citing the FMS
for a tolerance the FMS does not give. And it mixes the trainee's variation
between repetitions with the measurement's noise on an identical position,
which this procedure cannot separate.

The same procedure sets the two hip thresholds in the push-up and the plank;
6.4.2 gives those distributions. The principle is that where a published
criterion exists it is implemented directly, where a tolerance is needed it is
measured and labelled as measured, and where neither exists the number is
marked provisional in the file carrying it.

### 4.5.3 Revisions Prompted by Authoring

**A published criterion can be a better design than the one it authorises.**
Forward lean was first written as an absolute 45 degrees, which is wrong in a
way worth recording: lean in a bodyweight squat is set largely by
femur-to-torso proportion and ankle mobility, neither under the trainee's
control, so a fixed angle fires constantly on a long-femured trainee squatting
correctly and never on a short-limbed one genuinely over-pitching. The
Functional Movement Screen compares the upper torso to the tibia within the
same frame, which adapts to the body without asking the body anything.

**Each repetition has to be judged on its own, and the obvious implementation
does not do that.** A fault evaluated over a set naturally tracks the most
violating value seen so far, which is right for a deviation that can appear at
any moment and wrong for one describing a repetition as a whole. A trainee who
squats shallow five times and then once slightly deeper, still above the line,
has performed six faulty repetitions; a running extreme reports the deepest and
clears the rest. The format therefore distinguishes a fault judged continuously
from one judged once per repetition, the second decided from samples collected
within that repetition and discarded at its boundary.

**The declared camera view and the observable fault set are one decision, not
two.** A measurement taken along the axis the camera looks down is not
available at any accuracy. Knee valgus is a frontal measurement while the
squat declares a side view, where the two knees project to nearly the same
point; the engine still returns the occluded side, but it is an inference, and
a threshold on an inference fires at random. The fault was removed, not
approximated, as was push-up elbow flare, and both exclusions are recorded in
the specification files themselves.

### 4.5.4 Limits of the Approach

**The thresholds rest on one subject and one session.** Every source located
establishes that a deviation is a fault and gives an observable condition for
it; none gives the quantity at which the fault begins. The tolerances were
measured on the author, performing the fault on purpose, in a single session
per exercise. A deliberate fault is larger than one appearing under fatigue, so
every detection rate derived from those recordings is an upper bound. The
format records the taxonomy source and the threshold source as separate fields,
and the threshold field is empty for every fault in the three files.

**No independent labelling has scored the rules.** Certified trainers named
the faults, and a trainer confirmed that each recording performs the fault its
set is named for. Neither is a labelling pass: nobody has watched the footage
without seeing the system's output and said, in their own words, what they
observed. The detection figures in 9.4.3 are therefore scored against the
instruction each set was performed to, not against an independent reading of
what the video shows. 10.4 fixes the protocol for that pass, which belongs to
the phase whose deliverable is an accuracy figure.

**Only geometrically observable faults can be detected.** Tempo, control and
bracing are outside this method, and 2.1.2 shows they are outside the whole
category, not outside this choice alone.

**A trainee who cannot reach the standard is told so on every repetition**,
which is the cost of removing the calibration and is not yet contained.

**Compound faults are not modelled.** Two simultaneous faults produce two
codes, and the trigger policy decides which is spoken.

**What would reverse it.** An expert-labelled corpus becoming available,
making the self-supervised option viable for faults the rules cannot separate.
Or rules failing to separate a named fault from correct execution on recorded
clips, which would require that fault to be removed, with the removal stated
and nothing approximated.

## 4.6 Exercise Extensibility Mechanism

O3 commits the system to adding an exercise without hand-written rules, and 2.1.3
is why it matters: no surveyed product discloses how an exercise is added at
all. If a reviewer asks how the third exercise was added and the answer
involves writing a class, the claim fails in public.

**Table 4.8** Four extensibility mechanisms, compared

| Criterion | A class per exercise | A declarative specification | An embedded scripting language | A model per exercise |
|---|---|---|---|---|
| Adding an exercise requires code | Yes | No | Yes, script code | No, but it requires data |
| Readable by a non-programmer | No | Yes | No | No |
| Reviewable against the taxonomy | Hard, the logic is scattered | Yes, one file per exercise | Partly | No |
| Testable with no device | Partly | Yes, data in, codes out | Partly | No |
| Expressiveness | Unlimited | Bounded | High | High |
| Risk of divergence between exercises | High, each author improvises | Low, the schema constrains | Moderate | Not applicable |
| Available to this project | Yes | Yes | Yes | No, it needs labels |

A class per exercise is what the category appears to do and is the thing O3
exists to avoid. A scripting language buys expressiveness this phase does not
need and gives up reviewability.

**Decision. An exercise is added by authoring one declarative specification
file. A single generic evaluator executes it, and the evaluator is the only
code.**

**Table 4.9** What a specification file declares, block by block

| Block | Contents |
|---|---|
| `landmarks` | Which landmarks this exercise depends on |
| `rep_driver` | One scalar signal, how it is extracted, and hysteresis bounds for segmentation |
| `phases` | Named intervals over that signal |
| `faults` | Per fault: a code, whether it is judged every frame or once per repetition, the phases it is scoped to, the constraint, the threshold, and the provenance of that threshold |
| `excluded_faults` | Faults considered and not implemented, each with its reason, so an absence is visible as a decision, not an oversight |
| `cues` | Fault code to audio asset, keyed by language |
| `trigger` | Confidence floor, confirmation window, per-set rate limit |
| `framing` | The camera placement the exercise assumes, used by the pre-set check |

The provenance field is not decoration. Putting it in the schema means a
specification cannot be authored without answering where its numbers came from.
It is also the only field an author can fill badly without the evaluator
noticing, which is why the trainer review is what closes it.

### 4.6.1 Bounds of the Extensibility Claim

**Table 4.10** What each exercise beyond the first cost the evaluator

| Exercise | New measurement function | Other evaluator feature |
|---|---|---|
| Bodyweight squat | the initial vocabulary | none |
| Push-up | `signed_offset_from_line` | none |
| Plank | none | `reports: duration` |

`signed_offset_from_line` was needed because hip sag and hip pike are opposite
deviations of the same body line, take opposite cues, and cannot be separated
by the interior hip angle, which falls below 180 degrees for both. `reports:
duration` was needed because a plank's result is seconds, and reporting one
repetition for a ninety-second hold would be true and useless.

A third feature came later, and from no new exercise. The per-repetition
evaluation mode in 4.5.3 was written to correct the squat after a recorded set
showed the original mode reporting the wrong verdict. It is counted because it
changed both the evaluator and the schema, and it is a different kind of cost:
the other two were the price of reaching a new movement, this was the price of
getting the first one right.

The claim is therefore stated as:

> Adding an exercise requires no change to application code once the
> measurement vocabulary it needs, and the movement category it belongs to,
> are supported. The three exercises in this phase required two evaluator
> features between them: one measurement function and one scoring mode. A
> fourth exercise in either category requires neither.

The ceiling was predicted and met where predicted: a movement needing state
beyond the declared phases was recorded in advance as out of reach until the
evaluator gained a feature, and the plank cost exactly one feature for that
reason. What makes the claim worth anything is that the vocabulary converged.
The plank was authored after the push-up, for an unrelated fault, and reached
`signed_offset_from_line` independently. A format requiring a new function per
exercise is a scripting language with extra steps; one shared function across
two exercises is the first evidence that this one is not. The evaluator carries
eight measurement functions, of which the three specifications use five, and it
holds no branch on any exercise name.

**What this costs.** No code does not mean no work. A new exercise still needs
clips to set its thresholds, an authored and rendered cue per fault, a framing
definition and validation.

**What would reverse it.** A fault proving inexpressible as a declared
constraint, which would force a scripting escape hatch or a narrower claim. Or
the evaluator accumulating exercise-specific branches, which would mean the
class-per-exercise option had arrived through the back door.

## 4.7 Architectural Style

The question asked of any system is what shape it has, and it is two questions
wearing one name. How the system divides across machines is one. How the
software inside the client divides is another. A system answers them
independently, and collapsing them is what produces an answer like "it is
layered" to a question about deployment.

Neither answer here was chosen from a menu. Both follow from decisions already
made in this chapter, which is why this section comes after them.

### 4.7.1 Division Across Machines

**Table 4.11** Four arrangements across machines, and what each would mean here

| Arrangement | What it would mean | Why not |
|---|---|---|
| Single tier, device only | No server at all. A trainee's history never leaves the phone | FR-18 requires that history on a new device. With no server there is nothing to restore it from |
| **Client-server, two parts** | The handset carries the live path; a server holds the profile and the history | **Chosen** |
| Microservices | The server divided into separately deployed services | One developer, one store, one deployment. The division costs operational work and buys an independent scaling that nothing here needs |
| Peer to peer | Devices reconcile their history with one another | A session has one device in it, and a trainee's history has no peer to reach |

4.3.2 put the computation on the device and 4.3.3 gave the server one job.
Those two decisions already settled this; what 4.3 did not do is name the
result. The name matters because it is what a reader checks the privacy claim
against: a two-part system with one crossing can be shown to carry no video
over that crossing, and 5.3 shows it.

### 4.7.2 Division Inside the Client

**Table 4.12** Three ways the client could be structured, and what each would mean here

| Structure | What it would mean | Why not |
|---|---|---|
| Single tier | Camera, model, rules and interface in one body of code | The evaluator could then not run without a device, and NFR-A4 requires that it can |
| **Layered, in four** | Each layer defined by what it is forbidden to know | **Chosen** |
| Model-view-controller | A controller mediating between a model and a view | It describes how the interface is organised and says nothing about where the pose model and the evaluator sit, which is the division the requirements here fall on |

The presentation layer does use the platform's model-view-viewmodel idiom
inside itself, because that is how Android and Compose are written. That is a
pattern within one layer, not the structure of the system, and 7.1 shows where
it sits.

**Decision. A client-server system in two parts, whose client is layered in
four, with the presentation layer following the platform's model-view-viewmodel
idiom.** 5.2 gives the four layers and what each one is forbidden to know.

**What this costs.** Four layers means one of them exists only to convert
between two representations, and 4.2.4 records what that layer costs when it is
wrong. Keeping the assessment layer free of the platform also means anything
platform-specific has to be lifted out of it, which is why the capture
timestamp is passed in to the evaluator and never read inside it.

**What would reverse it.** Assessment moving to the server, which 4.3.3 already
names as the consequence if the handset cannot carry the load inside its
thermal envelope. The client would then collapse to two layers and the server
would gain the one it lost.

## 4.8 Dependencies Between the Decisions

![What constrains what across the decisions of Chapter 4](figures/out/fig-4-1-decision-dependencies.png)

**Figure 4.1** What constrains what. Dashed boxes are not decisions: one is a requirement and one is a constraint, and the chapter is ordered so that nothing is argued before the thing that bounds it.

Two of the roots in Figure 4.1 are not decisions. The response-time budget derived in 3.4.1 removes
a language model from the live path in 4.4 and sets the frame-rate floor the
engine is measured against in 4.2, and the handset in 4.1 is what every figure
in the chapter is a figure about.

Three dependencies run in the direction a reader would not expect.

**The feedback path constrains the assessment layer instead of consuming
whatever it produces.** Because the cue is a lookup on a discrete code, the
assessment layer has to classify, not score. A design emitting a continuous
quality value would be reasonable in isolation and unusable here.

**The engine bounds the extensibility claim.** The format declares the
landmarks an exercise depends on, so the set of exercises that can ever be
declared is bounded by what the engine emits. The engine chosen in 4.2 stops at
the ankle, so a future exercise whose fault needs the heel or the toe is not a
specification away; it is an engine away.

**The engine's noise reaches the thresholds, which the arrows do not show.** A
measurement noisier than the quantity being decided cannot support a threshold
on it, so the number in 4.5.2 is a property of the engine in 4.2 as much as of
the movement. 4.2.5 records the one place where that dependency was left
implicit and failed silently.

:::lead
This chapter has argued the platform, the pose engine, the stack, the feedback
path, the assessment approach and the extensibility mechanism, each against the
requirement that bounds it, and has named the architectural style they
produce. The chapter that follows
takes them as given and puts them together.
:::
