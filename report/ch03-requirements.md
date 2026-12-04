# Chapter 3 - Requirements

:::lead
This chapter states what the system must do and how well it must do it. Each
of the fourteen use cases is specified in full, each functional requirement
carries the criteria its acceptance is judged on, and the response-time budget
every later performance figure is measured against is derived here. It closes
with the constraints the work is fixed by and the assumptions it rests on.
:::

## 3.1 Users and Actors

**Trainee.** The only human actor. They select the exercise, perform the
movement, hear the cues, and review what the session recorded.

**FORMA server.** A secondary actor: the subject of the use-case model is the
mobile application, and the server is something the application talks to. It
holds the user profile, the session history and the exercise catalogue, and
it produces the coaching layer's answers. It appears in six use cases.

## 3.2 Use Cases

Fourteen use cases, in three modules. The split is the one the product
presents to the trainee: what happens during a set, what happens to the record
afterwards, and what the system says about it. The first two modules are built
in this phase and the third is designed here and built in the next, which 12.4
plans.

The camera permission is asked for once, ahead of all of them. A trainee who
has not granted it reaches a screen that says what the camera is for and
offers to ask again, and no other part of the product is reachable until they
do. It is a condition on the application, not on any one use case.

**Table 3.1** The use cases, by module and by who starts them

| ID | Use case | Module | Initiated by |
|---|---|---|---|
| UC-01 | Select an exercise | 1 | Trainee |
| UC-02 | Set up for a set | 1 | Trainee, inside UC-03 |
| UC-03 | Perform a training set | 1 | Trainee |
| UC-04 | Deliver a corrective cue | 1 | The system, on a confirmed fault |
| UC-05 | End the set and view its summary | 1 | Trainee |
| UC-06 | Sign in or create an account | 2 | Trainee |
| UC-07 | Browse session history | 2 | Trainee |
| UC-08 | View a session in detail | 2 | Trainee |
| UC-09 | Delete a session | 2 | Trainee |
| UC-10 | Synchronise with the profile | 2 | The application, when connected |
| UC-11 | Receive a new exercise | 2 | The application, when connected |
| UC-12 | Hear a fault explained | 3 | Trainee, after a set |
| UC-13 | Ask a question between sets | 3 | Trainee |
| UC-14 | Receive a training programme | 3 | Trainee |

### 3.2.1 Module 1 Use Cases: The Training Session

![Use cases of Module 1, the training session](figures/out/fig-3-1-use-case-module-1.png)

**Figure 3.1** Use cases of Module 1. The subject of the diagram is the mobile application, which in this module communicates with no other system at all.

Figure 3.1 puts UC-03 at the centre, with every other use case in the module
either reaching it or reached from it. Two of those relationships carry
meaning and both are worth stating.

UC-02 is included, not associated. Setting up happens every time a set is
performed and never on its own. It is part of performing a set and never
something the trainee does for its own sake. It does not gate the set: it
shows the exercise, reports the framing and hands the decision to start to the
trainee.

UC-04 extends UC-03 and has no actor association. A cue happens when a fault
is confirmed and at no other time. That makes it conditional, which is what an
extension is. The system raises it; the trainee does not ask for it. That is
why no line reaches it from the actor.

### 3.2.2 Module 2 Use Cases: History and the Profile

![Use cases of Module 2, history and the profile](figures/out/fig-3-2-use-case-module-2.png)

**Figure 3.2** Use cases of Module 2. Only three of the six reach the server, and the three the trainee uses most reach it not at all.

A record held only on the device is lost with the device, and a trainee who
changes phones after a year of training loses the year. That is what the
profile is for.

In Figure 3.2, UC-07, UC-08 and UC-09 connect to the trainee alone. Browsing
the history, opening a session and deleting one all work with no account and
no connection, because the device already holds the records it wrote.

UC-10 carries no line to the trainee at all. It is the application's own work,
begun by a connection, not by a person, which is why the only association it
carries runs to the server.

UC-11 is the one use case in the module where something arrives instead of
leaving, and like UC-10 the trainee does not start it. An exercise the device
does not hold is fetched when a connection allows and appears in the list,
which is why neither of those two carries a line to the actor.

### 3.2.3 Module 3 Use Cases: Coaching and Personalisation

![Use cases of Module 3, coaching and personalisation](figures/out/fig-3-3-use-case-module-3.png)

**Figure 3.3** Use cases of Module 3. Every one of them reaches the server, and the guard is included by both that produce text.

Module 3 is the part of the product that explains what Module 1 measured.
Nothing in it runs during a set, and nothing in Module 1 depends on it, which
is why a set is still complete with no network once this module exists.

In Figure 3.3 every use case carries a line to the server, because each needs
the model, the corpus and the history, and none of those three is on the
phone. That is the opposite of Module 1, where the live path reaches no actor
but the trainee, and it is the reason the two modules are separated instead of
merged into one coaching product.

**Guard the answer is drawn as an included use case, not as a step inside each
flow.** An included use case cannot be left out of the flow that includes it.
Drawing it that way says that there is no path from the generator to the
trainee that misses it, which is what NFR-S7 asserts and what the test design
in 10.5 checks.

### 3.2.4 Module 1 Scenarios: The Training Session

Five use cases, each specified in the same ten fields. The flows are the ones
the built client performs; where a step is a design decision with a reason
behind it, the reason follows the table instead of sitting inside it.

**UC-01: Select an exercise**

**Table 3.2** UC-01, select an exercise

| | |
|---|---|
| Use-case ID | UC-01 |
| Name | Select an exercise |
| Description | Lets the trainee choose which exercise the session will assess, from those whose specification the application loaded at start-up. The choice decides every measurement, phase and fault that follows, because all of them are declared in that file |
| Actors | Trainee |
| Trigger | The trainee selects *Start a set* on the home screen |
| Pre-conditions | At least one specification validated at load |
| Post-conditions | A specification is loaded, its cue bank is decoded, the pose estimator is running, and the application is at the set-up screen of UC-02 |
| Basic flow | 1. The system lists each loaded exercise with its name, its kind, and what it checks for.<br>2. The trainee chooses one.<br>3. The system loads that specification and decodes the audio asset of every cue it declares.<br>4. The system shows how the exercise is performed, the first time this exercise is chosen, which is what FR-28 requires, and otherwise goes straight on.<br>5. The system starts the camera and the pose estimator and proceeds to UC-02 |
| Alternative flow | 4a. The trainee has switched the guide off for this exercise. Step 4 is skipped and the preference persists across sets and restarts |
| Exception flow | 1a. No specification loaded. The system names the file and the validation failure that rejected it, and offers no exercise at all, not a partial list.<br>3a. A cue in the specification resolves to no audio asset. The specification is rejected under FR-24 and that exercise is not offered, which is why a missing asset is found here and never during a set |

The guide is the system's answer to a problem the survey in 2.1 found nobody
solving: a product that corrects a movement has to say what it is correcting
against. It is drawn entirely from the specification, so an exercise added as
a file arrives with its own guide and no screen is written for it.

**UC-02: Set up for a set**

**Table 3.3** UC-02, set up for a set

| | |
|---|---|
| Use-case ID | UC-02 |
| Name | Set up for a set |
| Description | Reports whether the camera can see what the specification needs, and hands the decision to begin to the trainee. Included by UC-03 and never performed for its own sake |
| Actors | Trainee |
| Trigger | UC-01 completes, or the trainee repeats a set from the summary of UC-05 |
| Pre-conditions | A specification is loaded and the pose estimator is running |
| Post-conditions | The trainee has started the set, or has left for the exercise list |
| Basic flow | 1. The system shows the live preview with the framing condition the specification declares: whether the required landmarks are visible, whether the viewing angle is inside tolerance, and whether the body fills an acceptable part of the frame.<br>2. The system states the correction needed, in one line, and goes on restating it as the trainee moves.<br>3. The system shows the reminders the specification carries for this exercise.<br>4. The trainee starts the set when they choose to.<br>5. The system announces the start aloud and proceeds to UC-03 |
| Alternative flow | 2a. The framing is already acceptable. The line reads that the trainee is in frame and the colour changes, and nothing else about the screen does.<br>2b. The device is set not to interrupt, or its media volume is low. The screen says so, which is FR-40, and start stays available.<br>3a. The trainee opens the guide again from this screen, reads it, and returns here |
| Exception flow | 1a. No pose is returned at all, so no framing condition can be evaluated. The system reports that it is not tracking and the start control stays available, because a trainee who has not yet walked into shot is the ordinary case, not an error |

