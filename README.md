# Tennis Analyzer

Turns phone video of amateur tennis (tripod behind the baseline) into an
annotated video, a top-down minimap, and match stats.

> **Status:** early development. Milestone 1 — the program currently reads a
> video and writes a copy with the frame number drawn on every frame.

## Setup

Requires Python 3.11.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

```powershell
python main.py --input samples/sample.mp4
```

The result is written to `output/sample_annotated.mp4`. Use `--output` to choose
another path.

## Project layout

```
main.py        entry point: runs the pipeline on one video
analyzer/      pipeline modules (court, players, ball, events, stats, draw)
training/      labeling and fine-tuning notebooks
samples/       one short sample clip
results/       evaluation numbers and example outputs
```

## Roadmap

- [x] M0: Repo skeleton
- [x] M1: Video in, video out
- [ ] M2: Player tracking
- [ ] M3: Court mapping and minimap
- [ ] M4: Ball tracking baseline
- [ ] M5: Fine-tune the ball model
- [ ] M6: Bounce and hit detection
- [ ] M7: Stats
- [ ] M8: Demo and write-up
