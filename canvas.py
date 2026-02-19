from dataclasses import dataclass, field

import numpy as np
from numpy.ma import zeros
from PIL import Image


@dataclass
class Canvas:
    width: int
    height: int
    color: tuple
    data: np.ndarray = field(init=False, repr=False)

    def __post_init__(self):
        self.data = zeros((self.width, self.height, 3), dtype=np.uint8)
        self.data[:] = self.color

    def make(self):
        img = Image.fromarray(self.data, "RGB")
        img.save("canvas.png")
