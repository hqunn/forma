# Chapter 9 - Implementation and Results

:::lead
This chapter reports what was built and what it measured. It states the scope
of the build, what was implemented, the method behind each figure, the
results, and the boundary of what those results establish.
:::

## 9.1 Scope of the Build

This phase builds the part of the product that decides whether the rest is
worth building: the path from a camera frame to a spoken correction, running
on a handset, for three exercises.

**What was built.** The assessment library and its specification format, a
mobile client carrying camera, model, audio and eleven screens, a separate
benchmark application for measuring the engine, and an offline replay harness
that scores recorded video through exactly the shipped logic. Three exercise
specifications, six faults, and a cue for each.

**Three parts of that client are easy to miss in a list of screens.** The
camera permission screen states what the camera is for and that nothing
leaves the device, which is FR-21 put where the trainee is deciding rather
than in a policy. The specification error screen is what FR-23's rejection
looks like from outside: the file named and the check it failed, instead of a
half-built screen. And the display is held awake for the length of a set,
which is FR-39, because a set is minutes long and nobody touches the phone
during it. None of the three is a screen a trainee chooses to visit, and all
three are in the build.

**What was designed and not built in the client.** The language the cues are
spoken in is a row on S9 in 8.3 and is not on the settings screen in the
build: the specification format keys every cue by language, three
specifications ship one language each, and nothing in this phase had a second
to choose between.

**What was deliberately left out.** Everything in 1.4.2's second phase: no
language is generated anywhere in this system. There is no programme
generation, no nutrition, and no conversational layer. The server is specified
and its contract is fixed by FR-16 to FR-18; it is not built in this phase,
and 12.1 records that against the objective it serves. **FR-11, creating an
account and signing in, goes with it**, since there is nothing to sign in to.

**The record's `record_id` is designed and not yet written.** 7.5 carries it
because FR-16 requires an identifier minted on the device, and the shipped
writer names a record by the moment it ended. 7.6.4 gives the one pass that
mints the field for records written before it existed.

**FR-15, deleting a session, is also not built, and it has no such excuse.** A
record is one file in the application's own storage and removing it needs no
server. It is named here instead of left for a reader to notice.

The mobility observation argued in 4.5.1, which tells a trainee once that a
position is out of reach instead of cueing it on every repetition, is
specified and not built either.

The bar for this phase was set by the supervisor and is narrower than a
shipped product: a proof of concept, a demonstration and a prototype. The
measurements below are reported against that bar.

## 9.2 Implementation

**Table 9.1** What was built, in files and lines

| | Files | Lines |
|---|---|---|
| `assessment`, main | 9 | 2,057 |
| `assessment`, tests | 12 | 2,201 |
| `app`, main | 12 | 3,184 |
| `app`, tests | 1 | 129 |
| Benchmark application | 4 | 1,483 |
| Replay harness | 1 | 680 |
| Specifications | 3 | 538 |

Two ratios in that table are the ones worth reading.

**The assessment module has more test code than production code**, 2,201 lines
against 2,057. That is a consequence of the module having no Android
dependency: because a recorded landmark sequence can be replayed through it as
an ordinary unit test, testing it is cheap enough to be worth doing
thoroughly.

**The specifications are 538 lines for three exercises**, and most of that is
provenance, not rules. Each fault carries the source its definition came from
and the derivation of its threshold, in the file, because the format will not
accept a fault without them.

The client is Kotlin on Android: CameraX for capture, TFLite for pose,
Jetpack Compose for the interface. A set is written as one JSON file in the
application's own storage and read back from there, so there is no database
and no schema migration to carry; 7.5 lists what a record holds. The
assessment library depends on nothing but a JSON parser.

## 9.3 Measurement Method

Three instruments, each measuring something the others cannot.

**The benchmark application** drives the pose engine and nothing else, so it
measures frame rate and per-frame latency and can measure nothing downstream
of the engine. 9.3.2 describes it.

**The test suite** runs the assessment layer against synthetic landmark
sequences on a desktop JVM, with no device in the loop. It establishes that
the evaluator does what the specification says, which is a different question
from whether the specification describes the movement correctly.

