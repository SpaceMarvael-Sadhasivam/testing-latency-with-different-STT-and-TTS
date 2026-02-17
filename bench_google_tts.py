import time
import statistics
import uuid
import os
from gtts import gTTS


NUM_RUNS = 20
TEXT = "This is a Google text to speech latency benchmark."

LANG = "en"


def synthesize():
    filename = f"bench_{uuid.uuid4().hex}.mp3"

    start = time.perf_counter()

    tts = gTTS(text=TEXT, lang=LANG)
    tts.save(filename)

    elapsed = time.perf_counter() - start

    if os.path.exists(filename):
        os.remove(filename)

    return elapsed


def percentile(data, p):
    data = sorted(data)
    k = (len(data) - 1) * (p / 100)
    f = int(k)
    c = min(f + 1, len(data) - 1)

    if f == c:
        return data[f]

    return data[f] + (data[c] - data[f]) * (k - f)


def benchmark():
    print(f"\nRunning Google TTS benchmark ({NUM_RUNS} runs)...\n")

    latencies = []

    for i in range(NUM_RUNS):
        t = synthesize()
        latencies.append(t)
        print(f"Run {i+1:02d}: {t:.4f} sec")

    mean_latency = statistics.mean(latencies)
    min_latency = min(latencies)
    max_latency = max(latencies)
    p50 = percentile(latencies, 50)
    p95 = percentile(latencies, 95)

    print("\n----------------------------------")
    print("TTS (Google gTTS)")
    print("----------------------------------")
    print(f"Mean : {mean_latency:.3f} sec")
    print(f"Min  : {min_latency:.3f} sec")
    print(f"Max  : {max_latency:.3f} sec")
    print(f"P50  : {p50:.3f} sec")
    print(f"P95  : {p95:.3f} sec")


if __name__ == "__main__":
    benchmark()
