from flask import Flask, render_template, request
import openai
import os
import requests

app = Flask(__name__)

openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route("/", methods=["GET", "POST"])
def home():
    ai_response = None
    image_url = None
    video_url = None

    if request.method == "POST":
        user_prompt = request.form["prompt"]
        action = request.form["action"]

        if action == "text":
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": user_prompt}]
            )
            ai_response = response.choices[0].message["content"]

        elif action == "image":
            image = openai.images.generate(
                model="gpt-image-1",
                prompt=user_prompt,
                size="512x512"
            )
            image_url = image.data[0].url

        elif action == "video":
            video_url = "https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4"

    return render_template("index.html", ai_response=ai_response, image_url=image_url, video_url=video_url)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
