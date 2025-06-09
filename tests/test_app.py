import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the parent directory to the Python path to allow `app` import
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app, extract_video_id
from youtube_transcript_api import YouTubeTranscriptApi, NoTranscriptFound, TranscriptsDisabled, VideoUnavailable

class AppTestCase(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_extract_video_id_standard(self):
        self.assertEqual(extract_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ"), "dQw4w9WgXcQ")

    def test_extract_video_id_shortened(self):
        self.assertEqual(extract_video_id("https://youtu.be/dQw4w9WgXcQ"), "dQw4w9WgXcQ")

    def test_extract_video_id_music(self):
        self.assertEqual(extract_video_id("https://music.youtube.com/watch?v=dQw4w9WgXcQ&list=RDAMVMdQw4w9WgXcQ"), "dQw4w9WgXcQ")

    def test_extract_video_id_with_params(self):
        self.assertEqual(extract_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=10s"), "dQw4w9WgXcQ")

    def test_extract_video_id_invalid(self):
        self.assertIsNone(extract_video_id("https://www.example.com/watch?v=dQw4w9WgXcQ"))
        self.assertIsNone(extract_video_id("https://www.youtube.com/nothing"))
        self.assertIsNone(extract_video_id("justsometext"))


    def test_index_get(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"YouTube Video Transcriber", response.data)

    @patch('app.YouTubeTranscriptApi.get_transcript')
    def test_index_post_success(self, mock_get_transcript):
        mock_get_transcript.return_value = [{'text': 'Hello world'}]
        response = self.app.post('/', data={'video_url': 'https://www.youtube.com/watch?v=test_video_id'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Transcript:", response.data)
        self.assertIn(b"Hello world", response.data)
        mock_get_transcript.assert_called_once_with("test_video_id")

    def test_index_post_empty_url(self):
        response = self.app.post('/', data={'video_url': ''})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Error: Video URL cannot be empty.", response.data)

    def test_index_post_invalid_url_format(self):
        response = self.app.post('/', data={'video_url': 'not_a_valid_url'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Error: Invalid YouTube URL format.", response.data)

    @patch('app.YouTubeTranscriptApi.get_transcript')
    def test_index_post_no_transcript_found(self, mock_get_transcript):
        # Adjusting the exception instantiation based on the likely signature
        # def __init__(self, video_id, requested_language_codes, transcript_data):
        mock_get_transcript.side_effect = NoTranscriptFound("test_video_id", ['en'], {})
        response = self.app.post('/', data={'video_url': 'https://www.youtube.com/watch?v=test_video_id'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Error: No transcript found for this video.", response.data)

    @patch('app.YouTubeTranscriptApi.get_transcript')
    def test_index_post_transcripts_disabled(self, mock_get_transcript):
        # TranscriptsDisabled likely has a similar signature to other exceptions from the lib
        mock_get_transcript.side_effect = TranscriptsDisabled("test_video_id")
        response = self.app.post('/', data={'video_url': 'https://www.youtube.com/watch?v=test_video_id'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Error: Transcripts are disabled for this video.", response.data)

    @patch('app.YouTubeTranscriptApi.get_transcript')
    def test_index_post_video_unavailable(self, mock_get_transcript):
        # VideoUnavailable likely has a similar signature
        mock_get_transcript.side_effect = VideoUnavailable("test_video_id")
        response = self.app.post('/', data={'video_url': 'https://www.youtube.com/watch?v=test_video_id'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Error: The video is unavailable.", response.data)


    @patch('app.YouTubeTranscriptApi.get_transcript')
    def test_index_post_generic_exception(self, mock_get_transcript):
        mock_get_transcript.side_effect = Exception("Some generic error")
        response = self.app.post('/', data={'video_url': 'https://www.youtube.com/watch?v=test_video_id'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Error: An unexpected error occurred while fetching the transcript.", response.data)

if __name__ == '__main__':
    unittest.main()
