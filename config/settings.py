MODEL_PATH = "models/vosk/vosk-model-small-en-us-0.15"
SAMPLE_RATE = 16000          # Vosk models usually expect 16 kHz
BLOCK_SIZE = 8000            # Controls latency vs CPU load
DEVICE = None                # None = default microphone