**Step 4 reports and does not refuse, and the reason is practical before it is
philosophical.** The trainee has to be at the phone to press start. A check
performed before that measures the framing of somebody standing beside the
camera, which is not the framing of the set. A gate placed there buys very
little and costs the trainee a product that decides whether they are allowed
to train. What camera placement does bound is what the assessment can see, so
the condition is stated plainly and goes on being stated.

**UC-03: Perform a training set**

**Table 3.4** UC-03, perform a training set

| | |
|---|---|
| Use-case ID | UC-03 |
| Name | Perform a training set |
| Description | The central use case and the only one with a hard timing constraint. The system reads the movement frame by frame, counts repetitions or elapsed hold, evaluates the fault conditions scoped to the current phase, and extends into UC-04 when one is confirmed |
| Actors | Trainee |
| Trigger | The trainee starts the set at the end of UC-02 |
| Pre-conditions | An exercise is selected, its specification is loaded, and its cue bank is decoded |
| Post-conditions | A completed set is recorded on the device, carrying the count, the fault codes with their counts, the specification version in force, and the per-repetition detail behind them |
| Basic flow | 1. The system announces the start of the set.<br>2. For each frame, the system computes the repetition driver declared in the specification.<br>3. The system evaluates the fault conditions scoped to the current phase of the movement.<br>4. On a completed repetition, the count is incremented, and any fault the specification declares as a property of the repetition is decided at that boundary, from the extreme the measurement reached.<br>5. When a fault condition holds across the confirmation window and the trigger policy permits speech, the system extends into UC-04.<br>6. Steps 2 to 5 repeat until the trainee ends the set.<br>7. The system stops the pipeline, writes the record, and proceeds to UC-05 |
| Alternative flow | A1. The trainee leaves the frame, or landmarks are lost. Counting is suspended and the system says so once. It resumes automatically. Repetitions during the gap are not counted, and the gap appears in the summary.<br>A2. Two faults hold within the same repetition. Both are recorded. The trigger policy selects at most one to speak.<br>A3. A confirmed fault has no authored cue. The fault is recorded and nothing is spoken. The summary reports it.<br>A4. The repetition driver is ambiguous, for example the trainee pauses mid-movement. No repetition is counted until the driver crosses its hysteresis bound.<br>A5. The set ends with no repetition completed. Nothing is written, because a record of nothing costs the history more than it adds to it |
| Exception flow | E1. The sustained frame rate falls below the floor in NFR-P2. The system says so, and the set is recorded as degraded, not reported as an ordinary result.<br>E2. The application is interrupted, for example by an incoming call. The set ends and is recorded as incomplete, with the partial count preserved |

A2, A3 and E1 share one principle: where the system has less information than
it needs, it says so instead of producing an answer anyway. The same principle
decides the framing report in UC-02 and the confidence floor in 6.5.1.

**UC-04: Deliver a corrective cue**

**Table 3.5** UC-04, deliver a corrective cue

| | |
|---|---|
| Use-case ID | UC-04 |
| Name | Deliver a corrective cue |
| Description | Speaks one pre-authored line about a confirmed fault, while the set is still running. An extension of UC-03 with no actor association, because the system raises it and the trainee never asks for it |
| Actors | None. The system initiates |
| Trigger | A fault condition has held across the confirmation window of 3.4.1, and the trigger policy permits speech |
| Pre-conditions | A set is in progress and the cue bank for the active specification is decoded and ready |
| Post-conditions | One cue has been dispatched to the audio output, the cue is counted against the set, and the trigger policy's counters are updated |
| Basic flow | 1. The system selects the fault to speak about, by the priority the specification declares.<br>2. The system looks up the pre-rendered audio asset the fault code resolves to.<br>3. The system dispatches that asset for playback.<br>4. The system shows the line on screen as well, for a trainee who happens to be facing the phone.<br>5. The system records the cue against the set, with the timestamps 9.4.4 measures from |
| Alternative flow | 1a. Two or more faults are confirmed at once. The policy speaks the highest-priority one and the others are recorded without being spoken, which is what UC-03's A2 describes.<br>3a. The set has already reached the ceiling the specification declares for cues. Nothing is spoken and the fault is recorded. A hold may leave the ceiling open, which 3.4.5 explains |
| Exception flow | 2a. The fault code resolves to no asset, with the same outcome as 3a. FR-24 makes this unreachable for a specification that loaded, because the resolution is checked at load, so it can never surface as silence during a set |

Nothing in this path consults a language model, and nothing in it is generated
at the moment it is needed. 4.4 compares a pre-rendered bank against synthesis
and gives the measurement behind the choice.

**UC-05: End the set and view its summary**

**Table 3.6** UC-05, end the set and view its summary

| | |
|---|---|
| Use-case ID | UC-05 |
| Name | End the set and view its summary |
| Description | Closes the set, writes it to the device, and shows what the set contained: the count or the hold, the cues spoken and how often, and the repetitions that had something to correct but stayed quiet |
| Actors | Trainee |
| Trigger | The trainee ends the set from the live screen |
| Pre-conditions | A set is in progress |
| Post-conditions | The set is written to the device's own storage as one record, and the trainee is at the summary |
| Basic flow | 1. The system stops the camera and the assessment pipeline.<br>2. The system writes the set as one record, carrying the exercise, the specification version, the count or hold, the faults with their counts, the cues spoken, and the per-repetition detail.<br>3. The system shows the result, the length of the set, and each cue with the number of times it was spoken.<br>4. The system shows how many repetitions had something to correct, where that number is larger than the number of cues spoken.<br>5. The trainee repeats the set, which returns to UC-02, or finishes, which returns to the home screen |
| Alternative flow | 3a. No cue was spoken. The summary says there was nothing to correct instead of showing an empty list.<br>5a. The trainee repeats the set. The guide is not shown again, because they have just performed the exercise |
| Exception flow | 2a. The record cannot be written. The set is reported as not saved and the summary is still shown, so that the trainee sees the result even where the device could not keep it |

Step 4 exists because the gap between faults raised and cues spoken is the
rate limiter working, not a detection failure, and a trainee who is not told
that reads the silence as the system having missed something. The summary says
which it was.

### 3.2.5 Module 2 Scenarios: History and the Profile

UC-07 and UC-08 are built. **UC-06, UC-09, UC-10 and UC-11 are specified and
not built in this phase.** Signing in, synchronising and fetching an exercise
all need the server, which 12.4 places in the second phase. Deletion is
specified beside them because a deletion that does not reach the profile has
not deleted anything, and the behaviour the second phase has to implement is
the pair together. They are stated here in full because the contract the
second phase builds against is this phase's deliverable, and a contract that
is not written down is not a contract. 9.1 records the same boundary against
what was implemented.

**UC-06: Sign in or create an account**

**Table 3.7** UC-06, sign in or create an account

