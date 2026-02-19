from canvas import Canvas
from square import Square


def run():
    try:
        canvas_width = int(input("Enter canvas width: "))
        canvas_height = int(input("Enter canvas height: "))
        canvas_color = tuple(
            map(int, input("Enter canvas color (R, G, B): ").split(","))
        )

        canvas = Canvas(canvas_width, canvas_height, canvas_color)
        num_squares = int(input("Enter number of squares to draw: "))
        for i in range(num_squares):
            print(f"Square {i + 1}:")
            x = int(input("  Enter x coordinate: "))
            y = int(input("  Enter y coordinate: "))
            side = int(input("  Enter side length: "))
            color = tuple(map(int, input("  Enter color (R, G, B): ").split(",")))
            square = Square(x, y, side, color)
            square.draw(canvas)
        canvas.make()
    except ValueError:
        print("Invalid input. Please enter numeric values for dimensions and colors.")


if __name__ == "__main__":
    run()
