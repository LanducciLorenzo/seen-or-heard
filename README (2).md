# Seen or heard? False memories for pictures, written words and heard words

A browser-based recognition memory experiment (English and Italian) that extends the design of my MSc thesis on false memories in the multimodal DRM paradigm (University of Florence, 2026).

**Status:** in development. Not yet run with participants and not reviewed by an ethics committee, so the data it produces must not be used for publication.

## Research question
Do people falsely remember items that were never presented less often when they study pictures than when they read or hear words? In my thesis, pictures produced the best memory and the fewest false memories. This task tests the same effect online, with all three formats for every participant.

## Design
- **Within-subject:** every participant studies one block in each format: heard words, written words and pictures.
- **Stimuli:** 24 semantic categories (e.g. fruit, tools, birds) in six sets of four. From each studied category, 8 items are drawn at random. Each item is shown for 1.5 s, followed by a 0.5 s blank.
- **Distractor:** 30 s of true/false sums between study and test.
- **Recognition test (old/new):**
  - *old:* 4 studied items per category
  - *lure:* 2 typical members of each studied category that were never shown (the critical items)
  - *base:* 2 typical members of unstudied categories, to estimate how often people say "old" anyway
- **Counterbalancing:** 6 set-to-format rotations × 6 format orders. A participant who returns gets the sets they have not studied yet.
- **Final questionnaire:** visual and verbal cognitive style items, a question on whether they wrote anything down, and sound problems.
- **Quality checks:** a sound check before the heard block, timing of each item, and how often the participant left the page.
- **Pilot mode** (`index.html#pilot`): participants list category members and name pictures, to check the stimuli before the real study.

## Data
Nothing is sent to a server. At the end the participant sees their own results and can copy or download a CSV with one row per test trial (item, role, answer, accuracy, reaction time, format, counterbalancing condition, questionnaire answers).

## Run it
Open `index.html` in Chrome or Safari. It is a single file with no installation needed. Heard words use the browser's built-in voice, which is enough for a demo; a real study would use the same recorded audio for everyone.

## Credits
Research question and design choices: Lorenzo Landucci. Built with the help of AI coding tools.
Pictures: Noto Color Emoji, © 2022 Google Inc., under the SIL Open Font License 1.1 (see `LICENSE-images.txt`).
