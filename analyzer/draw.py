"""Drawing helpers: everything that puts marks on a video frame lives here.

M1 draws the frame number. Later milestones add player boxes, the ball,
court lines and the minimap.

How OpenCV drawing works:
- A frame is a NumPy array of shape (height, width, 3).
- Pixel positions are (x, y): x counts right from the left edge,
  y counts DOWN from the top edge (not up, like in math class).
- Colors are (Blue, Green, Red), not RGB. (0, 0, 0) is black,
  (255, 255, 255) is white.
- Drawing functions change the array in place; they don't return a new image.
"""

import cv2
import numpy as np

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def draw_frame_number(frame: np.ndarray, frame_index: int) -> None:
    """Write 'Frame N' in the top-left corner, on a black box so it's readable."""
    height = frame.shape[0]

    # Scale the text with the video, so it looks the same size
    # on a 720p clip and a 4K clip.
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = height / 900
    thickness = max(1, round(height / 400))
    margin = round(height / 60)

    text = f"Frame {frame_index}"
    # getTextSize tells us how big the text will be before we draw it,
    # so the black box can fit it exactly.
    (text_w, text_h), baseline = cv2.getTextSize(text, font, font_scale, thickness)

    # Black box behind the text. thickness=-1 means "filled".
    top_left = (margin, margin)
    bottom_right = (margin * 2 + text_w, margin * 2 + text_h + baseline)
    cv2.rectangle(frame, top_left, bottom_right, BLACK, thickness=-1)

    # putText's position is the text's BOTTOM-left corner, not its top-left.
    text_origin = (margin + margin // 2, margin + margin // 2 + text_h)
    cv2.putText(frame, text, text_origin, font, font_scale, WHITE, thickness, cv2.LINE_AA)
