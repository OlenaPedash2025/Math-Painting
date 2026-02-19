from dataclasses import dataclass


@dataclass
class Square:
    x: int
    y: int
    side: int
    color: tuple

    def draw(self, canvas):
        canvas.data[self.y : self.y + self.side, self.x : self.x + self.side] = (
            self.color
        )
