# YouTube Video Transcriber

This is a simple web application built with Flask that allows you to get transcripts for YouTube videos using their URL.

## Features

-   Enter a YouTube video URL and get its transcript.
-   Supports standard, shortened (youtu.be), and YouTube Music URLs.
-   Displays errors gracefully if transcripts are not available or if the URL is invalid.

## Project Structure

```
.
├── app.py               # Main Flask application
├── requirements.txt     # Python dependencies
├── static/
│   └── style.css        # CSS for styling
├── templates/
│   └── index.html       # HTML template for the main page
├── tests/
│   └── test_app.py      # Unit tests
└── README.md            # This file
```

## Setup and Installation

1.  **Clone the repository (if applicable):**
    ```bash
    # git clone <repository-url>
    # cd <repository-directory>
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    ```
    Activate the virtual environment:
    -   On Windows:
        ```bash
        venv\Scripts\activate
        ```
    -   On macOS and Linux:
        ```bash
        source venv/bin/activate
        ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

1.  **Ensure your virtual environment is activated.**

2.  **Run the Flask development server:**
    ```bash
    python app.py
    ```

3.  **Open your web browser** and go to:
    ```
    http://127.0.0.1:5000/
    ```

## Running Tests

1.  **Ensure your virtual environment is activated and dependencies are installed.**

2.  **Navigate to the project's root directory.**

3.  **Run the tests:**
    ```bash
    python -m unittest discover -s tests
    ```
    Alternatively, you can run a specific test file:
    ```bash
    python tests/test_app.py
    ```

## Dependencies

-   Flask
-   youtube-transcript-api
