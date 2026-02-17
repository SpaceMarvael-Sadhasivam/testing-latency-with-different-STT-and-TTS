from audio.stt.azure_stt import AzureSTTEngine

AZURE_SPEECH_KEY = "YOUR_KEY"
AZURE_REGION = "YOUR_REGION"  # e.g. "eastus"

engine = AzureSTTEngine(
    speech_key=AZURE_SPEECH_KEY,
    service_region=AZURE_REGION,
    language="en-US"
)

# ---- File test ----
text = engine.transcribe_file("sample_16k.wav")
print("FINAL:", text)

# ---- Mic test ----
# engine.recognize_from_mic()
