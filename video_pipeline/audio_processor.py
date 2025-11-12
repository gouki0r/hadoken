import speech_recognition as sr
from moviepy import VideoFileClip
import os

def process_audio(video_path, audio_filename="temp_audio.wav"):
    """
    Extracts audio from video, transcribes it, and returns the text.
    """
    video = VideoFileClip(video_path)
    audio = video.audio
    audio.write_audiofile(audio_filename)

    r = sr.Recognizer()
    with sr.AudioFile(audio_filename) as source:
        audio_data = r.record(source)
        try:
            text = r.recognize_google(audio_data)
        except sr.UnknownValueError:
            text = "Could not understand audio"
        except sr.RequestError as e:
            text = f"Could not request results; {e}"

    os.remove(audio_filename)
    return text