**The replay harness** closes the gap between the two. It runs a recorded
video through the shipped model file with the same letterbox, the same
presence floor, the same visibility floor, the same median smoothing, the same
hysteresis and the same rules as the handset, and writes a per-frame record
and a per-repetition verdict. Because the recordings are scripted, the correct
answer for each is known before the system is run against it.

**One caveat applies to every replay figure and is stated once here.** The
harness runs TFLite on the desktop CPU, while the handset runs the GPU
delegate. Verdicts are unaffected, because the model file and the arithmetic
are identical; timings from the harness are not comparable to the device and
none is quoted.

### 9.3.1 The Recorded Dataset

Ten sets, filmed in one session in a single camera position, left side to the
camera at hip height.

**Table 9.2** The ten recorded sets

| Set | Exercise | Performed | Scripted condition |
|---|---|---|---|
| `SQ-CLEAN` | Squat | 10 reps | correct |
| `SQ-SHALLOW` | Squat | 10 reps | stop above parallel |
| `SQ-LEAN` | Squat | 10 reps | pitch the torso forward |
| `PU-CLEAN` | Push-up | 10 reps | correct |
| `PU-SAG` | Push-up | 10 reps | hips dropped |
| `PU-PIKE` | Push-up | 10 reps | hips raised |
| `PU-RANGE` | Push-up | 10 reps | body line held, range of motion varied |
| `PL-CLEAN` | Plank | 44.7 s | correct |
| `PL-SAG` | Plank | 41.2 s | hips dropped |
| `PL-PIKE` | Plank | 47.2 s | hips raised |

`PU-RANGE` is a negative control. The body line is held throughout while the
range of motion varies, so neither hip fault should fire, and it tests the two
push-up rules against a movement that changes in a way they are meant to
ignore.

**The four clean sets are not filler.** They are the only source of a
false-positive figure, and a fault detector reported without one has not been
evaluated. They were performed with the same care as the fault sets.

The repetition count in the third column is the ground truth, and it was
established independently of the system: the driver trace for each set was
examined for excursions past the entry bound, which counts repetitions without
using the segmenter's own logic. Every set contained ten.

### 9.3.2 The Benchmark Application

**What it is for.** One job, and the design follows from it: run a pose engine
on the target handset with nothing else in the frame, and write down what it
cost. Every performance figure in 4.2 and in 9.4.1 comes from it. Why it is a
separate application, and not instrumentation inside the client, is 4.2.1.

**How it is built.** Four parts, each holding one responsibility. A capture
layer takes frames from the camera and prepares them for inference. An engine
layer puts both candidates behind a single submit-and-callback interface, so
that a configuration is no more than a choice of engine family, model and
backend, and substituting one for another changes nothing else in the path. A
run controller drives whichever configuration is under test for a declared
duration and holds the state the operator can see. A metrics layer keeps one
record per frame and computes the summary from those records.

The engine layer is the part that makes the comparison worth anything. Both
engines receive the same prepared frame through the same call, so the only
difference between two runs is the engine itself.

**How a run goes.** The application moves through fixed phases. It warms up,
so the measured window excludes the first frames after a model is loaded. It
waits until the subject is framed. It measures for the declared duration. It
cools down, then writes. Three modes use that same cycle: a sweep across all
eight configurations with a cooldown between each, a single configuration on
its own, and a ten-minute endurance run.

**What it deliberately does not do.** There is no constraint evaluation, no
trigger policy and no audio. A frame rate it reports is therefore the
engine's, which is the property the whole instrument exists for, and 4.2.2
states the price: NFR-P1 cannot be obtained from it at any setting.

**What it leaves behind.** Each run writes its own directory, holding a record
per frame and a summary. A record carries preparation time, inference time,
whether a pose was returned, landmark visibility, the Android thermal status
and the battery temperature, which is where the throttling finding in 9.4.1
comes from. Every percentile this report quotes can be recomputed from those
records, and the thirty-second windows in Table 9.4 are the summary's own
buckets. The repository in Appendix A holds every run directory the report
cites.

## 9.4 Results

### 9.4.1 Perception

**Table 9.3** Perception measured against the requirements it has to meet

| Configuration | Frames per second | Total latency, 95th percentile | Requirement |
|---|---|---|---|
| MoveNet Lightning, GPU | 29.57 | 27 ms | NFR-P2 22 fps, NFR-P3 65 ms |

