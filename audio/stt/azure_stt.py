import azure.cognitiveservices.speech as speechsdk


class AzureSTTEngine:
    def __init__(self, speech_key: str, service_region: str, language: str = "en-US"):
        if not speech_key or not service_region:
            raise ValueError("Azure Speech key and region are required")

        self.speech_config = speechsdk.SpeechConfig(
            subscription=speech_key,
            region=service_region
        )
        self.speech_config.speech_recognition_language = language

    # -----------------------------
    # FILE TRANSCRIPTION (WAV)
    # -----------------------------
    def transcribe_file(self, file_path: str) -> str:
        audio_config = speechsdk.audio.AudioConfig(filename=file_path)
        recognizer = speechsdk.SpeechRecognizer(
            speech_config=self.speech_config,
            audio_config=audio_config
        )

        result = recognizer.recognize_once()

        if result.reason == speechsdk.ResultReason.RecognizedSpeech:
            return result.text

        elif result.reason == speechsdk.ResultReason.NoMatch:
            print("❌ No speech could be recognized")
            return ""

        elif result.reason == speechsdk.ResultReason.Canceled:
            cancellation = result.cancellation_details
            print(f"❌ Recognition canceled: {cancellation.reason}")
            if cancellation.reason == speechsdk.CancellationReason.Error:
                print(f"Error details: {cancellation.error_details}")
            return ""

    # -----------------------------
    # REAL-TIME MICROPHONE STT
    # -----------------------------
    def recognize_from_mic(self):
        audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)
        recognizer = speechsdk.SpeechRecognizer(
            speech_config=self.speech_config,
            audio_config=audio_config
        )

        print("🎤 Speak into your microphone (Ctrl+C to stop)")

        def recognized(evt):
            if evt.result.reason == speechsdk.ResultReason.RecognizedSpeech:
                print(f"📝 {evt.result.text}")

        def canceled(evt):
            print(f"❌ Canceled: {evt.reason}")

        recognizer.recognized.connect(recognized)
        recognizer.canceled.connect(canceled)

        recognizer.start_continuous_recognition()

        try:
            while True:
                pass
        except KeyboardInterrupt:
            recognizer.stop_continuous_recognition()
            print("\n🛑 Stopped microphone recognition")
