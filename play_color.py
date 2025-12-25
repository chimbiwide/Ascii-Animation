import pygame
import time
import glob
from typing import List
import sys
from pygame.mixer_music import play

def play_with_audio(
    frames_folder: str,
    audio_path: str,
    picture_path: str,
    fps: int = 10
):

    frame_files = sorted(glob.glob(f"{frames_folder}/ascii_*.txt"))
    frames = []
    for filepath in frame_files:
        with open(filepath, 'r') as f:
            frames.append(f.read())

    picture: str = ""
    with open(picture_path, 'r') as f:
        picture = f.read()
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

    sys.stdout.write("\033[?1049h")
    sys.stdout.flush()

    sys.stdout.write("\033[H" + picture)
    sys.stdout.flush()
    time.sleep(3)

    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

    try:
        pygame.mixer.music.play()

        start_time = time.perf_counter()

        for i, frame in enumerate(frames):
            output = "\033[H" + frame
            sys.stdout.write(output)
            sys.stdout.flush()

            target_time = start_time + (i + 1) * frame_duration
            current_time = time.perf_counter()
            sleep_time = target_time - current_time
            if sleep_time > 0:
                time.sleep(sleep_time)
    except KeyboardInterrupt:
        pygame.mixer.music.stop()
    finally:
        sys.stdout.write("\033[?25h")    # Show cursor
        sys.stdout.write("\033[?1049l")  # Exit alternate buffer
        sys.stdout.flush()
        pygame.mixer.quit()

if __name__ == "__main__":
    play_with_audio(
        frames_folder="./color_frames/",
        audio_path="./snowhalation.mp3",
        picture_path="./ascii_pics/ascii_00000.txt",
        fps=10
    )
