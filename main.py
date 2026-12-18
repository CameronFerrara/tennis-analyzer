"""Entry point for the tennis analyzer.

Milestone 0: read a video frame by frame and write an identical copy.
Later milestones will process each frame between the read and the write.

Usage:
    python main.py --input samples/sample.mp4
    python main.py --input samples/sample.mp4 --output output/my_copy.mp4
"""

import argparse
import sys
from pathlib import Path

import cv2


def parse_args() -> argparse.Namespace:
    """Read the command-line options (--input, --output)."""
    parser = argparse.ArgumentParser(description="Tennis match analyzer")
    parser.add_argument("--input", required=True, type=Path, help="video to analyze")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="where to write the result (default: output/<input name>_copy.mp4)",
    )
    return parser.parse_args()


def copy_video(input_path: Path, output_path: Path) -> int:
    """Copy a video frame by frame with OpenCV. Returns the number of frames written."""
    reader = cv2.VideoCapture(str(input_path))
    if not reader.isOpened():
        raise RuntimeError(f"Could not open video: {input_path}")

    # The writer has to know the frame rate and size up front,
    # so read them from the input video.
    fps = reader.get(cv2.CAP_PROP_FPS)
    width = int(reader.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(reader.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"Input: {width}x{height} at {fps:.2f} fps")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    # A "fourcc" is a four-letter code naming the video codec.
    # "mp4v" is built into opencv-python, so it works without extra installs.
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))
    if not writer.isOpened():
        reader.release()
        raise RuntimeError(f"Could not create output video: {output_path}")

    frame_count = 0
    try:
        while True:
            # ok is False once there are no frames left.
            # frame is a NumPy array of shape (height, width, 3), in BGR color order.
            ok, frame = reader.read()
            if not ok:
                break
            # Later milestones will draw on `frame` here.
            writer.write(frame)
            frame_count += 1
    finally:
        # Always close both files, even if something above crashed;
        # an unreleased writer leaves a broken, unplayable file.
        reader.release()
        writer.release()

    return frame_count


def main() -> int:
    args = parse_args()

    if not args.input.is_file():
        print(f"Error: input file not found: {args.input}", file=sys.stderr)
        return 1

    output_path = args.output or Path("output") / f"{args.input.stem}_copy.mp4"

    frames = copy_video(args.input, output_path)
    print(f"Wrote {frames} frames to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
