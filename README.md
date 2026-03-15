# AI Reel Generator

Generate AI-powered video reels from images and text descriptions.

## Overview

AI Reel Generator is a Flask-based web application that automatically creates short video reels by combining user-uploaded images with AI-generated audio narration based on text descriptions. Perfect for content creators looking to quickly produce social media-ready videos.

## Features

- **Image Upload**: Upload multiple images (PNG, JPG, JPEG)
- **Text-to-Audio**: Convert text descriptions to natural-sounding audio narration
- **Video Generation**: Automatically create video reels from images and audio
- **Web Interface**: User-friendly Flask web application
- **Gallery**: Browse and view generated reels
- **UUID Tracking**: Each project gets a unique ID for easy management

## Project Structure

```
AI-Reel-Generator/
├── main.py                      # Flask application entry point
├── config.py                    # Configuration settings
├── generate_process.py          # Video generation logic
├── text_to_audio.py             # Text-to-speech conversion
├── ffmpeg_command.txt           # FFmpeg commands reference
├── sample_input_ffmpeg.txt      # Sample FFmpeg input format
├── templates/                   # HTML templates
│   ├── index.html              # Home page
│   ├── create.html             # Project creation page
│   └── gallery.html            # Reel gallery page
├── static/                      # Static files (CSS, JS, images)
│   └── reels/                  # Generated video output
└── user_uploads/               # User-uploaded files (organized by project ID)
```

## Requirements

- Python 3.7+
- Flask
- FFmpeg
- Text-to-speech library (gTTS or similar)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Son904511/AI-Reel-Generator.git
cd AI-Reel-Generator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Ensure FFmpeg is installed on your system:
   - **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Windows**: Download from https://ffmpeg.org/download.html

## Usage

1. Start the Flask application:
```bash
python main.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. **Create a Reel**:
   - Go to the "Create" page
   - Upload one or more images
   - Enter a text description for the narration
   - The app generates audio from your text and creates a video reel

4. **View Gallery**:
   - Navigate to the Gallery page to view all generated reels

## How It Works

1. **File Upload**: Images and descriptions are uploaded via the web form
2. **Project Organization**: Each submission gets a unique UUID and organized folder
3. **Text-to-Audio**: The description is converted to audio using text-to-speech
4. **Video Assembly**: FFmpeg combines images and audio into a video reel
5. **Output**: Final reel is saved to `static/reels/` for viewing

## API Routes

- `GET /` - Home page
- `GET/POST /create` - Create a new reel (displays form and processes uploads)
- `GET /gallery` - View all generated reels

## Configuration

Edit `config.py` to customize:
- Upload folder path
- Allowed file types
- Output settings
- Text-to-speech parameters

## File Uploads

Uploaded files are organized as follows:
```
user_uploads/
└── {project-uuid}/
    ├── image1.jpg
    ├── image2.png
    ├── desc.txt           # Project description
    └── input.txt          # FFmpeg concat demuxer format
```

## Contributing

Contributions are welcome! Please feel free to submit a pull request.

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or suggestions, please open an issue in the repository.