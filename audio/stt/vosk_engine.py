import json
from vosk import Model, KaldiRecognizer


class VoskEngine:
    def __init__(self, model_path, sample_rate):
        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, sample_rate)

    def accept_audio(self, data):
        return self.recognizer.AcceptWaveform(data)

    def result(self):
        return json.loads(self.recognizer.Result()).get("text", "")

    def partial(self):
        return json.loads(self.recognizer.PartialResult()).get("partial", "")
