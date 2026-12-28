from pathlib import Path
from openai import OpenAI
from gtts import gTTS
import re
from dotenv import load_dotenv
import os

class TextToSpeech:
    def __init__(self):
        """Initialize the TTS generator with OpenAI client"""
        load_dotenv()
        key = os.getenv('OPENAI_API_KEY')
        self.client = OpenAI(api_key=key) if key else None  # without a key, Google's free voice reads
        self.output_dir = Path(__file__).parent / "output"
        self.output_dir.mkdir(exist_ok=True)  # Create output directory if it doesn't exist

    def generate_speech(self, text, filename="speech.mp3", voice="onyx"):
        """
        Generate speech from text
        
        Args:
            text (str): Text to convert to speech
            filename (str): Output filename (default: speech.mp3)
            voice (str): Voice to use (default: onyx)
            
        Returns:
            Path: Path to the generated audio file
        """
        try:
            speech_file_path = self.output_dir / filename
            
            if self.client is None:
                urdu = re.search(r'[\u0600-\u06FF]', text)
                gTTS(text, lang='ur' if urdu else 'en').save(str(speech_file_path))
                return speech_file_path

            # Make the API call to generate the TTS audio
            response = self.client.audio.speech.create(
                model="tts-1",
                voice=voice,
                input=text,
                speed=0.9
            )

            # Write the binary audio content to the file
            with open(speech_file_path, "wb") as f:
                f.write(response.content)
            
            return speech_file_path

        except Exception as e:
            raise Exception(f"Failed to generate speech: {str(e)}")