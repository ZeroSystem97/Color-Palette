# Color Palette (Flask)

A simple Flask web app that extracts the most frequent colors from an uploaded image and displays them as swatches.

## Features
- Upload an image (JPG/PNG/etc.)
- Extract top colors using NumPy
- Display colors as swatches with hex and RGB
- Modern UI styling via `static/css/styles.css`

## Requirements
- Python 3.9+

## Setup
```bash
# 1) Clone or cd into this directory
cd Color-Palette

# 2) (Optional) Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3) Install dependencies
pip install -r requirements.txt

# 4) Run the app
python main.py
```

The app starts in debug mode on `http://127.0.0.1:5000`.

## Usage
1. Open the app in your browser.
2. Choose an image file and click "Upload Image".
3. The top detected colors will appear as color swatches.

## Project Structure
```
Color-Palette/
├── main.py                 # Flask app and color extraction
├── templates/
│   └── index.html          # Upload form and color swatches
└── static/
    └── css/
        └── styles.css      # Modern UI styles
```

## Notes
- The color extraction uses frequency of exact RGB values (no clustering). For large images or a more human-friendly palette, consider resizing the image or using k-means clustering.
- Supported formats depend on Pillow; common formats like PNG/JPG work out-of-the-box.

## License
MIT
