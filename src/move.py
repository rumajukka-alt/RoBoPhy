import numpy as np

class Mover:
    def __init__(self, frames=200, duration=10, speed=20):
        self.frames = frames
        self.duration = duration
        self.speed = speed
        self.dz_values = np.concatenate([
            np.linspace(-200, 200, frames),
            np.linspace(200, -200, frames)
        ])
        self.index = 0

    def next(self):
        dz = float(self.dz_values[self.index])
        direction = 1 if dz >= 0 else -1
        self.index = (self.index + 1) % len(self.dz_values)
        return dz, direction, self.speed
