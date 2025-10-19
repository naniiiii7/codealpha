# CodeAlpha_Hangman

Simple text-based Hangman game built to satisfy CodeAlpha internship task requirements.

## Project structure
```
CodeAlpha_Hangman/
├── main.py        # The Hangman game (run with `python main.py`)
├── README.md      # This file (instructions & guide)
└── .gitignore
```

## How to run (step-by-step)
1. Make sure you have Python 3 installed. Check with `python --version` or `python3 --version`.
2. Open a terminal (or command prompt) and navigate to the project folder.
3. Run the game with:
```bash
python main.py
# or on some systems
python3 main.py
```
4. Follow on-screen prompts. Type a single letter to guess. Type `quit` to exit early.

## What this implements
- A small list of 5 predefined words: `python`, `hangman`, `earth`, `rocket`, `matrix`.
- Maximum of 6 incorrect guesses allowed.
- Console I/O only (no graphics or audio).
- Uses Python concepts: `random`, loops, conditionals, strings, lists/sets, functions.

## Development & submission checklist (follow for CodeAlpha internship)

1. **Share your internship status on LinkedIn** and tag `@CodeAlpha` in the post.
2. **Complete the assigned projects** (this repository is for the Hangman task).
3. **Upload your source code to GitHub** in a repository named: `CodeAlpha_Hangman` (exactly this name).
   - Example commands (from the project folder):
     ```bash
     git init
     git add .
     git commit -m "Initial commit - Hangman game"
     gh repo create CodeAlpha_Hangman --public --source=. --remote=origin
     git push -u origin main
     ```
     *(Replace `gh repo create` with your preferred GitHub workflow if you do not use the GitHub CLI.)*
4. **Post a video explanation on LinkedIn** showing how the game works and include the GitHub repo link in the post. Tag `@CodeAlpha` in the post.
5. **Submit your completed task using the Submission Form** (use the link your organizer provided).
6. **Choose and complete 2 or 3 tasks** from the Python task list as instructed.

## Suggested GitHub repo contents & description
- Put `main.py` at the repo root.
- Use the repository name `CodeAlpha_Hangman`.
- Add a short `README.md` (this file) and a one-minute demo video or GIF in the repo (optional).

## Extra tips (optional improvements you can add later)
- Save a list of words in a file and load them dynamically.
- Add difficulty levels (short/medium/long words).
- Keep score across multiple games.
- Create a simple CLI menu to choose tasks and difficulty.

---
Good luck — build, demo, post, and submit. If you want, I can also:
- Generate a short LinkedIn post text you can copy-paste (with tags).
- Create GitHub `README` badges or a demo GIF placeholder.
- Create a short video script for your LinkedIn explanation.
Tell me which and I will add them into the repository.
