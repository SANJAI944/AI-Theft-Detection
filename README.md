# AI Theft Detection

[**Open live demo**](https://sanjai944.github.io/demos/vision/)

Try a photo or allow camera access. The browser demo uses TensorFlow.js COCO-SSD for person detection and keeps frames on the device. The desktop version below uses YOLOv8 with optional Telegram alerts.

A webcam monitor by [Sanjai T.](https://sanjai944.github.io/) for spaces where an unexpected visitor warrants a closer look.

YOLOv8 detects **people**. The model cannot identify theft, intent, or whether someone has permission to enter. Review alerts yourself. A detection alone is never evidence of wrongdoing.

## Run locally

Use a desktop with Python 3.11, a webcam and a graphical display. From a terminal in the project folder, run

```sh
python -m venv .venv
```

Activate the environment with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS or Linux. Then run

```sh
python -m pip install -r requirements.txt
python detector.py
```

The first run downloads the YOLOv8 nano weights. Allow camera access. OpenCV displays bounding boxes around people in the default webcam feed. Press **q** in the preview to quit.

## Detection and alerts

- The model filters for the COCO person class at a confidence threshold of 0.60.
- A first detection triggers a console alert. Another can occur after 120 seconds, even if the same person stays in view.
- By default, the app keeps frames in memory and sends no photos. Only monitor spaces where you have permission.

### Optional Telegram photos

Start a conversation with your bot first. Set both environment variables in the terminal where you launch the app. In PowerShell, use the following commands with your own values.

```powershell
$env:TELEGRAM_BOT_TOKEN = Read-Host "Bot token" -MaskInput
$env:TELEGRAM_CHAT_ID = Read-Host "Chat ID"
python detector.py
```

Use PowerShell 7.1 or newer for the masked prompt. Keep credentials out of Git. With both variables set, each alert sends an annotated JPEG to the selected Telegram chat. Delivery may briefly pause the preview. Failed attempts also start the cooldown. Unset both variables to return to local mode.

## Tests

Run `python -m unittest -v` to check alert timing and simulated Telegram responses. The tests require no camera, model weights or network connection.
