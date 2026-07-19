"""
Flask web server for AI-based Emotion Detector application.
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def detect_emotion():
    """
    Endpoint that takes statement input from query parameter,
    calls Watson NLP logic, and returns formatted responses.
    """
    text_to_analyse = request.args.get('textToAnalyze')

    # Check if input text is empty or blank
    if not text_to_analyse or not text_to_analyse.strip():
        return "Invalid text! Please try again!"

    # Call the emotion detection package
    response = emotion_detector(text_to_analyse)
    dominant_emotion = response['dominant_emotion']

    # Handle Watson API errors or blank inputs (status code 400 returns None values)
    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    # Format the success message
    response_msg = (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, 'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. The dominant emotion is {dominant_emotion}."
    )
    return response_msg


@app.route("/")
def render_index_page():
    """Serves the landing page HTML template."""
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
