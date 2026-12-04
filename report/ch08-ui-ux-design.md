# Chapter 8 - UI/UX Design

:::lead
This chapter designs the interface for a product used while the screen can be
neither looked at nor touched. It sets out the principles, the logo, the
screens and the states they reach, the flow between them, the visual language,
and the prototype.
:::

## 8.1 Design Principles

The interaction model here is unusual, and the unusual part drives every
decision in this chapter: **during the activity the product is designed for,
the trainee can neither look at the screen nor touch it.** They are mid-squat,
two to four metres away, facing a direction the designer does not control.

Five principles follow.

**P1. Audio is the primary output during a set; the screen is secondary.**
Anything that must reach the trainee mid-repetition is spoken. The display
carries only what survives a one-second glance from three metres: the
repetition count, and whether the system is tracking.

**P2. All configuration happens before the set and none during it.** Exercise
selection, setting up and settings are pre-set activities. Once a set starts
the only interaction available is ending it, which is NFR-U1.

**P3. Everything the trainee has to get right is said before the set, and
nothing is withheld until they get it right.** Before the first set of an
exercise the product shows the position it measures against, where to put the
phone, and what each cue will ask for. During set-up it reports the framing
and keeps reporting it. It does not refuse to start: 7.2 gives the reason,
which is that the trainee presses start at the phone and then walks into
position, so a gate there grades the wrong moment.

**P4. The posture is the device standing unaided, folded to ninety degrees.**
The target handset does this without a tripod, which is why none is required.
The camera and the main display face the trainee together, and **only the
upper half of the display is visible in that posture**, so every screen places
what the trainee must see in the upper half. The constraint is held in the
layouts, not drawn on them.

**P5. Nothing is shown that was not measured.** Where the interface shows a
number, it shows what that number is. A repetition count is a count and a
fault count is a count. No accuracy percentage, confidence score or overall
form score appears anywhere, because no such figure could be defended.

**Physical constraints are design inputs, not afterthoughts.** The viewing
distance is two to four metres, so type must be large. Hands may be sweaty and
the trainee out of breath, so pre-set targets must be large and few. Ambient
lighting is uncontrolled, so contrast must be high. The room may be noisy,
which is why headphones are assumed.

## 8.2 The Logo

**The logo draws what the system measures.** Three dots are landmarks the pose
engine returns, two strokes are the body segments between them, and the arc is
the angle the assessment layer evaluates, which for the squat is the knee
angle that drives repetition counting in 6.3. It is a drawing of the one
measurement the product is built on, not a metaphor for it.

![The logo on the two surfaces the product uses](../assets/ui/forma-logo.png)

**Figure 8.1** The product uses two surfaces and the logo is drawn for both. The dark one is the training surface, which is the only surface the trainee reads from three metres.

**The logo is never recoloured and never redrawn.** Its teal is the same token
every working state uses, so it reads as part of the system rather than a
label stuck on it. Nothing in the product is tinted to match it.

## 8.3 Screen Inventory

Seventeen screens. Eleven are this phase and six belong with the server the
second phase builds.

**Table 8.1** The screens of this phase

| # | Screen | Purpose |
|---|---|---|
| S1 | Home | Start a set, or open history |
| S2 | Exercise selection | Choose from the exercises whose specifications are loaded |
| S3 | Set-up | Live preview with the specific correction needed, and the guide to the exercise |
| S4 | Live session | Repetition count, tracking state, end control |
| S5 | Set summary | Repetitions, faults and counts, immediately after the set |
| S6 | Session history | Reverse chronological list |
| S7 | Session detail | Per-set breakdown |
| S8 | Fault detail | Plain-language description, the cue spoken, what to do differently next time, and the source of the definition |
| S9 | Settings | The sound check, and the language the cues are spoken in |
| S10 | Camera permission | What the camera is for, what leaves the device, and the way back if the permission was refused |
| S11 | Specification error | The file that would not load and the check it failed, instead of a half-built screen |

**Table 8.2** The screens the second phase adds

| # | Screen | Purpose |
|---|---|---|
| S12 | Welcome | The three ways in, and the way past all of them |
| S13 | Sign in | Email, password, and the way back in when the password has gone |
| S14 | Create account | Two fields, and nothing else |
| S15 | Forgot password | The address a reset link is sent to |
| S16 | Set a new password | Opened from that link |
| S17 | Account | The address, the name, the password, the way out, and the way to delete everything |