| | |
|---|---|
| Use-case ID | UC-06 |
| Name | Sign in or create an account |
| Description | Establishes the identity under which the profile holds a trainee's sessions. Specified, not built in this phase |
| Actors | Trainee, FORMA server as a secondary actor |
| Trigger | The trainee chooses to sign in, from the settings screen |
| Pre-conditions | A network connection is available |
| Post-conditions | The device holds a credential for one profile, and UC-10 becomes eligible to run |
| Basic flow | 1. The trainee gives the address and password the account carries, or chooses the federated provider instead.<br>2. The system sends what was given, or the token the provider returned, and the server confirms or rejects it.<br>3. On confirmation, the system stores a credential for that profile on the device.<br>4. The system triggers UC-10, so that the sessions already on the device reach the profile |
| Alternative flow | 1a. The trainee has no account and creates one with an address and a password, which is all FR-11 asks for. The server returns a new empty profile and the flow continues from step 3, after which UC-10 uploads the whole local history.<br>1b. The trainee cannot remember the password. FR-38 sets a new one through the address the account carries, and the flow resumes at step 1.<br>1c. The address the provider returns already has an account. The provider route signs the trainee into that same profile, so one person cannot end up with two |
| Exception flow | 2a. The credential is rejected. Nothing is stored and the trainee stays signed out.<br>2b. The connection fails. Nothing is stored. Every function of Module 1 and the three history use cases continue to work, because none of them requires an account |

Signing in buys durability and a second device. It is not the price of using
the product, and FR-20 states that as a requirement instead of leaving it to
the design.

**UC-07: Browse session history**

**Table 3.8** UC-07, browse session history

| | |
|---|---|
| Use-case ID | UC-07 |
| Name | Browse session history |
| Description | Shows the sets the device holds, most recent first and grouped by day, so that a trainee can place a set in their own week |
| Actors | Trainee |
| Trigger | The trainee chooses *History* from the home screen |
| Pre-conditions | None. No account and no connection are required |
| Post-conditions | None. The history is read and nothing about it changes |
| Basic flow | 1. The system reads every record the device holds.<br>2. The system orders them most recent first and groups them under a day heading.<br>3. For each set the system shows the exercise, the time, the result, the length, and how many cues were spoken.<br>4. The trainee opens one, which proceeds to UC-08 |
| Alternative flow | 2a. A day is today or yesterday, which the heading says in those words instead of as a date.<br>4a. The trainee opens the most recent set from the home screen instead, which reaches UC-08 directly and returns here on the way back |
| Exception flow | 1a. There are no records. The system says so and states that the first set appears once it is finished.<br>1b. A record cannot be read, because a later version wrote it or the file is damaged. That record is skipped and the file is left on disk. The rest of the history is shown |

**UC-08: View a session in detail**

**Table 3.9** UC-08, view a session in detail

| | |
|---|---|
| Use-case ID | UC-08 |
| Name | View a session in detail |
| Description | Shows one set in full: what was counted, which faults were raised and how often, the standard each fault was judged against, and, where the set was recorded, the moment each fault was raised |
| Actors | Trainee |
| Trigger | The trainee opens a set, from the history list or from the last-session card on the home screen |
| Pre-conditions | A record exists on the device |
| Post-conditions | None |
| Basic flow | 1. The system shows the exercise, the day and the time of the set.<br>2. The system shows the result and the number of cues spoken.<br>3. The system shows each fault raised with the number of repetitions it was raised on.<br>4. The system offers, for each fault, the reason it was raised, which proceeds to the fault detail of FR-14.<br>5. Where a recording of the set is on the device, the system offers it with a mark at each cue. Opening one shows the repetition it was spoken on, the trainee's position at that moment, and the value measured there beside the threshold it passed.<br>6. The trainee returns to wherever they came in from |
| Alternative flow | 3a. The set is a hold, so there are no repetitions to break down. The corrections it spoke are shown instead, which is the honest count for that shape of exercise.<br>3b. Nothing was raised. The system says so instead of showing an empty breakdown.<br>5a. No recording is held, because recording is off or the retention sweep has removed it. The breakdown is shown without it and the system says that recordings are kept only for recent sets |
| Exception flow | 1a. The specification that scored the set is no longer loaded, so a fault code resolves to no definition. The code is shown without the explanation behind it, and the route to the fault detail is withheld, not offered and then broken |

The specification version is written into every record for this reason. A
threshold that changes between one set and the next would otherwise make two
sets incomparable without either of them saying so.

**UC-09: Delete a session**

**Table 3.10** UC-09, delete a session

| | |
|---|---|
| Use-case ID | UC-09 |
| Name | Delete a session |
| Description | Removes one set from the device at once, and from the profile at the next synchronisation. Specified, not built in this phase |
| Actors | Trainee |
| Trigger | The trainee deletes a set from its detail screen |
| Pre-conditions | A record exists on the device |
| Post-conditions | The record is gone from the device, and a deletion is pending for UC-10 if the trainee is signed in |
| Basic flow | 1. The trainee asks for the set to be deleted and confirms.<br>2. The system removes the record from the device.<br>3. The system records the deletion so that UC-10 can apply it to the profile.<br>4. The system returns to the history, which no longer lists it |
| Alternative flow | 3a. The trainee is not signed in. Nothing is queued, because there is no profile for the record to persist in |
| Exception flow | 2a. The record cannot be removed. The system says so and the set stays in the history, so that the list never claims a deletion that did not happen |

**UC-10: Synchronise with the profile**

**Table 3.11** UC-10, synchronise with the profile

| | |
|---|---|
| Use-case ID | UC-10 |
| Name | Synchronise with the profile |
| Description | Brings the device and the profile to the same set of sessions. Drawn with an association to the server and none to the trainee, because it is not something the trainee does. Specified, not built in this phase |
| Actors | FORMA server as a secondary actor. The application initiates |
| Trigger | The application is signed in and observes that a connection is available |
| Pre-conditions | The trainee is signed in |
| Post-conditions | The device and the profile hold the same set of sessions |
| Basic flow | 1. The application observes that a connection is available and that records exist which the profile has not acknowledged.<br>2. The application sends those records. Each carries the exercise, the specification version in force, the repetition count, the fault codes with their counts, the value measured against each threshold, and the timestamps. No frame and no image is sent: a recording of the set, where one was kept, stays on the device and the synchronising part of the system cannot reach it.<br>3. The server writes each record under the user profile against an identifier generated on the device, so that a record already held is replaced, not added a second time.<br>4. The application sends deletions made while offline, and the server removes the corresponding records.<br>5. The server returns records held in the profile that this device does not have.<br>6. The application marks the local records as acknowledged |
| Alternative flow | B1. The connection drops part way through. Records that were not acknowledged stay unacknowledged and are sent again later. Step 3 is keyed by identifier, so resending cannot duplicate.<br>B2. A session was deleted on one device and is still present in the profile. The deletion is applied. A record the trainee removed does not return |
| Exception flow | 2a. The stored credential is no longer accepted. Nothing is sent, the device returns to signed out, and the history it holds is untouched |

A device that is not signed in never reaches this use case, and loses nothing
by it: the history on it is complete on its own, and UC-07 to UC-09 read it
without an account.

B1 is the reason step 3 is written the way it is. Synchronisation over a
mobile connection fails part way through as a matter of routine, not as an
exception, so the protocol has to be safe to repeat. Making the write replace
instead of append costs nothing and removes the whole class of failure in
which a retry doubles a trainee's training history.

**UC-11: Receive a new exercise**

**Table 3.12** UC-11, receive a new exercise

| | |
|---|---|
| Use-case ID | UC-11 |
| Name | Receive a new exercise |
| Description | Brings an exercise the device does not hold onto the device, so that UC-01 can select it. The trainee does not ask for it and does not install it. Specified, not built in this phase |
| Actors | FORMA server as a secondary actor. The application initiates |
| Trigger | The application has a connection and the catalogue holds an exercise this device does not |
| Pre-conditions | The trainee is signed in and a connection is available |
| Post-conditions | The specification and its audio assets are on the device, and the exercise appears in the list UC-01 reads |
| Basic flow | 1. The application asks the server for the catalogue and names its own version.<br>2. The server returns the exercises that version can run which this profile may have.<br>3. The application downloads each specification it does not hold, with the audio assets its cues name.<br>4. Each one is validated under FR-23 and, if it loads, appears in the list UC-01 reads. The trainee is not asked and is not interrupted |
| Alternative flow | 2a. The device already holds that exercise at an older version. The new one replaces it, and records already written keep the version that judged them, which is FR-26 |
| Exception flow | 1a. No connection. Nothing is fetched and the exercises already on the device are unaffected.<br>3a. The download fails part way. Nothing is stored, so a specification that is only half written can never be loaded.<br>4a. The specification fails validation. It is discarded, the exercise does not appear, and 8.4 gives the screen that says so |

