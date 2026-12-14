import numpy as np
import sounddevice as sd


class Recorder:
    def start(self):
        self.chunks = []
        self.stream = sd.InputStream(
            samplerate=16000, channels=1, dtype="float32",
            callback=lambda data, *_: self.chunks.append(data.copy()))
        self.stream.start()

    def stop(self):
        self.stream.stop()
        self.stream.close()
        if not self.chunks:
            return np.zeros(0, dtype="float32")
        return np.concatenate(self.chunks).flatten()
