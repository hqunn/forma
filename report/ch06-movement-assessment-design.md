# Chapter 6 - Movement Assessment Design

:::lead
This chapter describes how an exercise becomes a file the system can execute.
It covers the measurements, the segmentation of a movement into phases, the
detection of faults, and the selection and timing of the spoken cue.
:::

## 6.1 From Exercise to Specification

An exercise is one JSON file. A single evaluator executes it, and the
evaluator holds no branch on any exercise name.

**Table 6.1** What each block of a specification declares

| Block | What it declares |
|---|---|
| `landmarks` | The points this exercise depends on. Eight for the squat, ten for the plank, twelve for the push-up |
| `framing` | The camera placement the exercise assumes, which landmarks the measurements need, and the reminders the set-up screen shows |
| `rep_driver` | One scalar signal, how it is extracted, how it is smoothed, and the two bounds that segment it |
| `phases` | The named intervals over that signal |
| `faults` | Per fault: a code, whether it is judged every frame or once per repetition, the phases it is scoped to, the constraint, the threshold, and where that threshold came from |
| `excluded_faults` | Deviations considered and left out, each with its reason |
| `cues` | Fault code to audio asset, keyed by language |
| `trigger` | Confidence floor, rate limits, and the order faults are spoken in |

The evaluator reads the file, validates it, and refuses to load one that fails
validation instead of loading the parts that parse. A specification that names
a landmark the engine does not emit, a measurement function that does not
exist, or a fault with no cue is rejected at load with the failure named,
which is FR-23 and NFR-E3.

Three things are worth drawing out about the shape of the format.

**The provenance field is not optional.** A fault cannot be expressed without
one, so the question of where a number came from is answered when the file is
written, not when someone asks. The field separates the taxonomy source from
the threshold source, and those two are in very different states, which 6.4.2
sets out.

**Exclusions are recorded in the file that defines the exercise.** A reviewer
asking why the squat does not detect knees caving in finds the answer beside
the faults it does detect, with the reason, what was tried instead, and what
would make it expressible later. An absence with no reason beside it is
indistinguishable from an oversight.

**Nothing in the format describes an algorithm.** It declares what to measure
and what to compare it against. How a measurement is computed belongs to the
evaluator's vocabulary, which is shared across exercises and tested
independently of all of them.

## 6.2 Landmarks and Measurements

The engine emits the COCO seventeen-keypoint layout. Twelve of the seventeen
are used; the five face points are returned on every frame and no rule reads
them.

**Table 6.2** The landmarks each exercise depends on

| | Points used |
|---|---|
| Squat | shoulder, hip, knee, ankle, both sides |
| Push-up | shoulder, elbow, wrist, hip, knee, ankle, both sides |
| Plank | shoulder, elbow, hip, knee, ankle, both sides |

The evaluator carries eight measurement functions. The three specifications
use five of them.

**Table 6.3** The measurement functions, what each returns, and which exercises use them

| Function | Returns | Used by |
|---|---|---|
| `angle` | The interior angle at the middle of three points | Both repetition drivers |
| `angle_from_vertical` | A segment's angle away from vertical | The plank's hold driver |
| `y_delta` | The signed vertical difference between two points | Squat depth |
| `signed_offset_from_line` | A point's signed perpendicular distance from a line through two others | All four hip faults |
| `signed_angle_between_segments` | The difference in inclination between two segments | Squat forward lean |

Every measurement declares an aggregation. All five above use `mean_of_sides`:
the function is evaluated once for the left landmarks and once for the right,
and the two are averaged. Where one side is below the visibility floor the
other carries the measurement alone, and where both are the measurement is
unavailable and the frame contributes nothing.

Four of the faults normalise by `shoulder_ankle_length`, the distance from
shoulder to ankle, so that a hip offset is expressed as a fraction of the
body, not in image units. A trainee standing further from the camera then
produces the same number for the same deviation.

