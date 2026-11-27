# Tamil Visuals – Chola Dynasty

## Project Overview
This project creates historical Tamil visuals using JSON prompting with the SCALE framework.

## SCALE Framework
- **Subject:** Tamil people living during the Chola dynasty around 1025 CE.
- **Composition:** Wide establishing shot and close-up shot.
- **Action:** Flower vendors arranging jasmine flowers and people walking naturally.
- **Location:** Thanjavur, Tamil Nadu, near Brihadisvara Temple.
- **Esthetic:** Photorealistic historical cinematic reconstruction with natural lighting.

## Generated Images
1. `image1_base.png` – Base image (early morning, wide shot).
2. `image2_golden_hour.png` – Golden-hour lighting variation.
3. `image3_closeup.png` – Close-up composition variation.

## Generated Video
- `tamil_video.mp4` – 5-second cinematic zoom video created from the base image using Python.

## Tools Used
- Python
- JSON Prompting
- SCALE Framework
- ImageIO
- Pillow
- NumPy

## JSON Validation
Command used:
`python -m json.tool tamil_prompt.json`

Result: JSON validation successful.

## Note
The video uses a slow camera zoom effect. It does not contain generated character movement or audio.
