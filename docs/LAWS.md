# LAWS OF STORY STUDIO (all of Mohammed's standing rules, condensed; the council and every critic read ALL of this)

## 1. Continuity (nothing may break)
Same faces, hair, clothes, props, place, geography, light, colour, time of day, music, speech and voice for every character, story thread and idea, shot to shot. Each shot starts from the previous shot's end picture and carries a short summary of the previous scene. Frozen character reference sheets are attached to every picture. Props keep the same size, shape, colour and place in every shot (nothing appears, vanishes or floats). Same voices, same look "no matter what".

## 2. Staging and point of view
Every shot is seen from ONE character's point of view (see the camera laws at the end). Characters keep looking at the sea, the boat, the lighthouse, the lamp or the lid; they never turn to the lens or to each other to speak. The camera moves, never the people. Every light has a visible source.

## 3. Beats (story structure)
The story is built from beats and each shot is one beat. Order: ordinary life/hook, the wrong, challenge, bigger challenge, twists, win or false victory, all is lost, help, climax, happy ending. The MOOD CHANGES at every beat (calm, tense, wonder, funny, urgent) and light, colour palette, music and sound change with it. Each shot has a mood-track line: emotion, light, colour palette, music (one or two instruments), location. A shot that does not push the story forward is cut. Every episode: a hook in the first 3 seconds, one central question posed early and a turn that moves it, one real laugh release after tension, a BULB MOMENT (a useful insight that enriches the viewer), and a mini-cliffhanger at the end with the promise line. Stakes are relatable to ordinary people (home, friends, light, work, a promise). Good beats evil; uplifting; the feeling is carried from beat to beat and sewn together.

## 4. Emotion
Faces always show real emotion that fits the moment and change from line to line. ONE feeling per shot, named in the shot sheet; everything serves it: faces, body language, props, background, any animal, weather, fog, colour grade, light, camera speed, music, foley, ambience, voice tone, pauses. Nothing may pull against it. The emotion at the end of a shot flows into the next shot.

## 5. Realism and look
Premium 3D animated family-film look, natural muted believable colours (never a golden or orange glow), expressive real faces. Everything true to scale and to its place; nothing out of geography. Animals and birds kept to the minimum, only if the story needs them, each with its own frozen reference. No collage, no panels, no text in pictures. No fire, flames, smoke or sparks unless the story needs it and it is shown with its sound.

## 6. Sound
Each character has a distinct voice (male voices on male faces, female on female), every speaker clearly audible and clearly different, speaking in turn with short pauses, lips matching. Natural foley and ambience at a clear medium level (waves, foghorn, wind, creaks), no hiss or strange noises. Music is one or two instruments, very low under dialogue, rising slightly in gaps and between shots, one continuous track for the episode. The Keeper narrator is a separate voice track laid over the clips (warm deep British storyteller), never inside the clips.

## 7. Series rules
Harbor Hollow cast and voices as in series/HARBOR_HOLLOW.md (Safia soft high British, Rashad lower husky British, Sana warm lively British, Keeper warm deep). Characters of all races join one by one with their own arcs. Original characters only; never copy an existing character or name a studio. No real people or brands. No medical, legal or financial advice from characters. Kids content. One story at a time. Altered/synthetic box ticked on every upload; the Keeper recap line from Episode 2 and the promise line "Come back tomorrow, Harbor Hollow is waiting." at the end.

## 8. How decisions are made
All planning is done in the script (pipeline/episode1.json, the only source). The council works on the script before a run. In a run: free checks, then critics. A critic that is down or gives half an answer never counts as a pass; a clip needs 2 real answers and more passes than fails. 3 tries for a picture, 2 for a video, then the run stops and keeps what passed. Nothing goes to the next step before it passed. Money: scripts/guard.py is the only door; one approval_id per amount Mohammed typed; no auto-reload.