### 6.2.1 Anisotropy of the Image Coordinate Space

The engine returns each point as a pair in the unit square: the horizontal
coordinate divided by frame width, the vertical divided by frame height. The
analysis frame is 720 by 1280, so **the two axes are scaled by factors that
differ by 1.78**, and no correction is applied anywhere.

The consequence is precise. A straight-line distance computed from those
coordinates is not a length, and an angle computed from them is not the angle
the body made. Both are stable, repeatable numbers that vary monotonically
with the quantity of interest, which is enough to compare against a threshold,
and neither is a physical measurement.

The rules divide into two groups on this.

**Immune by construction.** Squat depth compares a hip's vertical coordinate
to a knee's. Both terms carry the same divisor, the horizontal scale never
enters, and the comparison is therefore exactly as true in normalised
coordinates as in pixels. This is a property of the rule. Nothing corrects for
it afterwards. It is one of the reasons the published criterion was
implemented as a vertical difference, not as a thigh angle.

**Distorted, and treated accordingly.** Every angle in the system, both
repetition drivers and the lean measurement, is read in a space where vertical
is stretched relative to horizontal. The numbers are consistent for a fixed
camera geometry, which is what the thresholds are set against, and they are
not transferable to a different frame aspect ratio without being re-derived.

The four hip faults sit between the two. `signed_offset_from_line` is a
distorted distance divided by another distorted distance taken along a similar
direction, so much of the anisotropy cancels. How much is not quantified. The
thresholds come from recordings, not from geometry. That makes the question
moot for the values in use, and relevant for any attempt to predict one.

## 6.3 Phase Segmentation

Each exercise declares one scalar signal, and everything about where the
trainee is in the movement is derived from it.

![Two measured repetitions of the squat against the two bounds that segment them](figures/out/fig-6-1-rep-driver.png)

**Figure 6.1** The knee angle across two recorded repetitions, with the band between the two bounds shaded. The count advances only where the signal climbs back past the upper bound. The breaks in the line are frames on which the driver could not be measured.

Figure 6.1 shows two recorded repetitions with the bounds in this table drawn
on them. The signal spends most of each repetition far from both, and the
frames where the decision is actually close are the few at each turning
point.

**Table 6.4** The repetition driver and its bounds, per exercise

| | Driver | Smoothing | Enters at | Completes at | Bounds |
|---|---|---|---|---|---|
| Squat | Knee angle, hip-knee-ankle | median, 3 frames | 145 deg | 156 deg | 0.8 to 8 s |
| Push-up | Elbow angle, shoulder-elbow-wrist | median, 3 frames | 120 deg | 135 deg | 0.6 to 6 s |
| Plank | Shoulder-hip line from vertical | median, 5 frames | 65 deg | 50 deg | 3 to 600 s |

**Two bounds, not one, because one bound chatters.** A single threshold
crossed by a noisy signal produces a burst of openings and closings around the
crossing point. Separating the entry from the exit means the signal has to
travel a declared distance before the state changes again, and the distance is
the hysteresis band.

**The median filter removes spikes without lagging a ramp.** A mean would drag
the measurement toward an outlier instead of discarding it, which matters most
at the turning points where the phase decision is made. The plank uses a
five-frame window because it has no fast transition to preserve and benefits
from the extra rejection.

**The duration bounds reject segments that are not repetitions.** A movement
faster than the lower bound is a twitch in the signal, not a repetition; one
slower than the upper bound is a trainee who stopped mid-movement. Neither is
counted, and neither is reported as a fault.

The phases are named intervals over the same signal. The squat and push-up
both declare four, standing or top, descent, bottom and ascent; the plank
declares two, out and holding. Faults are scoped to phases by name, which is
what keeps a depth rule from firing while the trainee is standing up.

### 6.3.1 The Hold Segmenter

A plank is not a special case in the evaluator. It is the same segmenter with
the entry comparison inverted: the segment is entered when the driver rises
past its bound and left when it falls back under the other.