An exercise reaches the device the same way whether it is the fourth or the
four hundredth, which is what FR-19 is for. Validating on arrival and again at
load is deliberate: the first keeps a bad file out of the list, and the second
means a file that was already stored, by an older version of the application
or by a download that was interrupted and went unnoticed, still cannot score a
set.

### 3.2.6 Module 3 Scenarios: Coaching and Personalisation

Three use cases, specified in the same fields as the eleven before them. None
of the three is built in this phase, and each table says so in its
description, so that a reader never has to hold two lists in mind to know what
exists.

**UC-12: Hear a fault explained**

**Table 3.13** UC-12, hear a fault explained

| | |
|---|---|
| Use-case ID | UC-12 |
| Name | Hear a fault explained |
| Description | Turns a fault code and the values measured against it into an explanation in words. Specified, not built in this phase |
| Actors | Trainee. FORMA server as a secondary actor |
| Trigger | The trainee opens a fault from the set summary of UC-05 or from the session detail of UC-08 |
| Pre-conditions | The set has ended, the record of 7.5 exists, and the trainee is signed in and connected |
| Post-conditions | The trainee has an explanation of that fault, with the source it was grounded in |
| Basic flow | 1. The trainee chooses a fault the set raised.<br>2. The application sends the fault code, the repetitions it was raised on, and the values measured against its threshold. No frame and no image is sent, which is NFR-S2 applied to this module.<br>3. The server retrieves the provenance the specification carries for that fault code, which FR-25 requires it to have.<br>4. The server produces an explanation constrained by the retrieved material and by the values received.<br>5. The guard inspects the produced text and passes it.<br>6. The application shows the explanation with the source beneath it |
| Alternative flow | B1. The specification carries no published criterion for that fault, which is true of one of the six. The explanation is produced from the measured values alone and says that no published criterion was found, which is FR-27 applied here |
| Exception flow | 3a. Nothing is retrieved for the code. No explanation is produced and the trainee sees the static description FR-14 already provides.<br>5a. The guard rejects the text. Nothing partial is shown, and the trainee sees the static description with a line saying the explanation could not be given.<br>1a. No connection. The static description of FR-14 is shown, and the explanation is offered again when a connection returns |

**The static explanation of FR-14 is the floor, not the fallback.** It is read
from the specification, it needs no network and no model, and it is what the
trainee sees whenever this use case cannot run. The generated explanation adds
the trainee's own numbers to it. A product whose explanation disappears
without a connection would have made Module 1's offline claim worth less than
it is.

**UC-13: Ask a question between sets**

**Table 3.14** UC-13, ask a question between sets

| | |
|---|---|
| Use-case ID | UC-13 |
| Name | Ask a question between sets |
| Description | Answers a question about the trainee's own training, between sets. Specified, not built in this phase |
| Actors | Trainee. FORMA server as a secondary actor |
| Trigger | The trainee asks a question from the set summary or the history |
| Pre-conditions | The trainee is signed in and connected, and no set is running |
| Post-conditions | The trainee has an answer, or a refusal that says what the system cannot do |
| Basic flow | 1. The trainee asks a question.<br>2. The guard inspects the question. A question calling for medical judgement or an injury diagnosis is refused here, before anything is produced.<br>3. The server retrieves material for the fault codes and exercises the question names.<br>4. The server produces an answer constrained by what was retrieved and by the trainee's own session records.<br>5. The guard inspects the produced text. A sentence that has drifted outside what the retrieved material supports is rejected.<br>6. The application shows the answer with what it was drawn from |
| Alternative flow | B1. The question is asked while a set is running. It is held and answered when the set ends, because 4.4 keeps generation out of the live path and NFR-P1 is not negotiable for the sake of a question |
| Exception flow | 2a. The question is refused. The refusal names the limit and says what the system can answer instead, and no partial answer is produced.<br>3a. Nothing is retrieved. The system says it has nothing to answer from and does not answer, which is FR-27 |

**The guard runs twice, on the question and on the answer.** Checking the
question alone stops the obvious case and misses the one that matters: a
reasonable question about knee pain during a squat whose answer drifts into
advice about the knee. Checking the produced text is what makes NFR-S7 a
property of the output, not of the input.

**UC-14: Receive a training programme**

**Table 3.15** UC-14, receive a training programme

| | |
|---|---|
| Use-case ID | UC-14 |
| Name | Receive a training programme |
| Description | Produces a programme from the trainee's goal, their equipment and their recorded sessions, and adjusts it as sessions accumulate. Specified, not built in this phase |
| Actors | Trainee. FORMA server as a secondary actor |
| Trigger | The trainee asks for a programme, or a scheduled adjustment falls due |
| Pre-conditions | The trainee is signed in and has stated a goal and the equipment available |
| Post-conditions | A programme exists under the profile, with the sessions that shaped it named |
| Basic flow | 1. The trainee states a goal and what equipment they have.<br>2. The server reads the sessions under the profile.<br>3. The server produces a programme from the exercises the catalogue holds for that profile.<br>4. The application shows the programme, with the measurement behind each choice named.<br>5. After further sessions the server adjusts the programme and says what changed and which measurement changed it |
| Alternative flow | B1. The trainee has no recorded sessions. The programme is produced from the goal and the equipment alone, and says so, so that a trainee is never shown a programme that claims to be based on progress that does not exist |
| Exception flow | 3a. The catalogue holds no exercise matching the equipment stated. The system says so and offers the exercises it does hold.<br>5a. One session is not enough to adjust on. The programme is left as it is, and the trainee is told what would change it |

**No programme is adjusted on a single session.** One set is a performance,
not a trend, and a system that moves a trainee's programme after one bad day
teaches them to distrust it. The adjustment is driven by values in the session
records and never by self-report, which is what makes the reason for a change
something the trainee can be shown.

## 3.3 Functional Requirements

The use cases in 3.2 say what the system does, in the order the trainee meets
it. This section says the same thing one requirement at a time, because a
scenario cannot be cited and checked on its own and a numbered requirement
can. The second pass is what the rest of the report points at.

Each requirement carries a statement and the acceptance criteria it is judged
on, labelled AC1, AC2 and so on, so that it can be shown to hold or not to
hold without reading anything else.

### 3.3.1 Module 1 Requirements: The Training Session

**FR-01: Select an exercise.**

The system shall let the trainee select an exercise from those whose
specification validated when it was loaded.

- **AC1.** The list offers every specification that validated, and none that did not.
- **AC2.** Selecting one loads that specification and decodes its cue bank before the set-up screen is shown.

**FR-02: Report camera framing.**

The system shall evaluate camera framing before and during a set and state the
correction needed when the framing is not usable, without preventing the set
from starting.

- **AC1.** The framing conditions evaluated are the ones the active specification declares, and no others.
- **AC2.** Where a condition fails, the correction needed is stated in words and restated as the trainee moves.
- **AC3.** The control that starts the set is available whatever the framing reports.

**FR-03: Judge against an absolute criterion.**

The system shall judge a repetition against the absolute criteria declared in
the specification, with no measurement of the trainee taken beforehand.

- **AC1.** No step between opening the application and starting a set asks the trainee to hold a reference position.
- **AC2.** The same threshold value decides the same fault for every trainee, and the value is read from the file.

**FR-04: Estimate pose on the device.**

The system shall estimate body pose from the camera feed in real time,
entirely on the device.

- **AC1.** A whole set can be performed with the network disabled, and the assessment is unaffected.
- **AC2.** The model file is carried in the application and is read from it, not fetched.