Four use cases of the second phase add no screen at all. Three attach to
screens that already exist, and UC-11 needs none: an exercise the device does
not hold arrives when a connection allows and appears in the list, the way a
session already goes the other way. A product with three exercises does not
need a shop.

**Table 8.3** Where the coaching layer attaches, and to what

| Use case | Where it appears | What it adds to the screen |
|---|---|---|
| UC-12, hear a fault explained | S8, fault detail | A panel below the static description, with the explanation and the source it was grounded in |
| UC-13, ask a question between sets | S5 and S7 | A question field, with the answer and what it was drawn from beneath it |
| UC-14, receive a training programme | S1, home | The next session the programme calls for, with the measurement that chose it |

**S8 already shows the source of a fault's definition**, because FR-14
required it in this phase. The second phase adds the trainee's own numbers to
the same screen instead of opening another one, which is why NFR-U7 can
require an explanation to be dismissable without anything being lost behind
it.

Six of the seventeen exist because of commitments made elsewhere in the
report.

**S3 exists because of FR-02 and FR-28.** What it shows is the specific
correction, not a generic failure: move further back, turn side on. A screen
that said only "framing not usable" would leave the trainee to guess. It also
carries the guide, which opens over it on the first set of an exercise and is
reachable from it afterwards. The guide is the one place the product explains
the movement instead of judging it. The diagram on it draws the line the
faults are measured against, so the standard is visible before it is applied.

![Choosing an exercise, setting up, and the guide](../assets/ui/forma-screens-2-setup.png)

**Figure 8.2** Set-up reports the specific correction, not a generic failure, and carries the guide. Neither is a condition of starting: the start control stays live.

**S8 exists because of O6.** Every fault the system can raise traces to a
published criterion, and S8 is where that reaches the trainee. It shows the
plain-language description, the cue that was spoken, what to do differently
next time, and where the definition came from. A system that asserts a fault
without being able to say why it is a fault has not earned the correction,
and one that says what is wrong without saying what to do about it has
stopped half way.

**The source is shown in a sentence, not as a citation.** The specification
carries both: the reference, with authors, journal and the quoted criterion,
and the same claim written for somebody holding a phone. The screen shows the
second. The first belongs in this report. An earlier build printed the
opening of it on screen and the line ended mid-clause, which is what a
citation looks like in a place it does not fit.

![History, a session, and a fault](../assets/ui/forma-screens-4-history.png)

**Figure 8.3** The history path. S8 carries the plain-language description, the cue that was spoken, what to do differently, and where the definition came from.

**S9 exists for one reason the trainee can act on.** The product corrects out
loud, and their headphones, their volume and their silent switch are three
things it depends on entirely and cannot see. Finding out mid-set that the
phone was muted costs them the set, so the screen is a sound check first. It
also carries the language the cues are spoken in, because the specification
format keys every cue by language in 6.1 and nothing else in the product
exposes that choice.

Everything else that screen used to carry, including the loaded specification
versions, was written for a reviewer, not for a trainee and has been removed.
The provenance of a fault reaches the user through S8, where it is attached to
a correction they actually heard, which is the only place it means anything to
them.

![Settings, the refusal, and the account](../assets/ui/forma-screens-5-settings.png)

**Figure 8.4** The sound check is the first thing in Settings, because the product corrects out loud and cannot see the volume. S11 names the file and the check it failed.

**S10 is where the product makes its promise, at the moment it costs
something.** 3.2 puts the camera permission ahead of every use case, so this
is the first screen a new trainee meets. It says what the camera is for, and
it says that no frame leaves the device and none is written to storage, which
is FR-21 stated where the trainee is deciding rather than in a policy nobody
opens. Android lets a permission be refused permanently, after which asking
again does nothing, so the screen also carries the route into system settings.
A screen that offered only to ask again would be a dead end for exactly the
trainee who needs it.

**S11 is the only screen that exists to refuse.** FR-23 requires a specification that fails validation to be rejected whole rather than loaded in part, and a refusal the trainee cannot see is indistinguishable from an exercise that was never written. The screen names the file and the check it failed. It is reached from S2 and returns there, so a catalogue of three exercises with one bad file still offers the other two.

**S12 is a door, not a wall.** The account exists for history that survives a
lost phone, and every function of Module 1 works without one, which is FR-20.
So the screen offers to create an account, to sign in, to continue with a
federated account, and to carry on without any of them. The last of those is
not a concession hidden at the bottom; it is a stated route, because a
product that demands an identity before it will count a squat has
misunderstood what it is for.