What differs is only what is reported at the end. A counting exercise reports
repetitions; the plank declares `reports: duration` and reports seconds. This
is the one scoring mode the format carries beyond counting, and 4.6.1 records
it as one of the two features the three exercises cost.

Duration accumulates continuously, not at the end of the hold, so a trainee
who ends the set while still in position gets the time they actually held
instead of zero.

### 6.3.2 Origin of the Segmentation Bounds

The completion bound is the most fragile number in the three files, and it is
worth being explicit about why.

The intuition is that a repetition is complete when the joint returns to
full extension, and that full extension has a known value: a straight knee is
180 degrees, a locked elbow is close to it. Both are true of the body and
neither is true of the measurement. Read through this pipeline, with a
seventeen-keypoint estimate in an anisotropic coordinate space, the top of a
push-up measures around 150 degrees and the top of a squat around 177.

The recorded sets make a sharper point. **The fault being performed changes
the top of the repetition.** Standing between clean squats the knee reached
174 to 179 degrees. Performing the same squat with the torso pitched forward,
it reached 160 to 171, because a leaning trainee does not finish the repetition
fully upright. A bound placed on clean form therefore sits inside the spread of
the faulted form, and the set that most needs counting is the set that miscounts.

Both bounds are now set from the recordings: the lowest top observed across
every set of that exercise, with a margin below it. The entry bound is held
high instead of being lowered with it, so that the descent window the lean
rule is scoped to keeps its length.

The durable answer is a completion rule measured from where each repetition
started, instead of against a fixed angle. Such a rule would adapt to the
person, to the fault and to the session at once. It is specified and not built.

## 6.4 Fault Detection

A fault is a comparison between a measurement and a threshold, confirmed over
time. The comparison is declared; the confirmation is the part worth
explaining.

**Table 6.5** The six faults, with how each is measured, tested and confirmed

| Fault | Measure | Test | Confirm | Scope |
|---|---|---|---|---|
| `SQ_DEPTH_INSUFFICIENT` | hip y minus knee y | < -0.0209 | 3 frames, per repetition | bottom |
| `SQ_FORWARD_LEAN` | torso inclination minus tibia inclination | > 10 deg | 3 consecutive frames | descent, bottom |
| `PU_HIP_SAG` | hip offset from the shoulder-ankle line | > +0.03 | 5 consecutive frames | all phases |
| `PU_HIP_PIKE` | the same offset | < -0.05 | 5 consecutive frames | all phases |
| `PL_HIP_SAG` | the same offset | > +0.02 | 30 consecutive frames | holding |
| `PL_HIP_PIKE` | the same offset | < -0.08 | 30 consecutive frames | holding |

The confirmation window differs by exercise and by what the fault describes.
Three frames suits a squat, where the phase a fault is scoped to lasts under a
second. Thirty, one full second, suits the plank, where nothing is moving and
a fault that is real will still be there a second later. The number comes
from the recordings, not from preference. Across a clean plank, the sag
measurement drifts past its edge for a longest unbroken run of 22 frames. In
the set that performs the fault, the same measurement runs 279. A window of 30
rejects the drift with eight frames in hand.

![The longest drift in a clean hold, against the window and against a real fault](figures/out/fig-6-2-confirmation.png)

**Figure 6.2** Above, the worst case in the clean recording: the measurement sits on its own threshold and crosses it for twenty-two consecutive frames. Below, where the window of thirty sits between that drift and the run a deliberate fault produces.

Figure 6.2 puts that drift beside the window and beside the run a real fault
produces. The clean measurement is not far from its threshold; it is sitting
on it, and what separates the two cases is how long each stays across.

A second would not be acceptable in a squat and is here. 3.4.1 derives the
response budget from a repetition's descent, where a late cue describes a
repetition that is already over. A hold has no repetition to miss, so a second
spent making sure costs the trainee nothing.