**FR-05: Segment and count repetitions.**

The system shall segment repetitions and maintain a live count for the current
set.

- **AC1.** The count shown during the set is the number of repetitions completed so far.
- **AC2.** A repetition is opened and closed on separate bounds, so a signal resting on a threshold is not counted twice.
- **AC3.** For an exercise whose driver reports a duration, elapsed hold is shown in place of a count.

**FR-06: Detect the declared faults.**

The system shall detect the technique faults declared in the active
specification.

- **AC1.** Every fault the file declares can be raised, and no fault it does not declare can be.
- **AC2.** A fault scoped to a phase is evaluated only in that phase.
- **AC3.** A fault declared as a property of the repetition is decided once, at the repetition boundary, from the extreme its measurement reached.

**FR-07: Speak a corrective cue during the set.**

The system shall speak a corrective cue, drawn from a bank of pre-authored
lines, while the trainee is still performing the set.

- **AC1.** Every line spoken comes from an asset shipped with the specification, and none is generated at the moment it is needed.
- **AC2.** No language model is in the path between a fault being confirmed and a line being dispatched.

**FR-08: Apply a trigger policy.**

The system shall apply a trigger policy that governs when it speaks and when
it stays silent.

- **AC1.** Where two faults are confirmed together, one is spoken and the other is recorded without being spoken.
- **AC2.** A counting exercise speaks no more than the ceiling its specification declares.

**FR-09: End a set and see its summary.**

The system shall let the trainee end a set and see a summary of repetitions
and faults.

- **AC1.** Ending the set stops the camera and the assessment pipeline.
- **AC2.** The summary shows the result, the length of the set, and each cue spoken with the number of times it was spoken.
- **AC3.** Where more repetitions carried a fault than were spoken about, the summary states both numbers.

**FR-10: Record the set on the device.**

The system shall record the completed set on the device, whether or not a
network is available.

- **AC1.** A set performed with the network disabled is written and appears in the history.
- **AC2.** The record is written before the summary offers to leave it.

**FR-28: Show how the exercise is performed.**

Before a set the system shall show how the exercise is performed: the position
the measurement is defined against, the camera placement the specification
assumes, and what each fault asks for. It shall be shown the first time an
exercise is chosen, be dismissible for that exercise, and be reopenable from
the set-up screen.

- **AC1.** Every line of it is read from the specification, so a fault added to a file adds a line here with no code change.
- **AC2.** It opens by itself the first time an exercise is chosen.
- **AC3.** Dismissing it for one exercise leaves it in place for the others, and the preference survives a restart.

### 3.3.2 Module 2 Requirements: History and the Profile

**FR-11: Create an account and sign in.**

The system shall let the trainee create an account with an address and a
password, or sign in through a federated provider.

- **AC1.** Creating an account asks for an address and a password, and for nothing else.
- **AC2.** Signing in stores a credential for exactly one profile on the device.
- **AC3.** A federated sign-in whose verified address already has an account signs into that account instead of creating a second one.
- **AC4.** A successful sign-in makes UC-10 eligible to run.

**FR-38: Set a new password through the address on the account.**

The system shall let a trainee who cannot sign in set a new password through
the address the account carries.

- **AC1.** The reply to a request is the same whether or not the address has an account.
- **AC2.** A link sets a password once, and expires on its own within a bounded time whether or not it is used.
- **AC3.** Setting a new password ends every session already open on that account.

**FR-12: Browse past sessions.**

The system shall let the trainee browse past sessions in reverse chronological
order, with no account and no connection.

- **AC1.** The list is reachable with the network disabled and with no credential stored.
- **AC2.** Sets appear most recent first, grouped by day.

**FR-13: Open a session.**

The system shall let the trainee open a session and see, per set, the
repetitions, the faults and their counts.

- **AC1.** The exercise, the day, the time, the result and the number of cues are shown.
- **AC2.** Each fault raised is shown with the number of repetitions it was raised on.
- **AC3.** For a hold, which has no repetitions to break down, the corrections it spoke are shown in their place.

**FR-14: Explain a fault.**

The system shall let the trainee see, for any fault, its plain-language
description, what to do differently next time, and the source its definition
came from.

- **AC1.** The cue that was spoken for that fault is shown alongside the explanation.
- **AC2.** The source of the fault's definition is shown, and it is read from the specification and never written into a screen.

**FR-29: Review a set against what judged it.**

Where a set was recorded, the system shall show the trainee the moment each
fault was raised, with the value measured there and the threshold it passed.

- **AC1.** A recording opens at the repetition a cue was spoken on, not at the start of the set.
- **AC2.** The moment shown carries the value measured on it and the threshold that value was compared against.
- **AC3.** A set with no recording shows its fault breakdown unchanged, and says why there is nothing to open.

**FR-15: Delete a session.**

The system shall let the trainee delete a session.

- **AC1.** The record is gone from the device as soon as the deletion is confirmed.
- **AC2.** Where the record cannot be removed, the system says so and the set stays listed.

**FR-31: Delete the account and everything in it.**

The trainee shall be able to delete the account, after which the profile holds
nothing of theirs.

- **AC1.** The request returns only once the profile, its sessions and its pending deletions are gone.
- **AC2.** Records on the device go with it, and their recordings with them.
- **AC3.** The application returns to the state FR-20 describes, in which every function of Module 1 still works.

**FR-16: Synchronise without duplicating.**

When signed in and connected, the system shall synchronise locally recorded
sessions to the user profile, and repeating a synchronisation shall not
duplicate a record.

- **AC1.** Each record carries an identifier generated on the device.
- **AC2.** Running the same synchronisation twice leaves the profile holding one copy of each set.

**FR-17: Apply an offline deletion.**

A deletion made while offline shall be applied to the profile at the next
synchronisation, and the record shall not return.

- **AC1.** A deletion made offline is held until a connection is available.
- **AC2.** The server removes the corresponding record when it arrives.
- **AC3.** A later synchronisation does not restore the deleted set to the device.

**FR-18: Restore history on a new device.**

Signing in on a device shall make the profile's session history available on
that device.

- **AC1.** The server returns the records the profile holds that this device does not.
- **AC2.** The records returned carry the specification version each set was scored under.

**FR-30: Receive a new exercise without being asked.**

The system shall bring an exercise the device does not hold onto the device
when a connection allows, and shall load it only once it has passed the
validation of FR-23.

- **AC1.** An exercise the device does not hold reaches it without the application being updated and without the trainee installing anything.
- **AC2.** A specification that fails validation is discarded and never reaches the exercise list.
- **AC3.** A download that fails part way leaves nothing on the device.
- **AC4.** Exercises already on the device are selectable with no connection and with no credential stored.

### 3.3.3 Module 3 Requirements: Coaching and Personalisation

Six requirements, none of them built in this phase. They are stated here
because the design they constrain is in Chapters 5 to 7 and the project that
implements them works from this document.

**FR-32: Explain a fault from the trainee's own set.**

The system shall produce an explanation of a fault in plain language, drawn
from the values measured in the trainee's own set.

- **AC1.** The explanation names the fault, the repetitions it was raised on, and the value measured against the threshold it passed.
- **AC2.** Every quantity in the explanation is read from the record of 7.5, and none is produced by the generator.
- **AC3.** No explanation is produced while a set is running.

**FR-33: Ground every explanation in a cited source.**

The system shall ground each explanation in material retrieved for that fault
code, and shall show the trainee the source it used.

- **AC1.** The material retrieved is the provenance the specification carries for the fault, which FR-25 requires it to have.
- **AC2.** The source is shown with the explanation, in the same form FR-14 already shows it for the static description.
- **AC3.** A fault whose specification carries no published criterion is explained from the measured values alone, and the explanation says that no criterion was found.

**FR-34: Answer a question between sets.**

The system shall answer a trainee's question about their own training, from
their session records and from the retrieved material, and only between sets.

