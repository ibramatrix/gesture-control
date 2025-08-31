# 🖐️ AI Hand Gesture & Pose Control  

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)  
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green.svg)  
![Mediapipe](https://img.shields.io/badge/Mediapipe-Hand%20%26%20Pose%20Tracking-orange.svg)  
![License](https://img.shields.io/badge/License-MIT-yellow.svg)  

Control your PC with **hand gestures** using **MediaPipe**, **OpenCV**, and **PyAutoGUI**.  
Includes **gesture-based scrolling**, **keyboard shortcuts**, and **pose estimation** with a modern **CustomTkinter GUI**.  

---

## ✨ Features

### 🖱️ Hand Gesture PC Control
- **Cursor Control** → Move your index finger to control the mouse pointer.  
- **Left Click** → Pinch **Index + Thumb**.  
- **Right Click** → Pinch **Middle + Thumb**.  
- **Save (Ctrl+S)** → Pinch **Ring + Thumb**.  
- **Window Switch (Alt+Tab)** → Pinch **Pinky + Thumb**.  
- **Scroll Gestures** →  
  - Two fingers (Index + Middle) up → Scroll **up**.  
  - Two fingers (Index + Middle) down → Scroll **down**.  
- Works with **two hands** simultaneously.  

### 🧍 Pose Estimation
- Full-body **pose tracking**.  
- Displays **real-time FPS counter**.  

### 🖥️ GUI (CustomTkinter)
- Clean, modern interface with **dark theme**.  
- Easy navigation between:  
  - **PC Control Mode**  
  - **Pose Estimation Mode**  
  - **Exit**  

---

### 🚀 Installation
1. Clone the repository:
git clone https://github.com/your-username/ai-hand-gesture-control.git
cd ai-hand-gesture-control

2.(Optional) Create and activate a virtual environment:
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3.Install dependencies:

pip install -r requirements.txt


### ▶️ Usage

1.Run the app:

  python main.py

  Select 🖱️ Control PC to use hand gestures.
  
  Select 🧍 Pose Estimation to view body tracking.
  
  Press ESC to exit camera windows.
