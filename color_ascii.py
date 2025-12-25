from PIL import Image
from pathlib import Path
import glob
import numpy as np

ASCII_CHARS = "@%#*+=-:. "

def rgb_to_ansi256(r: int, g: int, b: int) -> int:
    if r == g == b:
        if r < 8:
            return 16 # BLACK
        if r > 248:
            return 231 #white
        return int((r-8) / 247 * 24) + 232
    
    def to_cube(value):
        # the 6 levels
        levels = [0, 95, 135, 175, 215, 255]
        for i, level in enumerate(levels):
            if value < level + 20:
                return i
        return 5
    
    r_idx = to_cube(r)
    g_idx = to_cube(g)
    b_idx = to_cube(b)

    return 16 + (36 * r_idx) + (6 * g_idx) + b_idx

def image_to_colored_ascii(
        image_path: str,
        width: int = 190,
        aspect_correction: float = 0.55
) -> str:
    img = Image.open(image_path)

    #caculate dimensions 
    aspect_ratio = img.height / img.width
    height = int(width *aspect_ratio * aspect_correction)

    img = img.resize((width, height), Image.Resampling.LANCZOS)

    rgb_img = img.convert("RGB")
    gray_img = img.convert("L")

    rgb_pixels = np.array(rgb_img)
    gray_pixels = np.array(gray_img)

    num_chars = len(ASCII_CHARS)
    lines = []

    for y in range(height):
        line = ""
        for x in range(width):
            r,g,b = rgb_pixels[y,x]

            gray = gray_pixels[y,x]
            char_idx = int(gray / 255 * (num_chars - 1))
            char = ASCII_CHARS[char_idx]

            color_code = rgb_to_ansi256(r,g,b)
            line += f"\033[38;5;{color_code}m{char}"
        line += "\033[0m"
        lines.append(line)
    return "\n".join(lines)


def convert_all_frames(
    input_folder: str,
    output_folder: str,
    width: int = 190, #This value changes for each terminal
    char_ramp: str = ASCII_CHARS
) -> int:
    #Create the output directory
    Path(output_folder).mkdir(parents=True, exist_ok=True)

    #Find the image files and sort them by name
    image_pattern = ["*.png", "*.jpg", "*.jpeg"]
    image_files = []
    for pattern in image_pattern:
        image_files.extend(glob.glob(f"{input_folder}/{pattern}"))
    image_files.sort()

    if not image_files:
        raise ValueError(f"No image files found")

    for i, image_path in enumerate(image_files):
        #CONVERT TO ASCIIIIIIIIIIIIIIIIIIIIIIIIIIII
        ascii_art = image_to_colored_ascii(image_path, width)

        #Saved as a text file
        output_path = f"{output_folder}/ascii_{i:05d}.txt"
        with open(output_path, 'w') as f:
            f.write(ascii_art)
        
        if (i+1) % 100 == 0:
            progress = ((i + 1) / len(image_files)) * 100
            print(f"{progress:.1f}% ({i+1}/{len(image_files)})")

    print("Conversion complete")
    return len(image_files)


if __name__ == "__main__":
    convert_all_frames(
        input_folder="./pictures/",
        output_folder="./ascii_pics"
    )
