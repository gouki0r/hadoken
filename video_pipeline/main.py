import os
from frame_extractor import extract_frames_in_memory
from audio_processor import process_audio
from sentiment_analyzer import analyze_sentiment
from object_detector import detect_objects

def analyze_results(detected_objects, sentiment):
    """
    Analyzes the results to determine if there is a policy violation.
    """
    # Define a simple policy: a person detected with high confidence
    # and a negative sentiment score in the audio.
    for obj in detected_objects:
        if obj["label"] == "person" and obj["confidence"] > 0.8:
            if sentiment["neg"] > 0.5:
                return "Policy violation detected: Person with negative sentiment."
    return "No policy violation detected."

def main(video_path):
    print(f"Processing video: {video_path}")

    # Object detection on frames in memory
    all_detected_objects = []
    for frame in extract_frames_in_memory(video_path):
        detected_objects = detect_objects(frame)
        all_detected_objects.extend(detected_objects)
    print(f"Detected {len(all_detected_objects)} objects in total.")

    # Audio transcription
    transcribed_text = process_audio(video_path)
    print(f"Transcribed text: {transcribed_text}")

    # Sentiment analysis
    sentiment = analyze_sentiment(transcribed_text)
    print(f"Sentiment analysis: {sentiment}")

    # Analysis
    analysis_result = analyze_results(all_detected_objects, sentiment)
    print(analysis_result)


if __name__ == "__main__":
    # Create a dummy video file for testing
    os.system("ffmpeg -y -f lavfi -i testsrc=duration=5:size=1280x720:rate=30 -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=44100 -t 5 dummy_video.mp4")
    video_to_process = "dummy_video.mp4"
    if os.path.exists(video_to_process):
        main(video_to_process)
    else:
        print(f"Error: Video file not found at {video_to_process}")
