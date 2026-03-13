# Virtual Mouse

A simple **virtual mouse** application that lets you control the system mouse pointer using hand gestures (or other input methods) detected via a camera. This project is intended for learning computer vision, gesture recognition, and input automation on Windows.

---

## Features

- Move the mouse pointer based on camera input (e.g., hand position)
- Left-click / right-click via gestures or keyboard shortcuts
- Adjustable sensitivity and smoothing
- Works on Windows 10/11

---

## Requirements

- Windows 10 or later
- Python 3.8+
- A working webcam

---

## Dependencies

Install dependencies using `pip`:

```bash
pip install -r requirements.txt
```

Typical dependencies include:

- `opencv-python`
- `mediapipe` (for hand tracking)
- `pyautogui`
- `numpy`

---

## Installation

1. Clone or download the repository:

```bash
git clone https://github.com/yourusername/virtual_mouse.git
cd virtual_mouse
```

2. (Optional) Create and activate a virtual environment:

```bash
python -m venv venv
.\venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the main script:

```bash
python main.py
```

The application will open the webcam feed and start tracking your hand. Move your hand to move the mouse cursor. Use the configured gesture (e.g., pinching or finger movement) to click.

---

## Configuration

You can adjust settings (sensitivity, smoothing, gesture thresholds) in the configuration file or at the top of the main script.

Common options:

- `SENSITIVITY`: How fast the cursor moves relative to movement in the camera frame
- `SMOOTHING`: Number of frames to average to reduce jitter
- `CLICK_GESTURE`: Which gesture triggers a click (e.g., pinch, finger distance)

---

## Troubleshooting

- **Camera not detected**: Ensure the webcam is connected and not in use by another application.
- **Cursor jitter**: Increase smoothing or lower sensitivity.
- **Clicks not registering**: Make sure the correct gesture is enabled and detected in the feed.

---

## Project Structure

- `main.py` – Entry point (starts camera capture and gesture recognition)
- `gesture.py` – Defines gesture detection logic
- `mouse_control.py` – Converts gestures into mouse movements/clicks
- `requirements.txt` – Python dependencies

---

## Contributing

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -m "Add new feature"`
4. Push to the branch: `git push origin feature-name`
5. Open a pull request.

---

## License

This project is licensed under the MIT License. See `LICENSE` for details.// filepath: c:\Users\suman\OneDrive\Desktop\virtual_mouse\README.md

# Virtual Mouse

A simple **virtual mouse** application that lets you control the system mouse pointer using hand gestures (or other input methods) detected via a camera. This project is intended for learning computer vision, gesture recognition, and input automation on Windows.

---

## Features

- Move the mouse pointer based on camera input (e.g., hand position)
- Left-click / right-click via gestures or keyboard shortcuts
- Adjustable sensitivity and smoothing
- Works on Windows 10/11

---

## Requirements

- Windows 10 or later
- Python 3.8+
- A working webcam

---

## Dependencies

Install dependencies using `pip`:

```bash
pip install -r requirements.txt
```

Typical dependencies include:

- `opencv-python`
- `mediapipe` (for hand tracking)
- `pyautogui`
- `numpy`

---

## Installation

1. Clone or download the repository:

```bash
git clone https://github.com/yourusername/virtual_mouse.git
cd virtual_mouse
```

2. (Optional) Create and activate a virtual environment:

```bash
python -m venv venv
.\venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the main script:

```bash
python main.py
```

The application will open the webcam feed and start tracking your hand. Move your hand to move the mouse cursor. Use the configured gesture (e.g., pinching or finger movement) to click.

---

## Configuration

You can adjust settings (sensitivity, smoothing, gesture thresholds) in the configuration file or at the top of the main script.

Common options:

- `SENSITIVITY`: How fast the cursor moves relative to movement in the camera frame
- `SMOOTHING`: Number of frames to average to reduce jitter
- `CLICK_GESTURE`: Which gesture triggers a click (e.g., pinch, finger distance)

---

## Troubleshooting

- **Camera not detected**: Ensure the webcam is connected and not in use by another application.
- **Cursor jitter**: Increase smoothing or lower sensitivity.
- **Clicks not registering**: Make sure the correct gesture is enabled and detected in the feed.

---

## Project Structure

- `main.py` – Entry point (starts camera capture and gesture recognition)
- `gesture.py` – Defines gesture detection logic
- `mouse_control.py` – Converts gestures into mouse movements/clicks
- `requirements.txt` – Python dependencies

---

## Contributing

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -m "Add new feature"`
4. Push to the branch: `git push origin feature-name`
5. Open a pull request.

---

## License

This project is licensed under the MIT License. See `LICENSE` for details.