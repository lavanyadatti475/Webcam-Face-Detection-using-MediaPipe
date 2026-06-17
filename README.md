# Webcam Face Detection using MediaPipe

## Objective

Detect whether a candidate is present in front of the webcam in real time.

## Features

- Real-time webcam feed
- Face detection using MediaPipe
- Bounding box visualization
- Confidence score display
- Candidate presence monitoring
- Multiple face detection
- Detection accuracy tracking

## Installation

```bash
pip install mediapipe opencv-python
```

## Run

```bash
python main.py
```

## Output

```json
{
  "face_detected": true,
  "confidence": 0.96
}
```

## Edge Cases Tested

- No face detected
- Multiple faces detected
- Partial face visibility
- Low lighting conditions