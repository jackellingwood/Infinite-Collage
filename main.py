from io import BytesIO
from PIL import Image, UnidentifiedImageError
from random import normalvariate
from requests import get

START_SIZE = 2000
END_SIZE = 5
SIZE_DIVISOR = 1.05
POSITION_SIGMA_COEFF = 2

def get_square_image(size: int):
    print(size)
    while True:
        try:
            return Image.open(BytesIO(get(f"https://picsum.photos/{size}").content)).convert("RGBA") # get image from bytes, ensure transparency for later rotations
        except UnidentifiedImageError:
            continue

def main():
    size = START_SIZE
    background = get_square_image(START_SIZE)

    while size > END_SIZE:
        size = int(size / SIZE_DIVISOR) # decrease size
        foreground = get_square_image(size).rotate(normalvariate(0, 10), expand=True)
        # position = (
        #     randint(-foreground.size[0] // 4, START_SIZE + foreground.size[0] // 4), 
        #     randint(-foreground.size[1] // 4, START_SIZE + foreground.size[1] // 4)
        # )

        # get position using normal distribution
        position = (
            int(normalvariate(START_SIZE // 2 - foreground.size[0] // 2, START_SIZE // POSITION_SIGMA_COEFF)),
            int(normalvariate(START_SIZE // 2 - foreground.size[1] // 2, START_SIZE // POSITION_SIGMA_COEFF))
        )
        background.paste(foreground, position, foreground)

    background.save("collage.png")

if __name__ == "__main__":
    main()