![Camera permission, the way in, and Home](../assets/ui/forma-screens-1-entry.png)

**Figure 8.5** The first three screens a new trainee meets. S10 makes the promise about the camera at the moment it costs something, and S12 offers the way past an account rather than hiding it.

**S13 is the only screen that can strand somebody, so it carries the way
out.** A password is the one thing in this product a trainee can lose, and a
sign-in form without a route to reset it is a locked door with no handle. The
link sits under the password field, where somebody who has just failed to
sign in is already looking.

**S14 asks for an address and a password and nothing else.** Every field at
registration costs sign-ups, and the system needs none of the usual ones: the
assessment is geometric and normalised, so it does not want a height, a weight
or an age. A display name is optional and S17 is where it is set. There is no
confirm-password field either; the field reveals what was typed instead, which
solves the same problem without the second box.

**The password rule is one rule: length.** Section 3.1.1.2 of NIST SP 800-63B-4
requires a verifier to compare a new password in full against a list of
commonly used, expected or compromised values, and forbids composition rules
such as mixtures of character types (Temoshok et al., 2025). The same section
sets the minimum at fifteen characters where the password stands alone and
eight where it is one factor of several. This product takes the first, because
it has no second factor to lean on. What the server holds is a verifier the
password cannot be recovered from, which is NFR-S8.

![Signing in, creating an account, and the way back in](../assets/ui/forma-screens-6-sign-in.png)

**Figure 8.6** The four account screens. Registration asks for an address and a password and nothing else, and the route back in sits under the password field on S13.

## 8.4 Screen States

A screen has more than its success state, and the requirements name the others
by hand. Each one below is reached by the system in normal use, and each has a
designed appearance rather than an undefined one.

**Table 8.4** The states the requirements name, and where each one appears

| State | Screen | Required by | Phase |
|---|---|---|---|
| No specification loaded: the file and the check it failed, and no partial list offered | S11 | FR-23 | This |
| Not tracking: reported, with the start control still available | S3 | UC-02 | This |
| Media volume very low, or the device set not to interrupt | S3 | P1 and FR-27 | This |
| Framing needs correcting: the specific correction, not a generic failure | S3 | FR-02 | This |
| Pose lost during a set: announced once, counting resumes by itself | S4 | FR-27 | This |
| Frame rate below the floor: reported, and the set recorded as degraded | S4, S5 | FR-27, NFR-P2 | This |
| Set interrupted: recorded as incomplete, with the partial count kept | S5 | UC-03 | This |
| A fault with no authored cue: recorded and reported, not silently dropped | S5 | FR-24 | This |
| History with nothing in it yet | S6 | NFR-U5 | This |
| Permission refused permanently: the route into system settings | S10 | 3.2 | This |
| Local history merging into the account on first sign-in | S13 | FR-18 | Second |
| A question the system will not answer | S5, S7 | FR-35 | Second |
| No connection, or the guard refused the answer: the static description, with a line saying the explanation could not be given | S8 | UC-12 | Second |
| Deleting the account: what goes with it, stated before it goes | S17 | FR-31 | Second |

**The volume state is the one that would otherwise be invisible.** A trainee
whose media volume is at two, or whose phone is set not to interrupt, gets a
set where the count advances, the tracking indicator is green, the summary
lists faults, and not one cue is heard. Every indicator the product shows is
correct and the product has failed completely. Android reports both the media
volume and the interruption filter, so S3 reads them and says so before the
set rather than leaving the trainee to discover it afterwards.

![The warning, the live set, and the summary](../assets/ui/forma-screens-3-set.png)

**Figure 8.7** The three screens of a set. The repetition count is the largest element on the live screen by a wide margin, and the summary lists every fault raised, spoken or not.

**A set with no completed repetition is not written.** Starting and ending
without moving is a mistake, not a session, and a history filling with empty
entries makes the history worth less than it costs.

## 8.5 Screen Flow

![How the screens connect, and the two paths through them](figures/out/fig-8-1-screen-flow.png)

**Figure 8.8** The training path across the top and the history path below. The two accented edges are the shortcuts: back to set-up after a set, and straight from Home into the set just finished.

Three properties of the flow in Figure 8.8 are deliberate.

