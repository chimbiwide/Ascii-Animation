import os
import sys
import time
import glob
from typing import List, Optional

from numpy.__config__ import show

def clear_screen():
    #clear the screen, as the function name describes
    print("\033[2J", end="")

def move_cursor_home():
    #move the cursor to (1,1)
    print("\033[H", end="")

def hide_cursor():
    print("\033[?25l", end="")

def show_cursor():
    print("\033[?25h", end="")

#BOI just gottttttttttttaaaaaaa read all the frames into memory
# at least I dont have to malloc

def load_frames(frames_folder: str) -> List[str]:
    frame_files = sorted(glob.glob(f"{frames_folder}/ascii_*.txt"))

    if not frame_files:
        raise ValueError("Didn't find the files")

    frames = []
    for filepath in frame_files:
        with open(filepath, 'r') as f:
            frames.append(f.read())
    return frames

def play_animation(
        frames_folder: str,
        fps: int = 10,
        loop: bool = False
):
    frames = load_frames(frames_folder)
    #timing
    frame_duration = 1.0/fps

    print("Starting in 3 seconds")
    time.sleep(3)
    clear_screen()
    hide_cursor()

    try:
        while True:
            start_time = time.perf_counter()
            for i, frame in enumerate(frames):
                move_cursor_home()
                print(frame, end="", flush=True)
                
                #caculate the print time
                #We have to account for the print time, despite how small that time might be
                target_time = start_time + (i + 1) * frame_duration
                current_time = time.perf_counter()
                sleep_time = target_time - current_time
                if sleep_time > 0:
                    time.sleep(sleep_time)
            if not loop:
                break
    except KeyboardInterrupt:
        pass
    finally:
        show_cursor()

if __name__ == "__main__":
    play_animation(frames_folder="./ascii_frames/", fps=10, loop=False)
