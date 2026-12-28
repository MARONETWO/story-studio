# Gemini review
### TOP PROBLEMS

#### Problem 1 (Shot 2): Direct Script Contradiction Between Narration Header and Action Text
* **Violation:** The shot header establishes `KEEPER: Then, one foggy night, the light went out.` and the timing reserves 0.0–2.1 s for speech followed by 2.1–3.1 s of pure ambience. However, the `ACTION` line begins with the contradictory sentence: `No narration or dialogue.` This will cause the voice generation pipeline to omit the Keeper's line or create desynchronisation across audio/video render layers.

#### Problem 2 (Shot 1): 3-Second Retention Hook Failure
* **Violation:** FILMCRAFT Section 1 mandates that 50–60% of drop-off occurs in the first 3 seconds and requires an immediate curiosity gap or audio hook ("Is it food?"). Shot 1 assigns 0.0–2.2 s to a slow Keeper narration, followed by 1.0 s of mandatory silence (2.2–3.2 s). Sana’s audio hook does not land until 3.2 s, leaving the critical 2.2–3.0 s drop-off window in total dead air over an unmoving lunchbox. The Keeper line must be compressed to under 1.2 s so Sana's hook lands firmly inside the 3-second threshold.

#### Problem 3 (Shot 4 & Shot 5): Flawed Optical Reflection Geometry
* **Violation:** In Shot 4 and Shot 5, the script specifies: `hinge seaward, and raises the child-facing edge in one broad movement. The mirror-polished exterior stops at 45 degrees beneath the hood.` Basic optics dictates that light falling vertically from an overhead hood onto an exterior surface angled 45° toward the children will reflect **backwards into the children's faces**, not horizontally out to sea. To reflect light seaward toward the boat, the mirror must angle upward and seaward (hinge pier-side/toward children, seaward edge propped upward, or box placed facing seaward).

#### Problem 4 (Shot 4): Character POV and Framing Inconsistency
* **Violation:** The `POV` line claims: `POV: Rashad recognises the lantern's physical limitation...` Yet `CAM_START` is framed as `Rear three-quarter behind Safia's left shoulder. Safia left, Rashad centre...` Seeing Rashad in the frame from behind Safia's shoulder is Safia's point of view, not Rashad's. Under the POINT OF VIEW LAW, the POV must match the camera anchor (Safia watching Rashad's frustration and Sana's breakthrough).

#### Problem 5 (Shot 6 & Shot 7): Repetitive Full-Frame Obstruction Wipe Cuts (AI Hallucination Risk)
* **Violation:** Shot 6 ends with a pier timber filling 100% of the frame to hide time passage. Shot 7 immediately repeats the exact same trick: ending on a black upright filling 100% of the frame to jump to the lighthouse stairs in Shot 8. Back-to-back full-frame occlusion cuts are visually repetitive. More critically, an AI video model (Veo) fed a keyframe of 100% featureless dark wood grain has zero character/scene anchors, causing extreme interpolation distortion and artifacting on the transition.

#### Problem 6 (Shot 8): High AI Generation Failure Risk on Multi-Character Stair Locomotion
* **Violation:** In a 4-second clip, Shot 8 requires the camera to perform a vertical crane move past an iron newel while Sana stands and two other characters (Rashad and Safia) actively climb stairs, plant their feet, and settle physical momentum through knees, hips, and shoulders. Generating complex multi-character stair climbing and sudden deceleration in a short AI clip reliably causes sliding feet, rubbery limb deformation, and structural tearing. Characters must already be planted on the landing at second 0.

#### Problem 7 (Shot 3 & Shot 4): Check (A) Inconsistency at Cut Boundary
* **Violation:** Shot 3 `CAM_END` states: `Safia's arm lowers toward the fixed downward hood ABOVE the rail shelf.` The motion finishes in Shot 3. Yet Shot 4 `CAM_START` resets her arm to mid-action (`Safia's arm lowers toward...`), while Shot 4 `ACTION` states her hand is already resting beside the switch. Under Check (A), `CAM_START` at second 0 must match the exact resting physical state left by Shot 3's final frame.

#### Problem 8 (Shot 10): Pacing Collision in Narration and Promise Line
* **Violation:** Shot 10 is 8 seconds long. Keeper line 1 ends at 2.8 s; silence lasts until 3.8 s; headlights appear at 4.4 s. The Keeper's closing promise line ("Come back tomorrow, Harbor Hollow is waiting.") is crammed between 5.0 s and 7.9 s (2.9 s duration) while the camera pushes into Safia's face. This rushes the deep British storytelling delivery and violates natural speech decay before the clip cut at 8.0 s.

