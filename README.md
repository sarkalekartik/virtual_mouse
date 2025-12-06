# virtual_mouse
virtual_mouse in python


Virtual Mouse with Hand Tracking — Full Code & Tutorial
-------------------------------------------------------
In this video I show how to build a gesture-controlled virtual mouse using your webcam, MediaPipe (Hand Landmarks), OpenCV, NumPy and PyAutoGUI. You can move the cursor, left/right click, scroll and drag using simple hand gestures.

🔧 Requirements
pip install opencv-python mediapipe pyautogui numpy

📁 Full script (copy into virtual_mouse.py)
--------------- paste this block ---------------
<PASTE YOUR FULL SCRIPT HERE — include the final working file you used in the recording>
--------------- end block --------------------

🛠 How it works (brief)
- MediaPipe detects hand landmarks.
- Index finger maps to screen coordinates → move cursor.
- Index+Middle close → left click.
- Index+Middle+Ring close → right click.
- Thumb+Index vertical distance → scroll.
- Fist → mouse drag.

⏱ Chapters / Timestamps
0:00 Intro
0:30 What we’ll build
1:10 Install & environment setup
2:00 Code walk-through: detection & landmarks
5:30 Cursor mapping & smoothing
7:15 Click, right-click & scroll gestures
9:00 Dragging & safety (mouseUp on exit)
10:00 Demo
12:00 Troubleshooting & tips
13:00 Wrap-up & next steps

💡 Tips
- Use a plain background and good lighting for best detection.
- Adjust mapping range (e.g. (100,540)/(100,380)) based on your camera crop.
- On macOS/Windows, grant Accessibility / Control permissions for PyAutoGUI.

👍 If you liked this tutorial, please Like, Subscribe and hit the Bell 🔔



#Hashtags
#MediaPipe #OpenCV #Python #ComputerVision #GestureControl