### 6.4.1 Per-Repetition Judgement

One fault in the set describes a repetition as a whole, not an instant within
it, and it is the clearest case of the kind: a squat is not shallow at a
particular frame, the squat was shallow.

The natural implementation tracks the most violating value seen so far and
reports it at the end. It is correct for a deviation that can appear at any
moment and wrong for one that describes a repetition, and the failure is
specific: a trainee who squats shallow five times and then once slightly
deeper, still above the line, has performed six faulty repetitions, and an
evaluator holding a running extreme reports the deepest and clears the rest.

The format therefore carries two evaluation modes.

**Continuous.** The measurement is taken on every frame whose phase is in the
fault's declared list. A violating frame increments a streak; any frame that
does not violate, or where a landmark falls below the visibility floor, resets
it. The fault is raised when the streak reaches the declared length.

**Per repetition.** Every frame between the start and the end of the
repetition contributes a sample, regardless of phase. At the closing boundary
the samples are ranked and the n-th best is taken as the repetition's value,
compared once, recorded against that repetition number, and the buffer is
emptied.

Two details of the second mode carry weight. Taking the n-th best instead of
the single best is the noise guard, the same job the streak does for a
continuous fault, done by ranking instead of by consecutiveness. And sampling
the whole repetition, instead of only its extreme, makes the verdict
independent of the driver. That matters: the driver goes unmeasurable at the
bottom of a squat whenever the ankle leaves the frame.

Emptying the buffer at the boundary is what makes repetition six's verdict
ignorant of repetition five.

### 6.4.2 Provenance of the Thresholds

Three kinds of number appear in the files, and the specification distinguishes
them in its own fields, not in prose.

**A published criterion, implemented literally.** The Functional Movement
Screen defines adequate squat depth as the femur below horizontal, which is
the hip landmark at or below the knee landmark: a signed vertical difference
with a criterion of zero. It defines correct trunk position as the upper torso
parallel with the tibia or closer to vertical, which compares two segments
inside the same frame.

**A tolerance around a criterion, measured.** A threshold of exactly zero
would have the system speak about differences it cannot resolve. Ten squats
performed at a deliberately constant depth gave a standard deviation of 0.0107
at the deepest point of each repetition, and at a threshold of zero those ten
split six passes to four faults, which is the measurement's own noise reported
as a difference in form. The threshold is set 0.0209 below the criterion, at
which all ten pass. The 10 degrees on the lean rule is the same kind of
number, allowing for noise around the source's word *parallel*.

**A band placed against a measured neutral.** The four hip thresholds come
from recordings in which half the repetitions were performed correctly and
half with the fault exaggerated, and 6.4.3 explains why they are not
symmetric.

The specification records the taxonomy source and the threshold source as
separate fields. **Five of the six faults carry a taxonomy source and none
carries a threshold source.** That is stated here as a result, not left for a
reader to discover. Every source located for this project establishes that a
deviation is a fault and gives an observable condition for recognising it.
None gives the quantity at which the fault begins.

### 6.4.3 The Neutral Reference

A body the trainee held straight does not measure zero offset from its own
shoulder-to-ankle line. It measured **-0.030 in the plank and -0.010 in the
push-up**. The line runs to the ankle and the hip is not on it, so a correct
position sits slightly above the line by construction.

A band written symmetrically about zero is therefore asymmetric in use. At
plus and minus 0.06, the value both exercises started with, the sag edge sat
0.090 above this trainee's neutral while the pike edge sat 0.030 below it, so
pike was three times the more sensitive of the two and fired on correct form.

The four edges are now placed against the measured neutral.

**Table 6.6** The hip bands, placed against the measured neutral, not against zero

| | Measured neutral | Sag edge | Pike edge | Distance either side |
|---|---|---|---|---|
| Push-up | -0.010 | +0.03 | -0.05 | 0.040 |
| Plank | -0.030 | +0.02 | -0.08 | 0.050 |

