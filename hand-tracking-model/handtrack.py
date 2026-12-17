## opencv - handles video 
## mediapipe - detect hand landmarks 
import threading
import time
import cv2
import mediapipe as mp


def draw_styled_bbox(
    img,
    x1,
    y1,
    x2,
    y2,
    label="Hand",
    color=(128, 0, 128),  # Purple (BGR)
    corner_len=20,
    corner_thickness=2,
):  
    if label.lower() == "left":
        color = (238, 130, 238)
    elif label.lower() == "right":
        color = (115, 245, 140)
    else:
        color = (238, 130, 0)
    # 1. Draw subtle main bounding box (optional: remove if you only want corners)
    cv2.rectangle(img, (x1, y1), (x2, y2), color, 1, cv2.LINE_AA)

    # 2. Draw thick L-shaped corner brackets
    # Top-Left
    cv2.line(
        img, (x1, y1), (x1 + corner_len, y1), color, corner_thickness, cv2.LINE_AA
    )
    cv2.line(
        img, (x1, y1), (x1, y1 + corner_len), color, corner_thickness, cv2.LINE_AA
    )
    # Top-Right
    cv2.line(
        img, (x2, y1), (x2 - corner_len, y1), color, corner_thickness, cv2.LINE_AA
    )
    cv2.line(
        img, (x2, y1), (x2, y1 + corner_len), color, corner_thickness, cv2.LINE_AA
    )
    # Bottom-Left
    cv2.line(
        img, (x1, y2), (x1 + corner_len, y2), color, corner_thickness, cv2.LINE_AA
    )
    cv2.line(
        img, (x1, y2), (x1, y2 - corner_len), color, corner_thickness, cv2.LINE_AA
    )
    # Bottom-Right
    cv2.line(
        img, (x2, y2), (x2 - corner_len, y2), color, corner_thickness, cv2.LINE_AA
    )
    cv2.line(
        img, (x2, y2), (x2, y2 - corner_len), color, corner_thickness, cv2.LINE_AA
    )

    # 3. Calculate text size to build a snug background box
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.6
    font_thickness = 2
    (text_w, text_h), baseline = cv2.getTextSize(
        label, font, font_scale, font_thickness
    )

    # Keep label box inside screen even if hand reaches the top edge
    pad = 6
    box_y1 = max(0, y1 - text_h - pad * 2)
    box_y2 = box_y1 + text_h + pad * 2
    box_x2 = x1 + text_w + pad * 2

    # 4. Draw filled label background box and white text inside it
    cv2.rectangle(img, (x1, box_y1), (box_x2, box_y2), color, cv2.FILLED)
    cv2.putText(
        img,
        label,
        (x1 + pad, box_y2 - pad - 2),
        font,
        font_scale,
        (255, 255, 255),  # White text
        font_thickness,
        cv2.LINE_AA,
    )


def detect_gesture(hand_landmarks, hand_label):
    lm = hand_landmarks.landmark
    fingers = []

    # 1. Thumb (compares X coordinates; direction depends on Left vs Right hand)
    # Assumes the image is already horizontally flipped (selfie view)
    if hand_label == "Right":
        fingers.append(1 if lm[4].x < lm[3].x else 0)
    else:  # "Left"
        fingers.append(1 if lm[4].x > lm[3].x else 0)

    # 2. Other 4 fingers (compares Y coordinates; smaller Y means higher up on screen)
    tip_ids = [8, 12, 16, 20]
    pip_ids = [6, 10, 14, 18]
    for tip, pip in zip(tip_ids, pip_ids):
        fingers.append(1 if lm[tip].y < lm[pip].y else 0)

    # Map finger states [Thumb, Index, Middle, Ring, Pinky] to gesture names
    if fingers == [1, 1, 1, 1, 1]:
        return "Open Palm"
    elif fingers == [0, 0, 0, 0, 0]:
        return "Closed Fist"
    elif fingers == [0, 1, 1, 0, 0]:
        return "Peace / Victory"
    elif fingers == [0, 1, 0, 0, 0]:
        return "Pointing Up"
    elif fingers == [1, 0, 0, 0, 0]:
        return "Thumbs Up"
    else:
        return f"Fingers: {sum(fingers)}"



mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles
mp_hands = mp.solutions.hands

cap = cv2.VideoCapture(0)
with mp_hands.Hands(
    model_complexity=0,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5) as hands:
  while cap.isOpened():
    success, image = cap.read()
    image = cv2.flip(image, 1)
    if not success:
      print("Ignoring empty camera frame.")
      # If loading a video, use 'break' instead of 'continue'.
      continue

    # To improve performance, optionally mark the image as not writeable to
    # pass by reference.
    image.flags.writeable = False # to get the image into proper original color 
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(image) # the model to generate coordinate online 

    # Draw the hand annotations on the image.
    image.flags.writeable = True # to change the image i.e add the coordinate on image 
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    if results.multi_hand_landmarks and results.multi_handedness: # if positions 
      for hand_landmarks, handedness in zip(
        results.multi_hand_landmarks, results.multi_handedness
    ):
        hand_label = handedness.classification[0].label # the hand label 
        # print(hand_landmarks.landmark)
        # breakpoint()
        if hand_label == "Left":
            color_ = (238, 130, 238)
        elif hand_label == "Right":
            color_ = (115, 245, 140)
        else:
            color_ = (238, 130, 0)
        mp_drawing.draw_landmarks(
              image,
              hand_landmarks,
              mp_hands.HAND_CONNECTIONS,
              landmark_drawing_spec=None,
              connection_drawing_spec=mp_drawing.DrawingSpec(color=color_, thickness=2),
          )
        xs = [int(pt.x * image.shape[1]) for pt in hand_landmarks.landmark]
        ys = [int(pt.y * image.shape[0]) for pt in hand_landmarks.landmark]
        pad = 15
        x1, y1 = max(0, min(xs) - pad), max(0, min(ys) - pad)
        x2, y2 = min(image.shape[0], max(xs) + pad), min(image.shape[1], max(ys) + pad)
        # cv2.rectangle(image, (x1, y1), (x2, y2), (238, 130, 238), 1)
        gesture = detect_gesture(hand_landmarks, hand_label)
        display_text = f"{hand_label}/{gesture}"
        draw_styled_bbox(image, x1, y1, x2, y2, color = (238, 130, 238), label = display_text)
    # Flip the image horizontally for a selfie-view display.
    cv2.imshow('MediaPipe Hands', image)
    if cv2.waitKey(5) & 0xFF == ord("q"):
      break
cap.release()
cv2.destroyAllWindows()