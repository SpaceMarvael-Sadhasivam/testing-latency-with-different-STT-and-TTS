import queue
import json
import time
import sounddevice as sd
import webrtcvad
from vosk import Model, KaldiRecognizer

from audio.tts.coqui_engine import CoquiTTSEngine

# ---------------- CONFIG ----------------

MODEL_PATH = r"D:\Intern\assembly\voice_assistant\models\vosk\vosk-model-small-en-us-0.15"

SAMPLE_RATE = 16000
FRAME_DURATION_MS = 30                 # Valid: 10 / 20 / 30
FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION_MS / 1000)
BYTES_PER_FRAME = FRAME_SIZE * 2       # int16 mono PCM

SILENCE_LIMIT = 1.0                    # Seconds of silence ending speech

# ----------------------------------------

audio_queue = queue.Queue()

def callback(indata, frames, time_info, status):
    if status:
        print("AUDIO STATUS:", status)

    audio_queue.put(bytes(indata))

def main():
    print("Assistant ready. Speak...")

    model = Model(MODEL_PATH)
    recognizer = KaldiRecognizer(model, SAMPLE_RATE)

    vad = webrtcvad.Vad(2)             # Balanced speech detection
    tts_engine = CoquiTTSEngine()

    stream = sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=FRAME_SIZE,
        dtype="int16",
        channels=1,
        callback=callback
    )

    stream.start()

    speech_active = False
    silence_start = None

    while True:
        frame = audio_queue.get()

        if len(frame) != BYTES_PER_FRAME:
            continue

        is_speech = vad.is_speech(frame, SAMPLE_RATE)

        # -------- IDLE STATE --------
        if not speech_active:
            if is_speech:
                speech_active = True
                silence_start = None
                recognizer.AcceptWaveform(frame)

            continue

        # -------- ACTIVE SPEECH --------
        if is_speech:
            silence_start = None
            recognizer.AcceptWaveform(frame)

        else:
            if silence_start is None:
                silence_start = time.time()

            elif time.time() - silence_start > SILENCE_LIMIT:
                result = json.loads(recognizer.FinalResult())
                text = result.get("text", "").strip()

                if text:
                    print("\nFINAL:", text, "\n")
                    tts_engine.speak(text)

                # 🔥 HARD RESET TO TRUE IDLE
                recognizer = KaldiRecognizer(model, SAMPLE_RATE)
                speech_active = False
                silence_start = None


if __name__ == "__main__":
    main()