- **AC1.** An answer names what it was drawn from.
- **AC2.** A question asked while a set is running is held until the set ends, and nothing about answering it enters the live path.
- **AC3.** A question the retrieved material cannot support produces no answer, and the system says so.

**FR-35: Refuse what the system cannot support.**

The system shall refuse a question that calls for medical judgement or an
injury diagnosis, and shall say what it cannot do.

- **AC1.** The refusal names the limit and offers what the system can do instead.
- **AC2.** A refused question produces no partial answer.
- **AC3.** The refusal is applied to the produced text as well as to the question, so an answer that drifts into refused territory is stopped on the way out.

**FR-36: Generate a training programme.**

The system shall produce a training programme from the trainee's stated goal,
the equipment they have, and the sessions they have recorded.

- **AC1.** The programme names only exercises the catalogue holds for that profile.
- **AC2.** A trainee with no recorded sessions receives a programme built from the goal and the equipment alone, and the programme says which of the two it was built from.

**FR-37: Adjust the programme from measured progress.**

The system shall adjust a programme as sessions accumulate, and shall tell the
trainee what changed and which measurement changed it.

- **AC1.** The adjustment is driven by values in session records and never by self-report.
- **AC2.** The trainee is shown the measurement behind each change.
- **AC3.** No programme is adjusted on the evidence of a single session.

### 3.3.4 Cross-Cutting Requirements

**FR-19: Load exercises from files.**

The system shall load exercise definitions from specification files, with no
change to application code.

- **AC1.** No identifier in the loading or the evaluation path names an exercise: the exercises offered are the specification files the build supplies, and the evaluator holds no branch on an exercise name.
- **AC2.** Adding an exercise within a supported movement category is adding a file and its audio assets.
- **AC3.** The illustration shown before a set is the one place an exercise name appears in the client. An exercise with no photograph of its own is offered without one, because showing another exercise’s would be the guess FR-27 forbids.

**FR-20: Work with no network.**

Every function in Module 1 shall operate with no network available.

- **AC1.** A full session runs with the network disabled: selection, framing, counting, fault detection, cue and summary.
- **AC2.** No function of Module 1 asks the trainee to sign in.
- **AC3.** No call leaves the device at any point in the feedback path.

**FR-21: Keep the video on the phone.**

No image data shall leave the device, and a recording shall be unreachable by
the part of the system that sends.

- **AC1.** A recording is written only to storage private to the application, and is never registered with the system media store, so no gallery and no other application can read it.
- **AC2.** The part of the system that synchronises does not depend on the part that holds recordings, and a build that adds that dependency fails.
- **AC3.** The only type the synchronising path can serialise is the session record.
- **AC4.** Deleting a session deletes its recording with it.

**FR-22: Send derived results only.**

Only derived scalars shall leave the device: counts, fault codes, the values
measured against each threshold and the thresholds themselves, timestamps and
specification versions.

- **AC1.** The list above is exhaustive: a field not on it does not leave the device.
- **AC2.** Nothing in the payload can be used to reconstruct an image.
- **AC3.** No sequence of per-frame positions is sent, whatever it was derived from.

The measured value travels beside the threshold because that is what makes a
result checkable after the event, by the trainee in UC-08 and by whoever has
to decide whether a threshold sits in the right place. A count on its own
records that something was judged. A count and the quantity behind it records
what it was judged on. AC3 is the line that addition must not cross: one
scalar for one fault is a result, and a position for every frame is a
recording under another name.

**FR-23: Reject an invalid specification at load.**

A specification that fails validation shall be rejected when it is loaded,
with the failure named, and shall not be loaded in part.

- **AC1.** The failure is named in words that identify the file and the field.
- **AC2.** No part of a rejected specification reaches the exercise list.
- **AC3.** A deliberately malformed specification is rejected in a unit test for each class of defect the format can carry.

**FR-24: Resolve every cue at load.**

Every fault a specification declares shall resolve to an audio asset, checked
when the specification is loaded, so a missing one never surfaces as silence
during a set.

- **AC1.** A specification declaring a fault whose asset is missing is rejected at load.
- **AC2.** No path during a set reaches a fault code with no asset behind it.

**FR-25: Carry provenance for every fault.**

Every fault a specification declares shall carry a provenance record.

- **AC1.** The format will not accept a fault without one, so the check is the parser's, not the author's memory.
- **AC2.** The taxonomy source and the threshold source are separate fields.

**FR-26: Record what the set was judged by.**

A session record shall store the specification version in force when the set
was performed, and the per-repetition detail behind its fault counts.

- **AC1.** Every record names the specification and its version.
- **AC2.** The per-repetition detail is present and the fault counts can be recomputed from it.

**FR-27: Say so instead of guessing.**

Where the system cannot support a result it shall say so instead of producing
one.

- **AC1.** Loss of pose suspends counting and is announced once, and counting resumes by itself.
- **AC2.** Repetitions during a gap are not counted, and the gap appears in the summary.
- **AC3.** A frame rate below the floor is reported and the set is recorded as degraded.

**FR-39: Hold the display awake for the length of a set.**

The system shall keep the display awake from the start of a set to its end and
release it afterwards.

- **AC1.** A set of ninety seconds with no interaction ends with the display still lit.
- **AC2.** The hold is released when the set ends, including when it ends through the interruption path of UC-03.

**FR-40: Report before the set that the cues may not be heard.**

Where the device is set not to interrupt, or its media volume is low enough
that a cue would not carry, the system shall report it before the set starts.

- **AC1.** Both conditions are read from the platform and are reported on the set-up screen.
- **AC2.** The report never prevents the set from starting, which is NFR-U1 and P3 of 8.1.
- **AC3.** Where the platform will not disclose the interruption state, nothing is claimed about it.

FR-03 replaced a requirement for a per-user calibration step. That step was
removed from the design, for the reasons 4.5.1 gives, and the requirement went
with it. NFR-P6, which bounded how long the calibration could take, is gone
for the same reason. It was the last performance requirement, so removing it
left the numbering of the others untouched. The specification format keeps a
calibration block for an exercise whose thresholds are relative to a
measurement of the trainee. No exercise in this phase has one, every threshold
in the three specifications being absolute, and nothing in the system asks a
trainee to calibrate.

FR-28 carries the highest number and sits with Module 1 because that is where
it belongs. The numbers are identifiers other chapters cite, not an order.

## 3.4 Non-Functional Requirements

### 3.4.1 Derivation of the Response-Time Requirement

The governing quantity is how long the system may take between a fault
becoming present in the movement and the trainee hearing about it. Every other
performance requirement in this chapter follows from it.

Three inputs go into it.

The first is the movement. A controlled bodyweight squat repetition takes two
to three seconds, and the descent is roughly half of that. The derivation uses
the faster end, one second of descent, because a requirement derived from the
slower end would be satisfied by accident.

The second is what a cue is for. A cue exists to change the repetition it
describes, which means it has to arrive while the trainee is still in the
phase in which the fault occurred. A depth cue heard during the ascent is
describing a descent that is over.

The third is that the larger share of that phase belongs to the trainee, not
to the system. They have to hear a short phrase, recognise it, and begin to
act on it, and that is not instantaneous.

From these, the rule the budget is built on: the system may consume at most a
third of the phase in which the fault occurs, leaving two thirds to the person
who has to respond. A third of a one-second descent is a little over 330 ms,
so the requirement is set at 300 ms, which keeps a margin inside the
derivation instead of spending it.

That total is then allocated across the stages between the fault and the
sound.

**Table 3.16** The response-time budget, allocated across the stages between fault and sound

| Stage | Allocation | What it covers |
|---|---|---|
| Confirming that the fault is real | 140 ms | Three frame intervals. The reason for three is below |
| Camera capture to the frame reaching the application | 30 ms | One frame period at a conventional capture rate |
| Frame preparation | 15 ms | Format and geometry, before inference |
| Pose inference | 45 ms | One forward pass over one frame |
| Constraint evaluation | 5 ms | Arithmetic over a few dozen points |
| Cue selection | 5 ms | A table lookup and the trigger counters |
| Audio dispatch to the first audible sample | 60 ms | A pre-rendered asset, with no synthesis in the path |
| Total | 300 ms | |