Both exercises are now symmetric about the neutral that was actually measured,
which is what the symmetric-about-zero band had been trying to achieve. The
numbers differ between the two exercises because the neutral does, and that
difference is a property of the two body positions, not an inconsistency
between the files.

### 6.4.4 Excluded Faults

**Table 6.7** Four faults considered and excluded, with the reason for each

| Fault | Reason |
|---|---|
| `SQ_KNEE_VALGUS` | Knee separation is a frontal-plane measurement and the squat declares a side view, where the two knees project onto nearly the same point |
| `PU_ELBOW_FLARE` | The angle between the upper arm and the torso is measured about the long axis of the body, which needs a frontal or overhead view |
| `SQ_HEEL_LIFT` | A spoken cue cannot correct it, because heels rising is in most cases an ankle mobility limit, not a choice |
| `PL_HEAD_DROP` | Observable, and no source consulted defines neck position as a fault at a stated magnitude |

The first two share a principle with each other and with the declared camera
view. A geometric constraint is evaluated on the projected image, and a
measurement taken along the axis the camera is looking down is not available
at any accuracy. The engine still returns a position for the occluded side,
but it is an inference, and a threshold applied to an inference is a detector
that fires at random. Both were removed, not approximated.

`PL_HEAD_DROP` is excluded for the opposite reason to the first three. It is
perfectly observable in the declared view. No expert-annotated taxonomy
located for this project defines it as a fault with a criterion, and inventing
a head angle and calling it a standard is the one thing the provenance rule
exists to prevent.

### 6.4.5 Replacement of a Rule by a Learned Evaluator

The registration anticipated a model trained to classify technique faults, and
4.5 records why this phase did not build one. What this phase does provide is
the seam that lets the next one, or the one after it, put a learned evaluator
behind a fault code without disturbing anything above it.

A fault is declared in the specification and decided by an evaluator. The
declaration is what the rest of the system sees: the code, the phase it is
scoped to, the confirmation window, the cue, and the provenance. The evaluator
is what turns a frame into a verdict. Nothing outside 6.2 and 6.4 reads how a
verdict was reached.

**A learned evaluator has to supply three things to sit in that seam.** A
verdict per frame or per repetition, in the same form the geometric evaluator
returns. A value, because the record in 7.5 stores the value measured against
each threshold and a record without one cannot be read back or explained. And
a bound to compare that value against, because FR-26 requires a set to carry
what judged it and 9.4.3 is computed from exactly those values.

**What it cannot supply is the provenance.** NFR-E4 makes the provenance block
part of the format: a fault without a published criterion and a stated
derivation of its threshold fails validation. A geometric rule satisfies that
by citing a criterion and the measurement the threshold came from. A learned
evaluator's equivalent is the dataset it was trained on and the labelling
protocol behind it, which is a different kind of entry and would need the
format to accept one. That is the real cost of the substitution, and it is
larger than the model.

The seam is therefore honest but narrow. The cue path, the trigger policy, the
record and the interface are all unaffected by how a verdict is reached. The
specification format is not, and a project that wants a learned evaluator
should expect to extend 6.4.2 before it extends the evaluator.

## 6.5 Cue Selection and Timing

A raised fault is not a cue. Between them sits a policy whose entire job is to
suppress, and which can never create a cue that the evaluator did not raise.

**Table 6.8** The trigger policy, per exercise

| Control | Squat | Push-up | Plank | What it does |
|---|---|---|---|---|
| Confidence floor | 0.45 | 0.45 | 0.45 | Suppresses a cue whose landmarks the engine is not confident about |
| Debounce | 0 ms | 0 ms | 0 ms | A second transient guard, in milliseconds |
| Minimum gap | 2500 ms | 2500 ms | 2000 ms | Floor on the interval between any two spoken cues |
| Cap per set | 6 | 6 | none | Ceiling on how often the system may speak |
| Same cue in a row | 2 | 2 | none | Stops one sentence repeating indefinitely |
| Cooldown before a repeat counts as new | 10 s | 8 s | not applicable | How long a fault must be gone to start the count again |