From the deciding sweep in 4.2.3, on the target handset. The frame rate is at
the camera's own 30 fps ceiling and the latency has 2.4 times the bound in
hand. The engine comparison that produced this configuration, and the seven it
was chosen over, is in 4.2.

**The 27 ms stops at the end of inference**, because that is where the
benchmark stops: it drives the pose engine and holds no evaluator, which is
the arrangement 9.3.2 describes. NFR-P3 runs one stage further, to the end of
assessment, and 3.4.1 allocates that stage 5 ms. The quantity the requirement
bounds is therefore a little above 27 ms, and 9.4.4 measures the stages after
it on the device. The margin is wide enough that the distinction changes
nothing: the requirement is 65 ms.

**Across the ten recorded sets, 9,893 frames were analysed and the engine
returned a pose on every one of them.** No frame was lost to detection
failure, in any exercise, in any position, including the bottom of a squat and
the floor-level positions of the push-up and plank.

#### The frame rate over ten continuous minutes

NFR-P2 is a floor for a set. NFR-P4 asks whether that floor survives a
session, which is a different question: the handset gets hot, and a thermal
limit that arrives in the ninth minute does not show up in a sixty-second
measurement.

**Table 9.4** The frame rate across a ten-minute run, in thirty-second windows

| Window | Frames per second |
|---|---|
| 0 to 90 s | 29.83, 29.77, 29.70, 29.63 |
| 120 to 330 s | 26.33, 25.97, 26.47, 25.23, 26.47, 26.23, 25.80, 26.07 |
| 360 to 570 s | 25.00, 25.20, 26.47, 25.20, 25.57, 26.27, 25.63, 25.07 |

15,961 frames over 600.1 s on the shipped configuration, MoveNet Lightning on
the GPU delegate. **The lowest of the twenty complete windows is 25.00 fps,
against a floor of 22.** The run holds the floor throughout with three frames
per second in hand at its worst.

![The frame rate across twenty windows, against the floor it has to hold](figures/out/fig-9-1-frame-rate.png)

**Figure 9.1** The axis is drawn below the floor so that the margin is visible. The rate falls once, early, and then holds for the remaining eight minutes.

Figure 9.1 plots the twenty windows with the floor drawn beneath them. The
axis starts below the floor on purpose, because a plot cropped to the data
would show a run that nearly failed instead of one with three frames per
second in hand.

The shape of the decline is the finding, not the figure. The first two minutes
run at the camera's 30 fps ceiling; the rate then settles into a band between
25.0 and 26.5 and stays there for the remaining eight minutes. Median
inference time rose from 16 ms in the first minute to 27 ms in the last,
battery temperature from 33.8 to 39.0 degrees, and the Android thermal status
reached 2. **The device throttles, the throttling arrives inside the first
three minutes, and it then stops getting worse.** The 95th percentile of the
whole per-frame path is 40 ms across the run and 41 ms over the frames after
the throttle arrives, against the 65 ms NFR-P3 allows, so per-frame latency
stays inside its own requirement at the temperature the frame rate settles at.

![Inference time and temperature across the same run, one scale to a panel](figures/out/fig-9-2-thermal.png)

**Figure 9.2** Read the two panels at the same instant. Inference steps once at two minutes and then holds, while the temperature goes on climbing, which is a device that has reached a new operating point and settled at it.

Figure 9.2 shows the two quantities behind that, read at the same instant.
They are not plotted against one another: a single pair of axes would assert
a relationship between inference time and temperature that one run cannot
establish.

**The run completed with no crash and no restart**, which is NFR-A5.

**What this run is not.** The benchmark's framing gate reached its two-minute
cap without confirming a subject, and the summary records that in its own
note: both knees cleared the visibility floor in 2.0 per cent of frames.
Every landmark column in this run is therefore void, and none is quoted.

The frame rate is not, and the run itself shows why. MoveNet Lightning is a
single-pose network of fixed cost: it runs the same arithmetic on a 192 by
192 input whether or not anybody is in it. The windows bear that out. The
window at 480 s, the only one in the second half with the subject visible in
any quantity at 9.4 per cent of frames, reads 25.57 fps, sitting between its
neighbours at zero per cent on 25.20 and 26.27. Across the twenty windows the
frame rate tracks temperature and shows no relationship to whether a body is
in shot.

