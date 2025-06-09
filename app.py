from flask import Flask, render_template, request
from youtube_transcript_api import YouTubeTranscriptApi, NoTranscriptFound, TranscriptsDisabled, VideoUnavailable

app = Flask(__name__)

def extract_video_id(url):
    # Standard YouTube URLs: https://www.youtube.com/watch?v=VIDEO_ID
    # Shortened YouTube URLs: https://youtu.be/VIDEO_ID
    # YouTube Music URLs: https://music.youtube.com/watch?v=VIDEO_ID
    if 'youtube.com/watch?v=' in url:
        return url.split('v=')[-1].split('&')[0]
    elif 'youtu.be/' in url:
        return url.split('/')[-1].split('?')[0]
    elif 'music.youtube.com/watch?v=' in url:
        return url.split('v=')[-1].split('&')[0]
    return None

@app.route('/', methods=['GET', 'POST'])
def index():
    transcript_data = None
    error_message = None
    if request.method == 'POST':
        video_url = request.form.get('video_url')
        if not video_url:
            error_message = "Video URL cannot be empty."
        else:
            video_id = extract_video_id(video_url)
            if not video_id:
                error_message = "Invalid YouTube URL format. Please use a valid YouTube video URL."
            else:
                try:
                    transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
                    transcript_data = transcript_list
                except NoTranscriptFound:
                    error_message = "No transcript found for this video. It might be disabled or not available in English."
                except TranscriptsDisabled:
                    error_message = "Transcripts are disabled for this video."
                except VideoUnavailable:
                     error_message = "The video is unavailable. It may have been deleted or set to private."
                except Exception as e:
                    app.logger.error(f"An unexpected error occurred: {e}")
                    error_message = "An unexpected error occurred while fetching the transcript. Please check the video URL and try again."

    return render_template('index.html', transcript=transcript_data, error=error_message)

if __name__ == '__main__':
    app.run(debug=True)
