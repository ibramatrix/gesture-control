import cv2
import mediapipe as mp
import pyautogui
import time
import threading
import customtkinter as ctk
import numpy as np

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose
mp_hands = mp.solutions.hands


# ---------------- PC Control ----------------
def control_pc():
    cap = cv2.VideoCapture(0)
    screen_w, screen_h = pyautogui.size()

    # Smoothing buffer
    smooth_x, smooth_y = 0, 0
    alpha = 0.2  # smoothing factor (lower = smoother, slower)

    last_action_time = 0
    action_delay = 0.6  # seconds

    with mp_hands.Hands(max_num_hands=2,
                        min_detection_confidence=0.7,
                        min_tracking_confidence=0.7) as hands:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(rgb_frame)

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                    # Index fingertip (8)
                    ix = int(hand_landmarks.landmark[8].x * w)
                    iy = int(hand_landmarks.landmark[8].y * h)

                    # Smooth coordinates (exponential moving average)
                    smooth_x = int(alpha * ix + (1 - alpha) * smooth_x)
                    smooth_y = int(alpha * iy + (1 - alpha) * smooth_y)

                    # Map to screen
                    screen_x = np.interp(smooth_x, [0, w], [0, screen_w])
                    screen_y = np.interp(smooth_y, [0, h], [0, screen_h])

                    # Move cursor smoothly
                    pyautogui.moveTo(screen_x, screen_y, duration=0.05)

                    # Thumb (4), Middle finger tip (12), Ring (16), Pinky (20)
                    tx, ty = int(hand_landmarks.landmark[4].x * w), int(hand_landmarks.landmark[4].y * h)
                    mx, my = int(hand_landmarks.landmark[12].x * w), int(hand_landmarks.landmark[12].y * h)
                    rx, ry = int(hand_landmarks.landmark[16].x * w), int(hand_landmarks.landmark[16].y * h)
                    px, py = int(hand_landmarks.landmark[20].x * w), int(hand_landmarks.landmark[20].y * h)

                    current_time = time.time()

                    # ---------------- Gesture Controls ----------------
                    if current_time - last_action_time > action_delay:
                        # Left click (Index + Thumb close)
                        if abs(ix - tx) < 40 and abs(iy - ty) < 40:
                            pyautogui.click(button="left")
                            last_action_time = current_time

                        # Right click (Middle + Thumb close)
                        elif abs(mx - tx) < 40 and abs(my - ty) < 40:
                            pyautogui.click(button="right")
                            last_action_time = current_time

                        # Keyboard shortcut Ctrl+S (Ring + Thumb close)
                        elif abs(rx - tx) < 40 and abs(ry - ty) < 40:
                            pyautogui.hotkey("ctrl", "s")
                            last_action_time = current_time

                        # Keyboard shortcut Alt+Tab (Pinky + Thumb close)
                        elif abs(px - tx) < 40 and abs(py - ty) < 40:
                            pyautogui.hotkey("alt", "tab")
                            last_action_time = current_time

                    # ---------------- Scroll Gesture ----------------
                    # Index (8) and Middle (12) y-coordinates
                    if abs(iy - my) < 30:  # fingers aligned
                        if iy < h // 2:  # upper half of frame
                            pyautogui.scroll(40)  # scroll up
                        elif iy > h // 2:  # lower half of frame
                            pyautogui.scroll(-40)  # scroll down

            # Top-right floating window
            cv2.imshow("Control PC", frame)
            cv2.moveWindow("Control PC", screen_w - 400, 0)
            cv2.resizeWindow("Control PC", 400, 300)

            if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
                break

    cap.release()
    cv2.destroyAllWindows()


# ---------------- Pose Estimation ----------------
def pose_estimation():
    cap = cv2.VideoCapture(0)
    prev_time = 0

    with mp_pose.Pose(min_detection_confidence=0.5,
                      min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(rgb_frame)

            frame = cv2.cvtColor(rgb_frame, cv2.COLOR_RGB2BGR)
            mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

            # FPS
            curr_time = time.time()
            fps = 1 / (curr_time - prev_time) if prev_time else 0
            prev_time = curr_time
            cv2.putText(frame, f'FPS: {int(fps)}', (20, 70),
                        cv2.FONT_HERSHEY_PLAIN, 3, (0, 196, 255), 2)

            # Center window
            cv2.imshow("Pose Estimation", frame)
            cv2.moveWindow("Pose Estimation", 400, 100)

            if cv2.waitKey(1) & 0xFF == 27:
                break

    cap.release()
    cv2.destroyAllWindows()


# ---------------- Modern Tkinter Menu ----------------
def start_gui():
    ctk.set_appearance_mode("dark")   # Modes: "light", "dark", "system"
    ctk.set_default_color_theme("blue")  # Themes: "blue", "green", "dark-blue"

    root = ctk.CTk()
    root.title("AI Project Menu")
    root.geometry("400x250")

    label = ctk.CTkLabel(root, text="Choose an Option", font=("Arial", 20, "bold"))
    label.pack(pady=20)

    btn1 = ctk.CTkButton(root, text="🖱️ Control PC", width=200, height=40,
                         font=("Arial", 14), corner_radius=15,
                         command=lambda: threading.Thread(target=control_pc).start())
    btn1.pack(pady=10)

    btn2 = ctk.CTkButton(root, text="🧍 Pose Estimation", width=200, height=40,
                         font=("Arial", 14), corner_radius=15,
                         command=lambda: threading.Thread(target=pose_estimation).start())
    btn2.pack(pady=10)

    btn3 = ctk.CTkButton(root, text="❌ Exit", width=200, height=40,
                         font=("Arial", 14), corner_radius=15,
                         command=root.destroy)
    btn3.pack(pady=20)

    root.mainloop()


if __name__ == "__main__":
    start_gui()
