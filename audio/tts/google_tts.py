from gtts import gTTS
import os
import uuid
import playsound


class GoogleTTSEngine:
    def speak(self, text):
        filename = f"tts_{uuid.uuid4().hex}.mp3"

        try:
            tts = gTTS(text=text, lang="en")
            tts.save(filename)

            playsound.playsound(filename)

        finally:
            if os.path.exists(filename):
                os.remove(filename)
