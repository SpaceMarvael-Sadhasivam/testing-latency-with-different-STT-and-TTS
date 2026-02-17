from TTS.api import TTS
import sounddevice as sd


class CoquiTTSEngine:
    def __init__(self):
        self.tts = TTS(model_name="tts_models/en/vctk/vits", progress_bar=True)

    def speak(self, text):
        wav = self.tts.tts(text)
        sd.play(wav, samplerate=22050)
        sd.wait()
