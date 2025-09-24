from flask import Flask, render_template, request
import numpy as np
from PIL import Image

app = Flask(__name__)

def get_color_palette(img_np):
    pixels = img_np.reshape(-1, 3)
    unique_colors, counts = np.unique(pixels, axis=0, return_counts=True)
    sorted_idx = np.argsort(-counts)
    top_colors = unique_colors[sorted_idx[:10]]
    return top_colors


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        image = request.files["image"]
        img = Image.open(image).convert("RGB")
        img_np = np.array(img)
        color_palette = get_color_palette(img_np)
        colors = []
        for rgb in color_palette.tolist():
            r, g, b = [int(v) for v in rgb]
            colors.append({
                "r": r,
                "g": g,
                "b": b,
                "hex": f"#{r:02x}{g:02x}{b:02x}"
            })
        return render_template("index.html", colors=colors)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)