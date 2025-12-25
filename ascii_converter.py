from PIL import Image
import numpy as np
from pathlib import Path
import glob

#3 different ASCII character ramps

ASCII_CHARS_SIMPLE = "@%#*+=-:. " 
ASCII_CHARS_DETAILED = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
ASCII_CHARS_BLOCKS = "█▓▒░ "

def image_to_ascii(
    image_path:str,
    width: int = 190, # I NEED THE FULL SCREEN EXPERIENCE
    char_ramp: str = ASCII_CHARS_SIMPLE,
    aspect_correction: float=0.55
) -> str:
    img = Image.open(image_path)

    #caculate the target dimensions
    original_aspect = img.height / img.width

    #Target height
    #In most terminal, the height of a charaters is usually longer than the width
    height = int(width * original_aspect * aspect_correction)

    #resize the image
    img = img.resize((width, height), Image.Resampling.LANCZOS)

    #Convert to grayscale for ASCII
    img = img.convert("L")

    #then we need to convert them to a numpy array for fast processing
    pixels = np.array(img)

    #map the pixels to character indices
    num_chars = len(char_ramp)

    char_indices = (pixels / 255 * (num_chars - 1)).astype(int)

    #BUILD THE ASCII STRING
    #YEEEEEEEEEEEEEEEEESSSSSSSSSSSSSSSSSSS
    ascii_lines = []
    for row in char_indices:
        #Convert each index to the corrersponding character
        line = "".join(char_ramp[idx] for idx in row)
        ascii_lines.append(line)
    return "\n".join(ascii_lines)

def convert_all_frames(
    input_folder: str,
    output_folder: str,
    width: int = 190, #This value changes for each terminal
    char_ramp: str = ASCII_CHARS_SIMPLE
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
        ascii_art = image_to_ascii(image_path, width, char_ramp)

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
    #test one image
    #ascii_art = image_to_ascii("./frames/frame_00800.png")
    #print(ascii_art)
    num_converted = convert_all_frames(
        input_folder="./frames/",
        output_folder="./ascii_frames",
    )