**Why the gate did not open is worth recording**, because it is a property of
the instrument, not of the camera placement. The benchmark requires **both**
knees above the floor for a continuous second and a half. The product requires
the better of the two, which 6.2 explains: in the sagittal view this system
declares, the far knee is occluded by the near leg for much of a repetition.
One knee or the other cleared the floor in 43.3 per cent of frames here. The
subject was in shot in the posture the product asks for, and the benchmark
asked for a different one.

### 9.4.2 Repetition Counting

**Table 9.5** Repetition counting across the seven counting sets

| Set | Performed | Counted |
|---|---|---|
| `SQ-CLEAN`, `SQ-SHALLOW`, `SQ-LEAN` | 10 each | 10 each |
| `PU-CLEAN`, `PU-SAG`, `PU-PIKE`, `PU-RANGE` | 10 each | 10 each |

**Seven of seven counting sets exact, for a repetition count error of zero
against the NFR-A3 allowance of one.**

The three plank sets report duration, not a count, at 44.7, 41.2 and 47.2
seconds, each accumulated continuously so that a trainee who ends the set
while still in position gets the time they held.

### 9.4.3 Fault Detection

Each set scripts one condition. A fault is expected in the set that scripts
it and must not appear in the sets that do not.

**Table 9.6** Fault detection across the six faults, in the sets that carry them and the sets that do not

| Fault | Raised in its condition | Raised elsewhere | Precision |
|---|---|---|---|
| `SQ_DEPTH_INSUFFICIENT` | 10 of 10 repetitions | 0 | 1.000 |
| `SQ_FORWARD_LEAN` | 44 frames | 0 | 1.000 |
| `PU_HIP_SAG` | 273 frames | 0 | 1.000 |
| `PU_HIP_PIKE` | 199 frames | 9 | 0.957 |
| `PL_HIP_SAG` | 769 frames | 0 | 1.000 |
| `PL_HIP_PIKE` | 569 frames | 0 | 1.000 |
| **The five faults judged per frame** | **1,854 frames** | **9** | **0.995** |

**All six faults meet NFR-A1**, which requires a precision of 0.90 or better
per fault. The lowest is 0.957.

The aggregate row covers the five faults judged frame by frame. Squat depth is
judged once per repetition, so its 10 of 10 is not a quantity that can be added
to a frame count. Read the aggregate for what it is: the plank supplies 1,338
of its 1,854 frames, so 0.995 is mostly a statement about the plank.

**Every scripted condition was detected**, six of six, giving a recall of 1.00
at the level the recordings support. Squat depth, which is judged once per
repetition, was detected on 10 of 10 shallow repetitions and on none of the 10
clean ones. Each set carries one condition label, not an annotation per frame,
so recall is computed per set, and per repetition where the fault is judged
per repetition. No frame-level figure is available and none is quoted.

Three results inside that table are worth drawing out.

**Sag and pike separate completely in both exercises.** In all four of those
sets the opposite fault fired on exactly zero frames. These are two deviations
of the same body line measured by the same function with opposite signs, and
they are the pair most at risk of bleeding into one another. The bands placed
against measured neutral in 6.4.3 are what produced the separation.

**Squat depth separates with room to spare.** Clean repetitions measured
+0.012 to +0.038 and shallow ones -0.083 to -0.112, leaving a gap of 0.095
with no observation in it. The threshold at -0.0209 sits inside that gap.

![Every repetition of the two squat sets, at the value the depth rule measured](figures/out/fig-9-3-depth-separation.png)

**Figure 9.3** Twenty repetitions, one point each. The band between the two groups contains no observation from either, and the threshold sits inside it.

Figure 9.3 plots all twenty repetitions. The empty band between the two
groups is wider than the distance from the threshold to either of them, so
the verdicts do not depend on where in that band the threshold was placed.

**The forward lean also shortened the squat.** In `SQ-LEAN` the depth fault
raised on 8 of 10 repetitions alongside the lean the set scripts, and the
measurements say both deviations were genuinely present: pitching the torso
forward brings the hip up, so the squat really was shallower. Neither reading
is a false positive. The set scripts one condition, so those 8 repetitions are
excluded from the precision calculation in either direction. 4.5.4 records
that compound faults are not modelled, and this is what that looks like in
recorded movement.

