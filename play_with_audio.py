import pygame
import time
import glob
from typing import List

from pygame.mixer_music import play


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

def play_with_audio(
    frames_folder: str,
    audio_path: str,
    fps: int = 10
):

    frame_files = sorted(glob.glob(f"{frames_folder}/ascii_*.txt"))

    frames = []
    for filepath in frame_files:
        with open(filepath, 'r') as f:
            frames.append(f.read())

    #pygame mixer
    pygame.mixer.init(
        frequency=44100,
        size=-16,
        channels=2,
        buffer=512
    )
    pygame.mixer.music.load(audio_path)

    #again, caculate the timing
    frame_duration = 1.0 / fps
    total_duration = len(frames) * frame_duration

    print("Playing in 3 seconds")
    time.sleep(3)

    clear_screen()
    hide_cursor()

    try:
        pygame.mixer.music.play()

        start_time = time.perf_counter()

        for i, frame in enumerate(frames):
            move_cursor_home()
            print(frame, end="", flush=True)

            target_time = start_time + (i + 1) * frame_duration
            current_time = time.perf_counter()
            sleep_time = target_time - current_time
            if sleep_time > 0:
                time.sleep(sleep_time)
    except KeyboardInterrupt:
        pygame.mixer.music.stop()
    finally:
        show_cursor()
        pygame.mixer.quit()

if __name__ == "__main__":
    play_with_audio(
        frames_folder="./ascii_frames/",
        audio_path="./snowhalation.mp3",
        fps=10
    )
