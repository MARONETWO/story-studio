# Gemini review
### Top Problems

#### Problem 1: Shot 10 — Violation of Sound Order & Narration Spacing Law
* **Shot:** 10
* **Issue:** Rule 9 dictates that the Keeper/narrator speaks first at second 0, followed by ~1.0 s of pure ambience before character dialogue. In Shot 10, Safia speaks first (0.8–1.4 s), followed awkwardly by the Keeper (2.4–4.8 s and 5.0–7.8 s). This breaks the audio pipeline law and sandwiches character speech ahead of narration.
* **Exact Replacement Text:**
```text
ACTION: Keeper 0.0–2.2 s: "Someone took Harbor Hollow's light." Ambience alone 2.2–3.2 s. The rising viewpoint clears the ledge rim, revealing a single engraved capital V on the stationary silver button. Safia 3.2–3.8 s, softly but clearly: "V." Rashad and Sana lean in, studying the clue. Beyond the glass, two tiny vehicle headlights round a bend on the cliff road below and vanish into coastal mist. Ambience alone 5.2–5.8 s. Keeper 5.8–7.8 s: "Come back tomorrow, Harbor Hollow is waiting." Safia's eyes remain locked on the dark road.
```

---

#### Problem 2: Shot 2 — Missing Keeper Audio Timestamps
* **Shot:** 2
* **Issue:** Shot 2 lists dialogue for the Keeper ("Then, one foggy night, the light went out.") but provides zero timestamps in the ACTION block. With the beam stuttering at 0.6 s, dying at 2.2 s, and a total runtime of 4.0 s, the narration timing must be mathematically pinned to prevent collision with foley and visual cues.
* **Exact Replacement Text:**
```text
ACTION: Keeper 0.0–2.0 s: "Then, one foggy night, the light went out." Ambience alone 2.0–4.0 s. Motivated by the narration, the sweeping beam stutters at 0.6 s, returns weakly at 1.3 s, and dies completely at 2.2 s, plunging the tower into cold dark. Rashad stiffens, his hand tightening on his satchel strap. Sana clutches the silver lunchbox to her chest. Safia flinches, taking a sharp breath. Weight settles back through their heels; all bodies remain facing seaward toward the dead tower ahead-left. Distant fishing boat pitches on the horizon. No character dialogue.
```

---

#### Problem 3: Shot 7 — Unplayable Dialogue Density in 7 Seconds
* **Shot:** 7
* **Issue:** Four distinct lines are crammed into 6.2 seconds of real time (Barnaby, Sana, Barnaby, Safia) with 0.3 s gaps. This creates machine-gun dialogue that destroys phone-speaker intelligibility and violates Rule 6 ("short pauses, speaking in turn, phone-speaker clarity"). The comedic rhythm needs breathing room so Safia’s urgent turn lands.
* **Exact Replacement Text:**
```text
ACTION: Elapsed time concealed behind the post. Barnaby's boat is moored safely to the pier end, rolling on gentle swells. Barnaby stands on deck looking toward the harbour, blue cap already pulled low. Sana holds her closed lunchbox. Pier lantern off. Barnaby 0.8–2.4 s: "Lost? Just looking for my hat." Sana 2.8–3.6 s, dryly: "On your head." Barnaby 4.0–4.6 s: "Found it!" Safia 5.2–6.4 s, sharp and urgent: "The light's still out!" All eyes snap upward toward the black tower ahead-left without turning their bodies.
```

---