When two faults are live in the same repetition, the specification's priority
order decides which is spoken and the other is recorded and stays unspoken.
The order puts loading before range of motion: in the push-up and the plank,
sag is spoken before pike, because sag loads the lumbar spine while piking
only makes the hold easier.

**The plank is paced differently, and the reason is the exercise.** A counting
exercise supplies its own rhythm: the fault clears at the top of every
repetition, the trainee gets a natural moment to act, and the caps keep the
set from becoming a lecture. A plank supplies none of that, so it is told to
keep correcting: one second of confirmation, a cue, a two second cooldown, and
another cue while the fault is still there. Both ceilings are declared as none
instead of as a large number, because the intent is no ceiling at all, not a
generous one. 3.4.5 records what this costs and leaves the judgement open.

**The debounce is zero in the two counting exercises deliberately.** It
duplicated the confirmation window in the wrong unit and at the wrong scope:
the window is per fault and counted in frames, the debounce was per exercise
and counted in milliseconds. A fault scoped to one short phase gets one window
per repetition, and where that window was shorter than the debounce the fault
could not be spoken at any tempo. The minimum gap and the per-set cap remain,
and they are what actually stop the system talking too much.

**Silence is a valid output**, declared as such in all three files. A set in
which nothing is said is the expected result of a set performed correctly, and
nothing in the design treats it as a missing result.

### 6.5.1 The Confidence Floor

Of everything in the trigger policy, the confidence floor is the control that
can silence the system completely while leaving every other indicator healthy.
Faults are detected, the count advances, the interface looks correct, and
nothing is spoken.

It is also not comparable between engines, which is the part worth recording.
The floor compares against whatever per-landmark score the pose model reports,
and that number means different things in different models: one reports a
visibility and another a keypoint heatmap score. Measured on the same standing
pose, the same knee scored 0.986 under one and 0.761 under the other. A floor
carried unchanged across an engine change is therefore a different floor.

The present value is 0.45, derived by scaling the previous value by the ratio
between those two scores. It is provisional, like every other number in these
files that has no source, and it is recorded as such.

A second factor sets a lower bound on how strict it can be. A flexed position
self-occludes, so a landmark that scores well with the trainee standing scores
worse at the bottom of a squat, which is the one phase the depth fault is
evaluated in. A floor chosen from a standing measurement is therefore too
strict where it is actually applied.

## 6.6 Extension to a New Exercise

The procedure, end to end.

1. **Choose the camera view**, and establish which faults it can observe. This
is first because it bounds everything after it, and 4.5.3 explains why it is
one decision with the fault set, not two. 2. **Take the fault from practice,
then locate the taxonomy.** A fault enters the set because a practitioner
names it as one of the common ones for that exercise, and it stays because a
published source also names it and gives an observable condition. The
specification cannot express it otherwise. 3. **Author the file.** Landmarks,
framing, driver, phases, faults, cues, trigger. 4. **Record clips and set the
thresholds.** Correct execution and the fault performed deliberately, replayed
offline through the shipped model, which is the procedure 9.3 describes. 5.
**Write and render the cues**, one per fault, each a single imperative phrase
of five words or fewer. 6. **Validate**, which happens at load and in the test
suite the moment the file is added.

Steps 1, 2, 4 and 5 are the work. Step 3 is the one the extensibility claim is
about, and the claim is deliberately narrow: no application code changes, once
the measurement vocabulary the exercise needs and the movement category it
belongs to are already supported. 4.6.1 states it at that size and says what
the three exercises in this phase cost.

:::lead
This chapter has shown one evaluator driven by three specification files, with
the measurement vocabulary, the phase machine and the fault bands set out in
full. Where a threshold came from a recording, not from a published source,
the chapter says so.
:::