**Set-up is on the path and cannot be bypassed, but it cannot block
either.** Every route into a set passes through it, so the framing is always
reported and the guide is always one tap away; neither is a condition of
starting.

**After a set, the shortest path is back to set-up, not to Home.** The common
case after a set is another set of the same exercise, and the trainee is still
across the room. Routing them through Home would make the most frequent action
the longest one. The guide does not reopen on a repeat: they have just done
the exercise.

**Home opens the last set directly, without going through the list.** The
card on Home already names that set, and somebody who has just finished
training and picked the phone back up wants that one set far more often than
they want every set they have ever done. Making them pass through S6 to
reach a record S1 was already showing them is the list existing for its own
sake. S6 remains the only route to everything else, and S7 knows which way
it was entered so that back goes where the trainee came from.

**Identity sits beside the flow, not inside it.** S12 to S17 are reached from
S9, and nothing on the training path passes through them. That placement is
the design decision, not an accident of layout: it is what makes FR-20
visible in the interface rather than only in the requirements.

## 8.6 Visual Language

The design file is built on **bound design tokens, not literal values**:
fourteen colour variables, eight spacing steps, four radii and a ten-step type
ramp, each bound in the file instead of typed into a shape. The colour
meanings asserted here are therefore enforced by the file instead of merely
described by it.

**Colour carries exactly one meaning, and it is state.** A fault is warm, a
pass is cool, and everything structural is neutral. Nothing is coloured for
decoration, because a palette that colours both decoration and state cannot be
read at a glance from three metres, which is the only reading condition that
matters during a set.

**Type is sized for distance, not for density.** The repetition count is the
largest element on the live screen by a wide margin, because it is the one
number the trainee may glance at mid-set. Everything else on that screen is
deliberately subordinate.

**The welcome screen is the one place the brand is the whole screen**, and it
is still built from the same tokens. The surface is the dark training surface,
the logo is the one drawn for it, and the only coloured control is the one the
product would rather the trainee took. A warm wash behind it would read as a
fault to anyone who had used the product for a week, which is what happens
when a palette that means something is used for decoration once.

## 8.7 Prototype

A navigable prototype of all seventeen screens, built in Figma across three
pages: the brand, the screens at 412 by 990, and the screen flow. That is the
common Android reference frame, not a measurement of the target handset. The
handset's main display is 1080 by 2640 physical pixels, which is 384 by 939
device-independent pixels at the display density set on the test device, so
the prototype is drawn a little larger than the screen it is for. Nineteen
artboards cover the seventeen screens, because S3 has three states worth
drawing: the set-up screen, the guide that opens over it, and the warning that
the cues may not be heard. The guide's artboard is taller than a handset
screen, which is deliberate: it scrolls, and drawing it at 990 would have
shown a button cut in half instead of a sheet.

**The guide shows a photograph, not a drawing.** The first version drew the
line each rule measures against, which is a useful thing for a diagram to do,
and not what somebody about to train wants to look at. Every photograph the
product ships is licensed for it, and `docs/assets/ui/CREDITS.md` records the
source, the author and the licence of each. The squat shown here is by Matt
Moloney on StockSnap, released under CC0.

The screens themselves are printed beside the paragraphs that argue for them,
three and four to a figure rather than all nineteen at once, so that each one
is set at about seventy per cent of life size and can be read on the page.

**What the prototype demonstrates.** Figures 8.2 to 8.7 show the flows, the
information hierarchy, and the screen states, including the three that are
easiest to leave undesigned: framing that needs correcting, a fault that has
no authored cue, and cues the trainee will not hear because the phone is
muted. All three are states the system genuinely reaches, and all three have a
designed appearance, not an undefined one.

**What the prototype cannot establish, and what was checked on the device
instead.** Legibility at three metres and usability while out of breath are
properties of the handset in the real posture, not of a design file. Both were
checked on the target device. The repetition count and the tracking state were
readable at three metres in a glance, and the controls were operable
immediately after a set taken to near failure. This is one person on one
device, so it is an observation, not a usability study; what it rules out is
the failure that would have mattered most, which is type sized for a desk and
controls sized for a steady hand.

This is the bar the supervisor set for this phase: a UI/UX demonstration is
sufficient evidence of the product surface, and it does not need a shipped
application behind it.

:::lead
This chapter has presented seventeen screens, the states the requirements
name for them, and the two paths through the eleven this phase builds. The identity
screens sit beside the training path rather than in front of it, which is what
keeps a set available with no account and no connection.
:::
