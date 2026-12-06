# Playbook: Professional Video Editing and Long-Form Production

Goal: edit the user's footage into polished videos, and extend them with motion graphics, sourced media, images, animation, captions and sound, with honest handling of assets and licences.

## Contents
1. Capabilities
2. Standard long-form workflow
3. Tool shortlist (verify live)
4. Assets and third-party content
5. Asset handoff for this domain
6. Quality bar
7. Checks

## 1. Capabilities the skill should cover

Cutting and pacing, silence and filler removal, captions and subtitles, B-roll placement, motion graphics (lower thirds, titles, kinetic text), image and chart generation, animation, sound design, music and ducking, loudness normalisation, colour correction and grading basics, aspect-ratio variants (16:9, 9:16, 1:1), thumbnails, exports for each platform.

## 2. Standard long-form workflow

1. Ingest: inventory files, probe codecs and durations (`ffprobe`), create proxies for heavy footage.
2. Transcribe with a free speech-to-text model (check model size against RAM/GPU).
3. Story pass: outline from the transcript and the user's goal; mark highlights and cuts.
4. Rough cut: remove dead air, repeats and mistakes; keep a cut list the user can review on screen.
5. B-roll and graphics plan: a table of moments, what is shown, where it comes from (user, sourced, generated).
6. Build overlays and motion graphics with the chosen code-based tool; render alpha or composite with FFmpeg.
7. Audio: clean, balance, add music and effects, duck under speech, normalise loudness.
8. Colour: consistency pass.
9. Captions: timed, styled, safe margins; review for errors.
10. QC and export per platform; keep an edit decision log.

## 3. Tool shortlist (verify live)

FFmpeg (core), a free speech-to-text engine (for example OpenAI Whisper or whisper.cpp), a code-based video framework for graphics (Remotion, HyperFrames or Revideo, subject to the licence check in `video-2d-3d.md`), Python (MoviePy or OpenCV for scripted edits), Audacity or scripted audio tools, an open-source editor (Kdenlive, Shotcut) when the user wants a manual GUI, Blender for 3D inserts. The Quality Lab decides which graphics pipeline to use.

## 4. Assets and third-party content

Source media only from verified free sites with licence checks (`asset-sourcing.md`). Use the asset ledger for everything outside the user's own files. If the user wants to use someone else's video, music or images, ask for permission or a licence, prefer linking or embedding to copying, and give source and credit. Never rip or re-upload protected content without permission.

## 5. Asset handoff for this domain

When a user says "edit my video", the skill must first list what it needs and cannot make itself: the raw footage, the voiceover if it should be a real voice, brand assets (logo, fonts, colours), any specific music or clips the user wants, and permissions. It should also say what it can create or source: motion graphics, captions, stock B-roll, sound effects, generated images and animations. It then asks the user to place items in the workspace folders (raw, B-roll, SFX, music, graphics, references) and confirms what arrived.

## 6. Quality bar

Purposeful cuts, consistent pacing, no jump-cut chaos, readable graphics, balanced audio at a stated loudness target, consistent colour, captions without errors, no default-looking templates reused everywhere, export specs matching the platform.

## 7. Checks

`ffprobe` specs, loudness measurement, caption proofreading, frame variety check on motion-graphics segments, side-by-side comparison with the user's reference style, final playback review notes.
