# Python Pioneer Trivia Game

[![CI](https://github.com/FNCIshantbluhh/python-trivia-game/actions/workflows/ci.yml/badge.svg)](https://github.com/FNCIshantbluhh/python-trivia-game/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A terminal quiz game that tests Python history, features and basic syntax. Built as a Unit 1 mini project to practise core Python fundamentals.

## Features

- Asks for the player's name and runs a five-question multiple-choice quiz (A/B/C/D)
- Instant feedback after every answer, showing the right answer when you miss
- Score tracking with a score-based closing message
- Replay loop: restart with a zero score or quit

## Concepts practised

Variables and strings, integers, arithmetic and comparison operators (`+=`, `==`), `if`/`elif`/`else`, a `for` loop over the questions and a `while` loop for replay.

## Requirements

Python 3.9 or newer. No third-party packages.

## Run

```bash
python main.py
```

Answer with `A`, `B`, `C` or `D`. At the end of a round type `yes` to play again or `no` to finish. Invalid answer choices count as incorrect; only `yes` starts another round.

## Design

```text
SHOW welcome and instructions
ASK for player's name
REPEAT
    SET score to zero
    FOR each question
        SHOW question and choices
        READ and normalize answer
        IF answer is correct: add one to score and show Correct!
        ELSE: show Incorrect and the right answer
    SHOW score and a message based on score
    ASK whether to play again
UNTIL answer is no
SHOW thank-you message
```

## Project files

| File | Purpose |
|------|---------|
| `main.py` | The game |
| `Pseudocode.txt` | Design pseudocode |
| `Flowchart.md` | Program flowchart |
| `Testing_Report.txt` | Test cases and results |

## Author

Ishant Gite · PRN 2126UMLM1079 · Sanjivani University (AIML)

## License

Released under the [MIT License](LICENSE).