## 9. Added Dec 27 (after Mohammed watched the 5-shot cut)
- BODY LAW: when anyone moves, turns, points or reacts, the WHOLE body moves with the head (shoulders, chest, hips, feet). Never a head turned alone or backwards.
- SOUND ORDER in a shot: the narrator speaks first, ambience (sea, wind) is already there from second 0 and never starts suddenly, and the characters speak only after the narrator has finished. Clip sounds fade 0.2 s in and out at every cut; a soft sea bed runs under the whole episode.
- ONE LOOK: late blue-hour dusk, cold muted blue-grey, same brightness and colour in every shot. A free automatic look check compares every clip to shot 1 and fails daylight, pale or golden shots before any critic is paid.
- COLOUR LOCK: Safia honey-gold hair, mustard-yellow raincoat, red boots; Rashad auburn hair, brass goggles, green scarf, brown satchel; Sana strawberry-blonde ponytail, brown jacket, blue dress, silver lunchbox; Barnaby white beard, blue cap, navy coat. Never changes.
- CHECKS: both critics check every START and END picture, and every clip (start picture, end picture, six frames, the video itself). The finished episode is watched once more as a whole.

## 10. Geography and staging (Dec 27)
The wooden pier runs straight out to sea. Sea, fog and the far boat are AHEAD of the children. The striped lighthouse stands on a rocky headland across the water, ahead on the LEFT. At the rail: Safia left, Rashad centre, Sana right. One brass lamp on the centre rail post, hood pointing straight down, never moves.
Every critic and the council get the full PLAN (story, geography, camera plan, light state, distances, sound order) BEFORE judging anything.


## CHARACTER-POV RULE and DIRECTOR STYLE (Mohammed, Dec 28 2026 10:21; overrides every earlier point-of-view line)
POINT OF VIEW LAW (Mohammed, Dec 28, replaces the narrator-only rule): during the story action the camera takes the CHARACTER'S point of view: we see what that character sees, through their eyes or just over their shoulder, and the picture follows their imagination, thoughts and feelings (worry makes the dark sea bigger and the boat smaller; hope makes the light bloom; fear tightens and tilts the frame); reverse shots show the faces reacting. The Keeper is only a voice and never a view. DIRECTOR STYLE: Ridley Scott: epic atmospheric wide anamorphic frames, backlit haze and fog, shafts of cold light, deep layered depth, textured detail, slow confident camera, silhouettes, handheld only in moments of fear.
Applies to every shot and scene of every series and every length. Characters still behave normally: their bodies face what they look at; nobody looks at the camera. Per-shot POV is written in the 'pov' field of the shot sheets; every critic reads it in THE PLAN before judging.


## CAMERA MOVEMENT LAW (Mohammed, Dec 28 10:24): the camera moves ALL THE TIME, in every shot, following the idea of the shot and of the movie (push-in, pull-back, tilt, pan, track, crane, orbit, slow drift, follow the action); it stops ONLY for a deliberate held moment of thought or emotion (a character pausing to think, a held beat after a line), then moves again. A shot with a totally still camera for its whole length is an error.
Every shot sheet has cam_start, cam_end and ONE cam_move. cam_start and cam_end must be clearly different framings, or the video stands still.


## CAMERA-MOVES-NOT-PEOPLE LAW (Mohammed, Dec 28 14:03; overrides every earlier turning, staging and narrator-view line): every shot is shown from a CHARACTER'S point of view (what that character sees, thinks, imagines, feels); the NARRATOR IS ONLY A VOICE and is NEVER a view or an observer. The characters keep their bodies, faces and eyes toward what they look at (the sea, the far boat, the lighthouse, the lantern, the lid) and they do NOT turn their faces or bodies toward the camera or toward each other to speak; they speak looking at the thing in front of them. THE CAMERA TRAVELS instead: it starts behind or beside them seeing what they see, then glides round, forward and across to their faces (front three-quarter or side) to show each reaction, then returns to what they see; reverse shots are made by the camera moving, never by people turning. Characters may move their eyes, lower or raise the head slightly, point with an arm, lift props and walk away from the camera; they never face the lens squarely. SPEECH SPACING: after the narrator's last word there is about 1 second of silence (only ambience) before any character speaks; characters never speak over the narrator or over each other.
