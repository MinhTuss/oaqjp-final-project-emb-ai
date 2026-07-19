# Final Project - AI-based Emotion Detector

A server-side Flask web application that detects emotions from user-inputted text
utilizing the Watson NLP Emotion Predict library.

## Project Structure
- `EmotionDetection/`: Package containing the Watson NLP interface module.
  - `__init__.py`: Imports the emotion_detector function.
  - `emotion_detection.py`: Contains the `emotion_detector` function.
- `server.py`: Flask web controller serving the application.
- `templates/`: HTML user interface templates.
- `static/`: Styling and AJAX scripts.
- `test_emotion_detection.py`: Unit test suite.