---

### EXACT REPLACEMENT TEXT

#### Fix 1 (Shot 2): Correct Action Text and Keeper Sync
```text
## SHOT 2 (4 s)
POV: Rashad's disbelief as the familiar revolving beam breaks its rhythm and fails to return.
KEEPER: Then, one foggy night, the light went out.
ACTION: Keeper 0.0–1.8 s: "Then, one foggy night, the light went out." Environmental ambience alone 1.8–2.8 s. The revolving beam stutters at 0.6 s, returns weakly at 1.3 s and dies completely at 2.2 s. Rashad stiffens, tightening his satchel strap before 2.8 s. Sana presses the closed lunchbox to her chest. Safia flinches, holding her breath. Their weight settles through shoulders, hips, knees and planted feet. All watch the dark tower ahead-left without turning. The distant fishing boat continues pitching in cold fog. A distant foghorn begins at 2.8 s.
```

#### Fix 2 (Shot 1): Compress Narration to Land Sana's Hook Inside 3 Seconds
```text
## SHOT 1 (10 s)
POV: Sana's fascination with the brilliant streak racing across her lunchbox. Her hungry excitement gives way to curiosity about the sweeping light.
KEEPER: Harbor Hollow had one light.
ACTION: The lighthouse beam races across Sana's closed silver lunchbox from frame zero. Keeper 0.0–1.2 s: "Harbor Hollow had one light." Ambience alone 1.2–2.2 s. Sana 2.2–3.2 s: "Is it food?" Rashad 3.8–5.3 s: "It's a lighthouse, Sana." Sana 6.0–7.5 s: "...Then I'm hungry." Safia notices a tiny fishing boat pitching offshore. Safia left, Rashad centre, Sana right, all behind the end rail facing seaward. The fixed brass electric lantern above the rail shelf is off. The striped lighthouse sweeps ahead-left. Nobody turns to speak.
```

#### Fix 3 & Fix 4 (Shot 4): Correct Physical Optical Geometry and POV Staging
```text
## SHOT 4 (6 s)
POV: Safia watches Rashad's frustration turn to hope as Sana's angled lunchbox catches the sky.
ACTION: Rashad studies the bolted bracket and rigid downward hood. Rashad 0.2–1.8 s: "It's fixed. It only shines down!" Sana places her unlatched box on the broad shelf, hinge toward herself, and tilts the mirror-polished lid open 45 degrees upward and seaward beneath the hood. Sana 2.8–3.8 s: "Is it a mirror?" A sharp sliver of cold sky reflection angles forward across the tin. Rashad's jaw relaxes into a wide grin. Rashad 4.6–5.6 s: "Sana. That's genius." Safia rests her palm beside the large electric switch housing. Rashad's forehead goggles remain untouched.
CAM_START: Rear three-quarter behind Safia's left shoulder. Safia left, Rashad centre, Sana right holding unlatched lunchbox. Safia's hand rests beside the switch housing beneath the downward hood. Tiny boat pitching upper right.
CAM_END: Low oblique across rail shelf. Fixed hood above polished lid exterior. Hinge child-side, lid propped 45 degrees upward facing seaward. Reflected angle points out to sea. Safia's hand poised beside switch; Rashad delighted above.
```

#### Fix 5 (Shot 5): Correct Reflection Ray Dynamics
```text
## SHOT 5 (5 s)
POV: Safia trusts the improvised mirror and commits to the rescue, watching the reflected light clear the end of the pier.
ACTION: Sana braces the box on the broad shelf, maintaining the polished exterior lid angled 45 degrees upward and seaward directly beneath the rigid hood. Safia 0.8–2.2 s: "Let's light it up." At 2.5 s Safia presses the large electric switch. Neutral-white light falls vertically onto the lid and bounces cleanly forward over the rail toward the distant boat. Rashad watches the beam alignment. The bolted lantern cannot swivel; only the angled lid redirects its light seaward. All three remain safely behind the rail, bodies oriented toward equipment and sea.
```