#### Problem 4: Shot 1 — 10-Second Hook Pacing Drag
* **Shot:** 1
* **Issue:** Filmcraft Rule 1 warns that 50–60% of drop-off happens in the first 3 seconds, requiring cuts or distinct visual micro-changes every 3–5 seconds. A single 10-second continuous orbit across three dialogue lines drags. The visual geometry must push through micro-phases (tight macro detail to wide silhouette depth) to maintain retention velocity.
* **Exact Replacement Text:**
```text
CAMERA_BEATS: ONE rapid-accelerating right-side orbit from seaward macro to high-depth silhouette. 0–2.2 s (Keeper): tight macro tracking across the intense ivory glare sweeping across Sana's silver lunchbox lid. 2.2–3.2 s (Ambience pause): whip-glide outward along the rail, snapping into Sana's expectant profile as her smile blooms. 3.2–4.6 s: hold Sana's delivery ("Is it food?"), then pivot smoothly past Rashad's deadpan profile (4.6–6.1 s). 6.1–8.1 s: glide behind Sana's crestfallen slump into a deep three-quarter perspective. 8.1–10.0 s: settle firmly behind Rashad's shoulder, framing the cold sweeping tower ahead-left and the tiny struggling boat dead ahead.
```

---

#### Problem 5: Shot 4 — AI Video Generation Risk on Lunchbox Hinge Mechanics
* **Shot:** 4
* **Issue:** Asking an AI video model in vertical 9:16 to render a child's hands cleanly opening a latched metallic box along a 180-degree hinge while tracking rigid brass lamp brackets in 6 seconds causes severe limb morphing, floating hinges, and rubbery metal artifacts. The shot must begin with the lunchbox *already unlatched*, requiring only a single, stable tilt-open gesture.
* **Exact Replacement Text:**
```text
ACTION: Rashad stares up at the immovable downward hood. Rashad 0.2–2.1 s: "It's fixed. It only shines down!" Sana lifts the unlatched lid of her silver lunchbox, swinging the mirror-polished inner face upward to catch the sky at a 45-degree angle beneath the hood. Sana 2.6–3.8 s: "Is it a mirror?" A sharp streak of cool grey daylight flashes across the polished tin. Rashad 4.2–5.5 s: "Sana. That's genius." Safia shifts her grip to rest directly beside the pier lantern's heavy toggle switch. Goggles remain locked on Rashad's forehead.
FOLEY: Unlatched tin lid swings open on brass pin, metal catches cool air, damp wool sleeves brush wood rail, heavy electric switch housing creaks under Safia's palm.
```

---

#### Problem 6: Shot 8 — AI Locomotion Failure Risk (Stair Footfalls)
* **Shot:** 8
* **Issue:** AI video generators consistently fail at rendering feet ascending spiral or iron steps (sliding treads, merging boots, flickering risers). Describing three children climbing stair treads for 0–2 seconds invites noticeable visual corruption. The camera must originate above the tread line, framing boots already planted on the upper landing.
* **Exact Replacement Text:**
```text
CAM_START: Close low-angle pedestal start at the landing threshold, obscuring the open stair drop below. Sana's red-trimmed boots and blue hem are already firmly planted on the ribbed iron platform; Rashad and Safia's legs step up the final riser behind her through cold stairwell fog.
CAMERA_BEATS: ONE vertical pedestal rise up the children's backs. 0–1.2 s: rise rapidly past Sana's planted boots and wet wool hem, cutting off the hazardous stair treads. 1.2–2.5 s: track up Sana's back as she clutches her lunchbox under her arm, clearing Rashad's satchel and Safia's hood. 2.5–4.0 s: crest Sana's shoulder to reveal the dark arched opening of the lamp room, framing the cold silhouette of the empty mounting beyond.
```

---

#### Problem 7: Shot 3 — Deficit of Ridley Scott Visual Style
* **Shot:** 3
* **Issue:** The visual staging is flat. It relies on standard blue-hour dusk without Scott’s signature heavy atmosphere: back-scattered haze, layered silhouettes, hard edge backlight cutting through sea spray, or moisture textures on skin and oilskin fabric.
* **Exact Replacement Text:**
```text
LIGHTING: Classic Ridley Scott maritime atmosphere. Heavy, backlit sea mist rolls across the pier deck, catching the tiny white pinpoint of the boat's lantern like a diffused star. Strong, cool rim light cuts along Safia's mustard oilskin hood, jawline, and extended arm, creating a dense graphic silhouette against the deep blue-grey fog. Wet timber rail glints with sharp specular highlights; dark, unlit lighthouse looms as an ominous matte silhouette on the left.
```

