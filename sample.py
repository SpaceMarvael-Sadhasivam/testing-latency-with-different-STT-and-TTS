import soundfile as sf
from scipy.signal import resample

INPUT_PATH = r"D:\Intern\assembly\voice_assistant\sample.wav"
OUTPUT_PATH = r"D:\Intern\assembly\voice_assistant\sample_16k.wav"
TARGET_SR = 16000

audio, sr = sf.read(INPUT_PATH)

print("\nOriginal Sample Rate:", sr)

if len(audio.shape) > 1:
    print("Stereo detected → converting to mono")
    audio = audio.mean(axis=1)

num_samples = int(len(audio) * TARGET_SR / sr)
resampled_audio = resample(audio, num_samples)

sf.write(OUTPUT_PATH, resampled_audio, TARGET_SR, subtype='PCM_16')

print("Resampled file written to:", OUTPUT_PATH)
