# Seen or heard? False memories for pictures, written words and heard words

A browser-based recognition memory experiment (English and Italian) that extends the design of my MSc thesis on false memories in the multimodal DRM paradigm (University of Florence, 2026).

**Status:** in development. Not yet run with participants and not reviewed by an ethics committee, so the data it produces must not be used for publication.

## Research question
Do people falsely remember items that were never presented less often when they study pictures than when they read or hear words? In my thesis, pictures produced the best memory and the fewest false memories. This task tests the same effect online, with all three formats for every participant.

## Hypotheses
False memory is the share of "yes" answers to typical words that were never there, minus the same share for groups that were not studied.

- **H1:** false memory is lower after pictures than after written words. This is the stricter test: both use the eyes, so only the picture differs.
- **H2:** false memory is lower after pictures than after heard words.

Earlier studies point the same way. Pictures reduced false recognition compared with words (Israel & Schacter, 1997), and seen words produced fewer false memories than heard words (Smith & Hunt, 1998). The effect is not guaranteed: it disappeared when pictures and words were mixed in the same list (Schacter et al., 1999). Here each format has its own block and its own test. Most of this work used lists of associated words, while this task uses categories.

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

## Analysis
`analysis.py` holds the analysis plan, written before any data. It needs numpy, pandas, scipy and statsmodels.

```
python analysis.py --simulate      # try it on invented data
python analysis.py data/*.csv      # analyse the downloaded files
python analysis.py --sample-size   # 144 people for an effect of dz = 0.30
```

It leaves out short previews, second goes, people who wrote words down, people who had trouble hearing and people without all three formats.

## Run it
Open `index.html` in Chrome or Safari. It is a single file with no installation needed. Heard words use the browser's built-in voice, which is enough for a demo; a real study would use the same recorded audio for everyone.

## Credits
Research question and design choices: Lorenzo Landucci. Built with the help of AI coding tools.
Pictures: Noto Color Emoji, © 2022 Google Inc., under the SIL Open Font License 1.1 (see `LICENSE-images.txt`).

## References
- Israel, L., & Schacter, D. L. (1997). Pictorial encoding reduces false recognition of semantic associates. *Psychonomic Bulletin & Review, 4*, 577–581.
- Schacter, D. L., Israel, L., & Racine, C. (1999). Suppressing false recognition in younger and older adults: The distinctiveness heuristic. *Journal of Memory and Language, 40*, 1–24.
- Smith, R. E., & Hunt, R. R. (1998). Presentation modality affects false memory. *Psychonomic Bulletin & Review, 5*, 710–715.
