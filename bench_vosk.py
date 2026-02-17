import wave
import time
import json
import statistics
from vosk import Model, KaldiRecognizer

MODEL_PATH = r"D:\Intern\assembly\voice_assistant\models\vosk\vosk-model-small-en-us-0.15"
AUDIO_PATH = r"D:\Intern\assembly\voice_assistant\sample_16k.wav"
SAMPLE_RATE = 16000

CHUNK_SIZE = 4000
NUM_RUNS = 20   # Increase for more stable percentiles


def validate_wav(wf):
    if wf.getnchannels() != 1:
        raise ValueError("Audio must be mono")

    if wf.getsampwidth() != 2:
        raise ValueError("Audio must be 16-bit PCM")

    if wf.getframerate() != SAMPLE_RATE:
        raise ValueError(f"Sample rate must be {SAMPLE_RATE}")


def run_inference(model):
    recognizer = KaldiRecognizer(model, SAMPLE_RATE)

    with wave.open(AUDIO_PATH, "rb") as wf:
        validate_wav(wf)

        start_time = time.perf_counter()

        while True:
            data = wf.readframes(CHUNK_SIZE)
            if len(data) == 0:
                break

            recognizer.AcceptWaveform(data)

        json.loads(recognizer.FinalResult())

        elapsed = time.perf_counter() - start_time

    return elapsed


def percentile(data, p):
    k = (len(data) - 1) * (p / 100)
    f = int(k)
    c = min(f + 1, len(data) - 1)

    if f == c:
        return sorted(data)[f]

    d0 = sorted(data)[f] * (c - k)
    d1 = sorted(data)[c] * (k - f)
    return d0 + d1


def benchmark():
    print("\nLoading model...")

    model = Model(MODEL_PATH)

    latencies = []

    print(f"\nRunning benchmark ({NUM_RUNS} runs)...\n")

    for i in range(NUM_RUNS):
        t = run_inference(model)
        latencies.append(t)
        print(f"Run {i+1:02d}: {t:.4f} sec")

    mean_latency = statistics.mean(latencies)
    min_latency = min(latencies)
    max_latency = max(latencies)
    p50 = percentile(latencies, 50)
    p95 = percentile(latencies, 95)

    print("\n----------------------------------")
    print("STT (Vosk small-en-us)")
    print("----------------------------------")
    print(f"Mean : {mean_latency:.3f} sec")
    print(f"Min  : {min_latency:.3f} sec")
    print(f"Max  : {max_latency:.3f} sec")
    print(f"P50  : {p50:.3f} sec")
    print(f"P95  : {p95:.3f} sec")


if __name__ == "__main__":
    benchmark()
