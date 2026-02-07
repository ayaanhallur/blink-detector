from pylsl import StreamInlet, resolve_byprop
import numpy as np

streams = resolve_byprop('type', 'EEG', timeout = 5)
inlet = StreamInlet(streams[0])
print("connected")

window_size = 200
buffer = np.zeros(window_size)

def read_data():
    global buffer

    samples, timestamps = inlet.pull_chunk()

    if samples:
        new_data = [sample[1] for sample in samples]

        for value in new_data:
            buffer = np.roll(buffer, -1)
            buffer[-1] = value

    return buffer