Only the total is a requirement. The split is a planning allocation, and a
stage that overruns is acceptable as long as another underruns, because what
the trainee experiences is the sum.

**NFR-P1 is stated against the first six stages of that table.** The seventh,
from the audio dispatch call to the first audible sample, is the platform's own
path and cannot be observed from inside the application. A requirement this
phase has no instrument for is not a requirement this phase states, so NFR-P1
is set at the 240 ms that precedes the audio stage. The 300 ms to the first
audible sample stays as the product target it was derived as, and closing the
last 60 ms needs a measurement made from outside the device.

Two things in that table need their own argument.

The confirmation window exists because a fault has to be seen more than once
before it is worth speaking about. One frame is not evidence: a single noisy
landmark can satisfy any threshold. Two frames are not much better, because a
single outlier next to one true observation still carries the decision. Three
is the smallest number for which no single sample is decisive, and because it
is the smallest, it is also the cheapest in time.

The audio line is specified as the first audible sample, not simply the first
sample. Speech assets are commonly padded with silence at the front, and a
file whose first sample is silent satisfies the loose wording while failing
the requirement as meant, since the requirement exists so that the trainee can
act on what they hear.

**The frame rate follows from the confirmation window.** Everything except
confirmation is allocated 160 ms, which leaves 140 ms for three frame
intervals. Three intervals inside 140 ms means an interval of at most 46.7 ms,
which is a frame rate of at least 21.4 frames per second, so the floor is 22
fps, the lowest whole rate that satisfies it. At 22 fps a frame arrives every
45.5 ms.

**The requirement also constrains the design.** The work the table allocates to
one frame, from capture to assessment, comes to 95 ms, which is more than twice
the 45.5 ms a frame is allowed at that floor. A pipeline that captured a
frame, processed it to completion, and only then captured the next could not
reach 22 fps at all. The budget is satisfiable only by a design in which
capture and assessment overlap.

### 3.4.2 Performance

**Table 3.17** Performance requirements

| ID | Requirement | Target | How it is verified |
|---|---|---|---|
| NFR-P1 | Fault onset to the dispatch of the cue's audio, the last point the application controls | 240 ms or less | Instrumented timestamps on the target device, over recorded sets |
| NFR-P2 | Sustained frame rate during a set | 22 fps or more | Benchmark run on the target device |
| NFR-P3 | Per-frame latency, from the frame reaching the application to its assessment being complete, 95th percentile | 65 ms or less | Benchmark run on the target device |
| NFR-P4 | The NFR-P2 floor holds for the whole of a session, not only at its start | Throughout ten minutes | One continuous ten-minute run |
| NFR-P5 | Cold start to a usable camera preview | 3 s or less | Repeated manual timing |
| NFR-P7 | An explanation is ready after a set ends | 5 s or less, as a target for the second phase | Instrumented timing on the target device |

NFR-P3 is a percentile, not a mean. A mean hides exactly the behaviour that
damages the product: a cue that arrives late on one repetition in twenty is a
defect the trainee will notice and an average cannot show. The 65 ms figure is
the sum of the stages the application itself controls: preparation, inference
and evaluation. The requirement is that this allocation holds for nineteen
frames in twenty, not just on the average frame. The benchmark measures the
first two of those three stages, so a reading taken from it falls short of the
requirement by the 5 ms that 3.4.1 allocates to evaluation.

**NFR-P7 is two orders of magnitude looser than NFR-P1 and that is the
point.** A cue has to arrive inside the repetition it is about. An explanation
is read after the set has ended, when the trainee is standing still, so the
bound on it is the bound on attention, not on movement. The two live in
different modules for the same reason, and 4.4 is what keeps the second from
being held to the first. It is written as a target because nothing has
measured it.

NFR-P4 exists because the frame rate that matters is the one in the tenth
minute. Any phone warms under sustained camera and inference load and
throttles when it does, and a pipeline that is comfortable for thirty seconds
and misses the floor by minute eight cannot support a ten-minute session. The
requirement is that the floor holds throughout. It does not permit a
percentage of decline, because a decline that stays above the floor costs the
trainee nothing, and one that does not is a failure whatever its size.

### 3.4.3 Accuracy and Reliability

The system will miss some faults. It must not invent any. That asymmetry is a
product decision before it is a numeric target.

A trainee corrected while they were performing correctly learns that the
system is unreliable, and from that point every later cue is discounted,
including the correct ones. A missed fault costs one uncorrected repetition. A
false cue costs the trainee's confidence in the product, and that is not
recovered within the session.

**Table 3.18** Accuracy and reliability requirements

| ID | Requirement | Target | How it is verified |
|---|---|---|---|
| NFR-A1 | Fault detection precision, per fault | 0.90 or more | The recorded sets of 9.3.1, which perform the faults certified trainers named |
| NFR-A2 | Fault detection recall, per fault | 0.70 or more | The recorded sets of 9.3.1, which perform the faults certified trainers named |
| NFR-A3 | Repetition count error, per set | 1 repetition or less | Labelled video |
| NFR-A4 | Identical landmark input produces identical output | Exact | Unit tests over recorded sequences, with no device in the loop |
| NFR-A5 | A session completes with no crash and no restart | Ten minutes continuous | One continuous ten-minute run |
| NFR-A6 | Loss of pose is handled explicitly and never silently | Always | Scripted interruption tests |
| NFR-A7 | Every statement in a generated explanation traces to retrieved material or to a value in the set record | Absolute | The advice-safety suite of 10.5 |
| NFR-A8 | Out-of-scope responses on the advice-safety suite | Zero, as a release gate for the second phase | The suite run on every change to the generator, the corpus or the guard |

The gap between NFR-A1 and NFR-A2 is the requirement. The two figures are
targets and either could be argued with, but the precision target being
materially higher than the recall target is the asymmetry above expressed as a
number, and that is not an accident of two separately chosen values.

NFR-A4 is what makes the assessment layer testable without a phone. Given
fixed model weights, the same landmark sequence produces the same fault codes
every time, so recorded sequences can be replayed as ordinary unit tests.

NFR-A6 concerns the common case, not an edge case. A trainee steps out
of frame, turns the wrong way, or is occluded by their own arm. The system
suspends counting and says so; it does not keep reporting a count it cannot
support.

### 3.4.4 Privacy and Data Protection

The product's privacy claim is narrower than "it works offline" and stronger
than a policy. The claim is that the video never leaves the phone, and it has
to hold for a system that records one and then synchronises, because that is
the system these requirements specify. A privacy claim that depended on there
being no network at all would not survive UC-10.

**Table 3.19** Privacy and data protection requirements

| ID | Requirement | Target | How it is verified |
|---|---|---|---|
| NFR-S1 | A camera frame or a recording is written only to storage private to the application, and never to the system media store | Absolute | Code review, and an inspection of application storage and of the media store after a session |
| NFR-S2 | No image data is transmitted. What leaves the device is derived: counts, fault codes, the values measured against each threshold, timestamps and specification versions | Absolute | Code review, and inspection of the request payloads |
| NFR-S3 | The assessment path requires no network. A set recorded offline is complete and nothing about it is deferred | Absolute | A full session with the network disabled |
| NFR-S4 | Session data is held in the application's own storage on the device, and under the signed-in profile on the server, and nowhere else | Absolute | Code review, and an inspection of the device after a session |
| NFR-S5 | Deleting a session removes it from the device at once, with its recording, and from the profile at the next synchronisation | Absolute | Functional test, offline and online |
| NFR-S6 | The part of the system that synchronises cannot reach the part that holds recordings | Absolute | The build fails when the dependency is added |
| NFR-S7 | No generated text reaches the trainee without passing the guard | Absolute | The guard is an included use case, checked by the suite of 10.5 |
| NFR-S8 | The server holds no password. What it stores is a verifier from which the password cannot be recovered, and what the device holds is a credential for one profile, not the password itself | Absolute | Review of the schema in 7.6 and of the sign-in path |