#### Fix 6 (Shot 7 & Shot 8): Eliminate Redundant Wipe and Anchor Landing Generation
```text
## SHOT 7 (7 s)
CAM_END: Lateral tracking frame beside Safia's urgent profile looking back toward the dark lighthouse tower on the shore. Barnaby and Sana framed in the lower background. No full-frame obstruction wipe.

## SHOT 8 (4 s)
POV: Sana's breathless anticipation as she faces the dark doorway of a room that should be blazing with light.
ACTION: All three children are already securely planted on the enclosed upper iron landing at frame zero, catching their breath. Sana stands foremost, closed lunchbox tucked beneath her left arm; Rashad and Safia stand close behind her right shoulder. Their momentum is already stationary. All three stare forward into the open, dark lamp-room doorway. A faint curved brass support emerges beyond

# ChatGPT vote
OBJECT: The story is strong, but the merged revisions introduce a physical reflection error, continuity conflicts and several contradictory production instructions. Apply these exact corrections before locking.

### 1. SHOT 1 — `action`
Restore natural narration speed and preserve the lunchbox's initial state.

**CORRECTED TEXT:**
> The lighthouse beam races across Sana's closed, already-unlatched silver lunchbox from frame zero. Keeper 0.0–2.2 s: "One light kept Harbor Hollow safe." Ambience alone 2.2–3.2 s. Sana 3.2–4.2 s: "Is it food?" Rashad 4.6–6.1 s: "It's a lighthouse, Sana." Sana 6.6–8.1 s: "...Then I'm hungry."

Retain the remaining original action and camera beats. The moving reflection provides the immediate visual hook without rushing the Keeper.

### 2. SHOT 2 — `action`, `camera_beats`, `lighting`, `ambience`, `foley`, `music`

Keep the restored Keeper narration, but synchronise every field.

**CORRECTED TIMELINE:**
- **0.0–2.4 s:** Keeper: "Then, one foggy night, the light went out."
- **0.6 s:** Beam stutters.
- **1.3 s:** Beam returns weakly.
- **Before 2.3 s:** Rashad tightens his satchel strap.
- **2.3 s:** Beam dies completely, synchronised with "out."
- **2.4–3.4 s:** Environmental ambience alone. No music, foreground foley or speech.
- **3.4 s:** Distant foghorn rises gently.
- **3.4–4.0 s:** Safia releases her held breath.

Remove all conflicting timings from the other fields.

### 3. SHOT 3 — `cam_end`

The revised action establishes Safia's hand before Shot 4. The end picture must reflect that.

**CORRECTED TEXT:**
> Rear three-quarter behind Safia's left shoulder. Safia left, Rashad centre, Sana right holding her closed, already-unlatched lunchbox. Safia's hand rests firmly beside the large electric switch housing. The fixed downward-facing brass hood hangs above the broad rail shelf. Tiny boat upper right.

Copy this exact end picture into Shot 4 `cam_start`.

### 4. SHOT 4 — `action` — CRITICAL PHYSICS CORRECTION

The merged revision reverses the mirror geometry. Raising the seaward edge redirects vertically descending light **back toward the children**, not toward the boat.

The original geometry was correct.

**CORRECTED TEXT:**
> Sana places her unlatched box on the broad shelf, hinge seaward, and raises the child-facing edge until the mirror-polished exterior rests at 45 degrees to the horizontal beneath the unlit hood. The polished exterior faces upward and seaward. Sana 2.8–3.8 s: "Is it a mirror?" A narrow sliver of cold sky reflects across the polished surface. Rashad's jaw relaxes into a wide grin.

Retain the remaining revised action.

**Permanent geometry lock:**
- Hinge: seaward.
- Raised edge: child-facing.
- Lid: 45 degrees above horizontal.
- Reflective exterior: upward and seaward.
- Incident light: vertically downward.
- Reflected light: horizontally seaward.

### 5. SHOT 5 — `action`

**CORRECTED OPENING:**
> Sana braces the box on the broad shelf, hinge seaward and child-facing edge raised, maintaining the mirror-polished exterior at exactly 45 degrees to the horizontal directly beneath the rigid downward hood. Safia 0.8–2.2 s: "Let's light it up." At 2.5 s Safia presses the large electric switch. Neutral-white light falls vertically onto the lid and reflects horizontally over the rail toward the distant boat.

Apply the same geometry to Shots 4–6, including every start picture, end picture and generation prompt.

### 6. SHOT 7 — `camera_beats`, `cam_end`, `transition_out`

Remove "looking back." It risks violating the camera-moves-not-people law.

**CORRECTED CAMERA BEATS:**
> 5.2–6.5 s: The camera travels beside Safia's urgent profile as her eyes lift toward the dark lighthouse ahead-left. Her body and feet remain planted along the established forward axis.  
> 6.5–7.0 s: Continue a restrained drift onto Safia's tense silhouette against the dark tower, with Barnaby and Sana framed in the lower background. No full-frame occlusion.

**CAM_END:**
> Safia's tense three-quarter silhouette against the dark striped lighthouse ahead-left. Barnaby and Sana remain in the lower background. Cold blue-grey dusk, lighthouse completely extinguished.

**TRANSITION_OUT:**
> Motivated hard location cut from the dark lighthouse exterior to its enclosed upper landing. Carry the continuous sea bed across the cut, progressively filtering it through masonry. This is an explicitly authorised elapsed-time location cut, not a continuous-action picture match.

### 7. SHOT 8 — `cam_start`, `reactions`, `foley`

The revised action correctly removes difficult climbing animation, but the original supporting fields still describe arrivals.

**CAM_START:**
> Low-angle view across the enclosed iron landing behind Sana's already-planted boots. Iron railing left. Rashad and Safia are already stationary behind her right shoulder. Cold silver window light crosses the iron floor.

**REACTIONS:**
> Sana stiffens at the unexpected darkness. Rashad and Safia remain securely planted behind her, their breathing gradually slowing. Rashad's jaw tightens as the curved brass support becomes visible. Safia's brows lift slightly. All three remain oriented toward the doorway.

**FOLEY:**
> Controlled breathlessness, subtle coat movement, a softly settling satchel buckle, faint lunchbox rattle and natural iron-room resonance. No climbing footsteps or arriving footfalls.

Retain the revised action and rising jib.

### 8. SHOT 10 — Synchronise all timing fields

The new action conflicts with the existing camera, ambience and music timings.

**CORRECTED `camera_beats`:**
> 0.0–0.6 s: Begin one rising diagonal glide above the brass rim, revealing the stationary engraved V.  
> 0.6–1.8 s: Drift gently across the readable engraving during the Keeper's narration.  
> 1.8–2.8 s: Continue upward through the ambience-only second.  
> 2.8–3.4 s: Retain the V below Safia's profile as silent recognition registers.  
> 3.4–3.5 s: Follow her lifting eyeline toward the window.  
> 3.5–4.8 s: Reveal paired headlights rounding the cliff bend and disappearing into fog.  
> 4.8–7.8 s: Approach Safia's determined three-quarter expression during the promise line.  
> 7.8–8.0 s: Deliberate emotional hold.

**CORRECTED `ambience`:**
> Continuous window wind and distant sea. Environmental ambience alone 1.8–2.8 s. A faint distant vehicle engine recedes with the headlights. Sea and wind decay naturally from 7.5–8.0 s.

**CORRECTED `music`:**
> Post-mix only. Withdraw completely for 1.8–2.8 s. One questioning piano note at recognition, unresolved low cello beneath the promise, fading gently into the sea. No music in clip.

### 9. GLOBAL — Runtime and production fields

- Correct the screenplay heading from **62 seconds** to **60 seconds**.
- Confirm shot durations: **10 + 4 + 6 + 6 + 5 + 5 + 7 + 4 + 5 + 8 = 60 seconds**.
- Add explicit `story_beat`, `emotion`, `cam_move`, `dialogue` and `transition_out` fields to every shot sheet before keyframe generation.
- Use the latest camera-moves-not-people law throughout. The Keeper is exclusively a voice.
- Keeper narration and music remain separate post-production tracks.
- Preserve the exact closing promise: **"Come back tomorrow, Harbor Hollow is waiting."**

## Final verdict

| Category | Assessment |
|---|---|
| Opening hook | PASS |
| Story structure | PASS |
| Character humour | PASS |
| Emotional progression | PASS |
| Educational bulb moment | PASS after physics correction |
| Mirror geometry | FAIL until corrected |
| Camera staging | PASS after corrections |
| Audio synchronisation | PASS after corrections |
| Continuity | PASS after corrections |
| Cliffhanger | PASS |
| Runtime | 60 seconds |

**Current merged script: 9.0/10.**  
**After these corrections: 9.7/10 — APPROVE FOR SCRIPT LOCK.**

No additional story rewrite is necessary. Preserve the ten shots, characters, rescue, comedy, missing lens, engraved V and closing promise. Complete these corrections before council sign-off or any paid generation.

spent_estimate_usd=0.10
