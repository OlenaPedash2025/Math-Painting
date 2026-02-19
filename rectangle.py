from dataclasses import dataclass


@dataclass
class Rectangle:
    x: int
    y: int
    width: int
    height: int
    color: tuple

    def draw(self, canvas):
        canvas.data[self.y : self.y + self.height, self.x : self.x + self.width] = (
            self.color
        )