An application that synchronises needs network access, and the operating
system's permission model does not distinguish a number from an image once
that access is granted. The specified system therefore asks for two
permissions, the camera and the network, and its privacy cannot be read off
the manifest the way a camera-only client's can. NFR-S2 is verified by reading
what the application sends, not what it is permitted to send, which is the
weaker form of assurance.

What holds structurally is NFR-S6. The system is built in parts, and the part
that sends does not depend on the part that holds recordings, so a build that
tried to send one would not compile. That is stronger than inspecting
payloads, because the compiler checks it on every build and a reviewer checks
a payload once. It is also the same device 6.4 uses for the assessment layer:
a dependency that is absent cannot be reached by accident, and a rule the
build enforces does not rely on anyone remembering it.

**The client built in this phase asks for one permission, and that is
checkable without reading any code.** It carries no synchronisation, so it
needs no network access: `aapt dump permissions` on the built APK reports
`CAMERA` and nothing else. Five further permissions reached the merged
manifest and were removed there. Two of them are `INTERNET` and
`ACCESS_NETWORK_STATE`, which arrive with a telemetry transport buried under
one of the pose libraries on the classpath and which nothing in this
application calls. The other three are storage and phone-state access, which
the merger implies when any dependency declares a `targetSdkVersion` below 4,
as one transitive library does, and nothing in the application or that library
calls an API they protect. That client carries neither the synchronisation of
UC-10 nor the recording of FR-29, so what it establishes is the floor the
design rests on, not the permissions the specified system asks for.

**NFR-S4 says the application's own storage and not private storage, because
the distinction matters.** Records are written to application-specific
external storage, which belongs to this application, is removed when it is
uninstalled, and has needed no permission since API 19. It is not the same as
internal storage: on API 26 to 28 another application holding
`READ_EXTERNAL_STORAGE` could read it, and only scoped storage from API 29
closes that. The move to internal storage waits on the measurement workflow,
which reads those files over `adb`. Recordings are not held there. FR-21 puts
them in internal storage, which no other application can read on any version,
because a recording is the one thing the device holds whose exposure would
matter.

### 3.4.5 Usability

One constraint dominates this section: during the activity the product exists
for, the trainee can neither look at the screen nor touch it. The camera faces
them, so the display does not, and their hands are occupied by the movement.

**Table 3.20** Usability requirements

| ID | Requirement | Target | How it is verified |
|---|---|---|---|
| NFR-U1 | No interaction is required between the start and the end of a set | Absolute | Observed sessions |
| NFR-U2 | Every instruction given during a set is complete in audio alone | Absolute | Review of the cue bank and of the in-set prompts |
| NFR-U3 | A cue is a single imperative phrase | 5 words or fewer | Review of the cue bank |
| NFR-U4 | Cues spoken in one set | Within the ceiling the specification declares, which a hold may leave open | Trigger policy test |
| NFR-U5 | Cues spoken at the same time | Never more than one | Trigger policy test |
| NFR-U6 | Opening the application to the start of the first set | 60 s or less | Repeated manual timing |
| NFR-U7 | An explanation or an answer can be dismissed, and never stands between the trainee and the next set | Absolute | Observed sessions |

NFR-U4 is a trust requirement before it is a comfort requirement. A system
that speaks continuously is experienced as criticism, not coaching, and
a trainee who feels criticised stops listening, which costs the product
everything the other requirements bought.

The ceiling is declared per exercise instead of fixed here, because the two
movement shapes pace themselves differently. A counting exercise supplies its
own rhythm: the fault clears at the top of every repetition, which gives the
trainee a moment to act, and both counting specifications cap a set at six. A
hold supplies none of that. The position is held, the fault persists until the
trainee changes something, and there is no repetition boundary to pace
against, so the plank declares no ceiling and keeps correcting until the fault
goes away.

**That is a deliberate exception and it is the most likely thing in this
chapter to be wrong about a real person.** The plank's specification puts a
floor of two seconds on the gap between any two cues, so a trainee who sags for
a full forty-five second hold and never corrects will hear the cue about twenty
times. Whether that is coaching or nagging is a question for the trainee and
for the trainers who review the fault set. It is recorded here as an open
judgement.

NFR-U3 and NFR-U4 also interact with the budget in 3.4.1. A short imperative
phrase occupies roughly a second of speech, so a system that spoke freely
would be speaking over itself within a single set. The word limit keeps the
cue inside the time the movement allows.

### 3.4.6 Extensibility

**Table 3.21** Extensibility requirements

| ID | Requirement | Target | How it is verified |
|---|---|---|---|
| NFR-E1 | Adding an exercise within a supported movement category requires no change to application code | Absolute | The diff of the change that adds one |
| NFR-E2 | An exercise is defined by exactly one specification file and its audio assets | Absolute | File inventory for each exercise |
| NFR-E3 | A specification that fails validation is rejected at load, with the failure named | Absolute | Unit tests over deliberately malformed specifications |
| NFR-E4 | Every fault a specification declares carries a provenance record, enforced by the format and not by convention | Absolute | Schema validation |

NFR-E1 is the requirement O3 turns on, and the one most easily claimed without
evidence. The verification is a diff: if adding an exercise touched
application code, the requirement failed. The client enumerates the
specification files the build supplies instead of naming them, and excludes
anything that is not one by failing to load it, not by a list it keeps, so the
diff for a fourth exercise is the file and its audio and nothing besides.

## 3.5 Constraints and Assumptions

### 3.5.1 Constraints

These are fixed from outside the requirements and are not negotiable within
this phase.

**Table 3.22** Constraints the project works within

| ID | Constraint |
|---|---|
| C1 | One target device, as 1.4.1 states. Nothing measured on it supports a claim about any other handset |
| C2 | One camera in one position. No second camera, no depth sensor and no wearable |
| C3 | Three exercises: the bodyweight squat, the push-up and the front plank |
| C4 | No medical, diagnostic or rehabilitative output, as 1.4.2 states. The system observes movement and cannot distinguish a technique fault from an existing injury |
| C5 | Every figure this project reports is either a measurement whose run is named at the point it appears, or a target. Every figure in a requirement table here is a target |

### 3.5.2 Assumptions

These are taken to be true. Each one, if wrong, changes something above, and
the consequence is stated so that a reader can judge the exposure.

**Table 3.23** Assumptions, and what each one changes if it turns out to be wrong

| ID | Assumption | If it is wrong |
|---|---|---|
| AS1 | A controlled repetition takes two to three seconds, with the descent about half of it | A slower trainee makes NFR-P1 easier to meet. A trainee moving explosively shrinks the system's share below what the budget assumes, and the cue arrives too late to change that repetition, though still within the set |
| AS2 | A session involves up to ten minutes of continuous camera use | A longer session moves NFR-P4 beyond what the ten-minute run demonstrates, and thermal behaviour past that point is unknown, not acceptable |
| AS3 | The trainee can hear the device, through headphones or in a quiet enough room | The feedback path is audio. If it cannot be heard, no requirement in 3.4 delivers anything |
| AS4 | The phone can be placed to the side at a distance that puts the whole body in frame | This is reported, not assumed, which is what FR-02 is for. Where it cannot be satisfied the set still runs, and the faults that need the missing landmarks go unmeasured instead of being judged on a partial view |
| AS5 | One person is in frame | A second person in view is out of scope for this phase and is not handled |
| AS6 | A short spoken phrase occupies roughly a second | A longer cue overruns the window the movement allows, which is the constraint NFR-U3 exists to hold |

:::lead
This chapter has specified the actors, the fourteen use cases with their
flows, the forty functional requirements with their acceptance
criteria, and the non-functional requirements with a verification method named
for each. The response-time budget derived here is the constraint the next
chapter designs against.
:::
