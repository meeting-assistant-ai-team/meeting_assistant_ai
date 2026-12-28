# MeetMind: project brief (paste this into your AI tool first)

## Problem
People leave meetings unsure who must do what by when. Manual notes miss tasks and
changes such as moved deadlines or cancellations. AI summaries can invent details.
MeetMind turns a recording into notes that a person can check against the transcript.

## What exists
- main.py: ffmpeg chunking, Groq Whisper transcription, Gemini extraction (Pydantic), checks
- app.py: Streamlit review screen (play, edit, approve, cancel, delete, restore, add)
- core.py, database.py: files, review logic, SQLite
- summary.py: overview, topics and risks with line numbers
- pages/1_Dashboard.py: tasks across meetings
- eval.py, eval_cases.json: precision, recall, field accuracy

## Current state
- 5/5 scripted cases pass. Too small to claim real-world accuracy; some runs used the backup model.
- A 37-minute recording was processed successfully (not scored).

## Limitations / possible work
1. Grow the evaluation set to 40+ cases, including mixed Hindi/Marathi-English
2. No speaker labels
3. Deadlines are spoken words, not dates
4. A valid line number does not prove the line supports the item

## Rules for the AI
- Free options only. Read the existing files before changing anything.
- Small changes, one feature at a time, and explain them.
- Keep the evidence checks and human approval.
- Never commit .env, meetmind.db, output/ or private recordings.
- Report only numbers that were actually measured. Run `python eval.py` after prompt or model changes.

## Teamwork
Work on your own branch (`git checkout -b your-feature`), open a pull request,
and agree who edits which file.