The nine frames in the false-positive column are a single episode, in
`PU-RANGE`, and they are 1 per cent of that set. No fault fired on any frame
of either clean set.

### 9.4.4 The Feedback Path on the Device

Fourteen sets were performed on the handset with the application running, and
the session record timestamps the cue path. Over the twelve cues spoken by the
current build:

**Table 9.7** The feedback path on the device, measured against the budget in 3.4.1

| Stage | Measured | Allocation in 3.4.1 |
|---|---|---|
| Trigger policy, confirmation to selection | 0 ms | 5 ms |
| Selection to audio dispatch | 12 to 20 ms, median 16 | 60 ms |

The policy figure is zero because the decision is a map lookup and two counter
comparisons. The dispatch figure is the cost of starting playback of a clip
already resident in memory, which is what 4.4 chose the pre-rendered bank to
obtain.

**NFR-P1 is met.** Adding these two stages to the confirmation window, which
at the 29.76 to 29.99 fps these sets ran at is about 100 ms, gives roughly
115 ms from a fault becoming present to the audio being dispatched, against
the 240 ms the requirement allows.

What lies beyond the dispatch call is the platform's own path to the first
audible sample, which is not instrumented and is not claimed here. 3.4.1
allocates that stage 60 ms and keeps the 300 ms end-to-end figure as the
product target, not as a requirement of this phase, because nothing inside the
application can observe it.

One earlier configuration is worth contrasting. On a set recorded before the
debounce was removed, the same path measured 470 to 479 ms, of which 415 to
430 ms was the policy waiting out a timer that duplicated the confirmation
window in the wrong unit. 6.5 records why that control was set to zero; the
difference between 476 ms and 16 ms is what it was costing.

### 9.4.5 Determinism and the Test Suite

**Table 9.8** Determinism and the test suite

| | Result |
|---|---|
| Assessment module | 85 tests, 0 failures |
| Client module | 9 tests, 0 failures |

NFR-A4 requires that identical landmark input produces identical output. The
suite depends on it: every test in the assessment module replays a fixed
sequence and asserts an exact verdict, and the suite would be impossible to
write if the evaluator were not deterministic.

The tests load **the real specification files**, not copies. A specification
edited into a state the schema forbids fails the build, which is the only
arrangement under which the format's rules stay true of the files that ship.

## 9.5 Scope of the Evidence

Four boundaries on how far the figures above can be carried.

**The platform's audio tail is not measured.** NFR-P1 is stated and met to the
dispatch call, which is the last point the application controls, and 3.4.1
carries the 60 ms allocated beyond it as a product target. What a trainee
hears is therefore the measured 115 ms plus an interval this project has not
observed.

**The ten-minute run was made without a subject in frame.** Its cost per frame
is fixed by the network and does not depend on what the camera sees, which is
why 9.4.1 reads it as a result for the shipped configuration, but that is an
argument, not a second run.

**One performer, one session, and the tolerances came from the same
performer.** The sets in 9.3.1 are different performances on a different day
from the sessions that set the bands in 6.4.2, which is weaker circularity
than scoring the clips a threshold was fitted to, and still not an independent
test. The faults were also performed deliberately, and a deliberate fault is
larger than one that appears under fatigue, so the detection rates are an
upper bound.

**The expert pass is a confirmation, not yet a labelling.** A certified
trainer watched the ten recordings and confirmed that each performs the fault
its set is named for, which establishes that the fault set is the one a
practitioner looks for. The blind pass in 10.4, which replaces the scripted
labels with expert ones and reports an agreement figure, has not been run.

These figures establish that the system is repeatable and that it separates
the conditions it was given. They do not establish that a hip or a knee is
where the model says it is; no run in this report measures the engine's
angular accuracy against an independent reference.

:::lead
This chapter has reported the measurements taken on the device: the frame rate
and the per-frame latency, the detection of the six scripted faults, and the
response path as far as the dispatch of the cue. Every figure names the run
that produced it, and 9.5 states what the evidence does not reach.
:::
