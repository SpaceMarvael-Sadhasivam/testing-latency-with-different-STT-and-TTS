import queue
import sounddevice as sd


class MicStream:
    def __init__(self, samplerate, blocksize, device=None):
        self.samplerate = samplerate
        self.blocksize = blocksize
        self.device = device
        self.q = queue.Queue()

    def callback(self, indata, frames, time, status):
        if status:
            print("STATUS:", status)

        # DO NOT assume fixed frame sizes
        self.q.put(bytes(indata))

    def start(self):
        self.stream = sd.RawInputStream(
            samplerate=self.samplerate,
            blocksize=0,              # 🔥 CRITICAL FIX
            device=self.device,
            dtype="int16",
            channels=1,
            callback=self.callback,
        )
        self.stream.start()

    def read(self):
        return self.q.get()
