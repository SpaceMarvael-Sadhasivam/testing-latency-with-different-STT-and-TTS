import audioop
import time


class EnergyVAD:
    def __init__(self, threshold=500, silence_duration=1.0):
        """
        threshold: sensitivity (lower = more sensitive)
        silence_duration: seconds before we decide speech ended
        """
        self.threshold = threshold
        self.silence_duration = silence_duration
        self.last_speech_time = time.time()
        self.speaking = False

    def is_speech(self, audio_bytes):
        energy = audioop.rms(audio_bytes, 2)  # 16-bit audio → width=2

        if energy > self.threshold:
            self.last_speech_time = time.time()
            self.speaking = True
            return True

        return False

    def silence_exceeded(self):
        return (time.time() - self.last_speech_time) > self.silence_duration
