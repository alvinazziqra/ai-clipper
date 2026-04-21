from flask import Flask, render_template, request
import os
import whisper
from moviepy import VideoFileClip

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["OUTPUT_FOLDER"] = OUTPUT_FOLDER

model = whisper.load_model("base")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["video"]
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        # Transcribe
        result = model.transcribe(filepath)

        # Ambil 1 highlight pertama (simple dulu)
        segment = result["segments"][0]

        start = max(0, segment["start"] - 2)
        end = segment["end"] + 2

        video = VideoFileClip(filepath)
        output_path = os.path.join(app.config["OUTPUT_FOLDER"], "clip.mp4")
        clip = video.subclip(start, end)
        clip.write_videofile(output_path)

        return "Berhasil! Cek folder outputs"

    return render_template("index.html")

if __name__ == "__main__":
    
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)