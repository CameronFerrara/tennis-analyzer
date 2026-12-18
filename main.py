"""Entry point for the tennis analyzer.

Milestone 1: read a video frame by frame, draw the frame number on each
frame, and write the annotated video. Later milestones add more drawing
and analysis between the read and the write.

Usage:
    python main.py --input samples/sample.mp4
    python main.py --input samples/sample.mp4 --output output/my_video.mp4
"""

import argparse
import sys
from pathlib import Path

import cv2
import imageio_ffmpeg

from analyzer.draw import draw_frame_number


def parse_args() -> argparse.Namespace:
    """Read the command-line options (--input, --output)."""
    parser = argparse.ArgumentParser(description="Tennis match analyzer")
    parser.add_argument("--input", required=True, type=Path, help="video to analyze")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="where to write the result (default: output/<input name>_annotated.mp4)",
    )
    return parser.parse_args()


def process_video(input_path: Path, output_path: Path) -> int:
    """Read a video, annotate every frame, write the result. Returns frames written."""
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
    # We write with FFmpeg (bundled in the imageio-ffmpeg package) instead of
    # cv2.VideoWriter, because OpenCV on Windows can't write H.264 -- the
    # format browsers, VS Code and phones can play.
    # write_frames is a *generator*: send(None) starts it, then each
    # send(frame) pushes one frame into FFmpeg.
    writer = imageio_ffmpeg.write_frames(
        str(output_path),
        (width, height),
        fps=fps,
        codec="libx264",  # H.264
        pix_fmt_in="bgr24",  # OpenCV frames are BGR, 8 bits per channel
        pix_fmt_out="yuv420p",  # the pixel layout every player supports
        macro_block_size=2,  # H.264 needs even width/height; pads odd sizes by 1px
        output_params=["-movflags", "+faststart"],  # lets players start before the whole file loads
        ffmpeg_log_level="error",
    )
    writer.send(None)

    frame_count = 0
    try:
        while True:
            # ok is False once there are no frames left.
            # frame is a NumPy array of shape (height, width, 3), in BGR color order.
            ok, frame = reader.read()
            if not ok:
                break
            # frame_count is 0 for the first frame, 1 for the next, and so on.
            draw_frame_number(frame, frame_count)
            writer.send(frame)
            frame_count += 1
    finally:
        # Always close both, even if something above crashed;
        # an unclosed writer leaves a broken, unplayable file.
        reader.release()
        writer.close()

    return frame_count


def main() -> int:
    args = parse_args()

    if not args.input.is_file():
        print(f"Error: input file not found: {args.input}", file=sys.stderr)
        return 1

    output_path = args.output or Path("output") / f"{args.input.stem}_annotated.mp4"

    frames = process_video(args.input, output_path)
    print(f"Wrote {frames} frames to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