---

#### Problem 8: Shot 9 — Hallucination Hazard on Button Engraving
* **Shot:** 9
* **Issue:** Shot 9 requires the button to be seen on the inspection ledge, but the letter "V" must remain hidden until Shot 10. Directing an AI model to render a button where "the engraving remains obscured by the viewing angle" will cause the model to either hallucinate random symbols or expose the letter early, destroying the reveal. The button must be fully side-lit in silhouette, masked by the brass lip.
* **Exact Replacement Text:**
```text
ACTION: The children step onto the iron lamp-room floor and halt before the stripped brass pedestal. The glass Fresnel lens is completely gone; bare retaining brackets stand empty like broken teeth. On the waist-high brass ledge, the raised outer rim casts a heavy cast shadow across a small metallic disc; only a razor-thin rim of polished silver catches the exterior window light. The face of the object is entirely in shadow. Sana points toward the glint without touching it. Sana 2.7–3.6 s, deadpan: "Not food." Safia steps forward, leaning over the housing. No one touches the ledge.
CAM_END: Tight oblique macro along the raised rim of the brass pedestal. The button is banked in deep silhouette, revealing only a single crescent edge of polished silver. Safia's yellow cuff enters the upper frame; the gaping hollow of the stripped lens frame dominates the background.
```

---

### Score: 7.2 / 10

* **Verdict:** Story structure, character voices, and physic

# ChatGPT vote
OBJECT: The story is approved creatively, but these exact corrections are needed before production lock.

### 1. SHOT 1 — CAMERA_BEATS
**Issue:** A seaward-facing camera looking back at Sana’s lunchbox cannot simultaneously show the distant boat behind it. The camera also starts outside the prescribed character POV.

**Replace with:**
> ONE continuous right-side orbit. 0–2.2 s: begin just over Sana’s right shoulder, gliding across the brilliant white reflection sweeping over her closed silver lunchbox, the distant boat pitching beyond the rail. 2.2–3.2 s: accelerate around her right side into an offset seaward three-quarter view of her hopeful expression. 3.2–4.6 s: favour Sana’s delivery. 4.6–6.1 s: travel across Rashad’s deadpan profile. 6.1–8.1 s: curve back past Sana’s crestfallen expression as her whole posture sinks. 8.1–10 s: settle behind Rashad’s right shoulder, framing the sea ahead and the sweeping lighthouse ahead-left.

Update CAM_START accordingly.

### 2. SHOT 2 — SOUND ORDER
**Issue:** “Ambience alone 2.0–4.0 s” conflicts with the prescribed breath catch, foley and cello.

**Replace with:**
> Keeper 0.0–2.0 s. No further speech. From 2.0–3.0 s, retain only continuous environmental ambience and natural character foley. Introduce the distant foghorn gently at 3.0 s, followed by the restrained cello beneath its decay.

### 3. SHOT 3 — LIGHTING
**Issue:** A tiny boat lantern 80–100 metres away cannot produce hard rim lighting on the children.

**Replace with:**
> Dense, cold sea mist rolls across the pier deck. The distant cabin lantern remains a tiny neutral-white point, producing only a faint local halo in the surrounding mist. A visible brighter band of cold sky above the horizon motivates the silver rim along Safia’s mustard hood, braid and extended arm. Wet timber catches restrained reflections. The extinguished lighthouse remains a dark silhouette on the left shore.

### 4. SHOTS 7–8 — TRANSITION CONTINUITY
**Issue:** Shot 7 ends on a black vertical upright, whereas the revised Shot 8 opens directly on a ribbed horizontal threshold. The matching transition has been lost.

