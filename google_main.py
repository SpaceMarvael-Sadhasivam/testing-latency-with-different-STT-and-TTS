from audio.tts.google_tts import GoogleTTSEngine
import time


def main():
    tts = GoogleTTSEngine()

    text = "This is a Google text to speech latency and quality test."

    print("Starting synthesis...")
    start = time.time()

    tts.speak(text)

    end = time.time()

    print("Completed.")
    print("Total time:", round(end - start, 3), "seconds")


if __name__ == "__main__":
    main()