**Replace SHOT 8 CAM_START with:**
> Vertical 9:16. Begin on a near-black iron newel filling the frame, matching Shot 7’s final upright and narrow cold edge. The rising camera clears its upper edge to reveal the ribbed iron landing floor. Sana’s boots and blue dress hem are already firmly planted on the landing. Rashad and Safia step onto the landing behind her. No open stair drop or moving stair risers are visible.

### 5. SHOT 8 — ACTION AND FOLEY
**Issue:** The original climbing action contradicts the revised camera plan, which places Sana on the landing from the beginning.

**Replace ACTION with:**
> Following the concealed location cut, Sana is already standing securely on the enclosed upper landing, her closed silver lunchbox tucked under her left arm. Rashad and Safia complete their arrival behind her. Their momentum settles naturally through knees, hips and shoulders. All three stare into the open, dark lamp-room doorway. No dialogue.

**Replace FOLEY with:**
> Two staggered arrivals on the iron landing, boots settling, coat fabric shifting, satchel buckle tapping softly, muffled lunchbox rattle and controlled breathing.

Remove the newly introduced red trim from Sana’s boots unless it exists in her frozen reference.

### 6. SHOTS 9–10 — PROP CONTINUITY
**Issue:** Nobody touches the ledge, yet Safia’s cuff rests against it and subsequently brushes it.

**Replace throughout both shots with:**
> Safia’s mustard-yellow cuff remains visibly suspended just beside the raised brass rim without touching it. The button remains completely stationary. No contact with the ledge, button or mounting.

Replace cuff-contact foley with quiet raincoat fabric movement.

### 7. SHOT 10 — CAMERA_BEATS
**Issue:** The original camera timing still reveals the V during the old dialogue window, contradicting the revised narration and speech spacing.

**Replace with:**
> ONE slow rising diagonal dolly. 0–2.2 s: during the Keeper’s opening line, travel along the raised brass rim, retaining the mysterious silver crescent without revealing its engraving. 2.2–3.2 s: during the ambience-only gap, rise above the rim until the engraved capital V becomes clearly readable. 3.2–3.8 s: retain the stationary V as Safia whispers its name. 3.8–5.2 s: continue upward alongside Safia’s profile, revealing the distant headlights rounding the cliff-road bend and disappearing into fog. 5.2–5.8 s: hold the empty road in quiet suspense. 5.8–7.8 s: glide toward Safia’s determined eyes during the Keeper’s promise. 7.8–8.0 s: deliberate final emotional hold.

### 8. SHOT 10 — PROMISE LINE DURATION
**Issue:** The eight-word promise delivered in two seconds requires approximately 240 words per minute, undermining the Keeper’s warm, measured storytelling voice.

**Replace timing with:**
> Keeper 0.0–2.2 s: “Someone took Harbor Hollow’s light.”  
> Ambience alone 2.2–3.2 s.  
> Safia 3.2–3.8 s: “V.”  
> Headlights disappear 3.8–4.8 s.  
> Dramatic pause 4.8–5.0 s.  
> Keeper 5.0–7.9 s: “Come back tomorrow, Harbor Hollow is waiting.”

Synchronise CAMERA_BEATS with these final timings.

### 9. GLOBAL — RUNTIME AND SHOT-SHEET LOCK
- Correct the episode heading from **62 seconds to 60 seconds**. The ten listed durations total exactly 60 seconds.
- Remove every superseded dialogue and action reference from the dependent FACES, REACTIONS, CAMERA_BEATS, FOLEY and MUSIC fields.
- Add explicit `story_beat`, `emotion`, `cam_move`, `transition_out`, `previous_scene_summary` and `mood_track` fields to every production shot sheet.
- Preserve the character-only POV override throughout. The Keeper is exclusively a voice track.

**VERDICT: CONDITIONAL APPROVAL.** The central rescue, lunchbox reflection, comedy, missing lens and engraved V cliffhanger are strong. No structural rewrite is needed. Apply the corrections above, reconcile the final shot sheets, and return for council lock before any paid generation.

spent_estimate_usd=0.10
