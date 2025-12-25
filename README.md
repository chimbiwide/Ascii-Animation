# Ascii-Animation

This is something I made quickly in 3 hours because I want to make a Ascii version of Snow Halation

Hence why all the files are ran with file names resembling snow halation.

---

### How to use them

1. First prepare a video (.mp4) for example, then run `frame_extractor.py`, which will create a folder containing the frames in the video in the target fps.

2. Run either `ascii_converter.py` or `color_ascii.py`. The first creates the black and white version (typical ascii art), the second creates the colored version using ANSI color code

3. After you have a folder of converted txt files, you can use either of the three player files.
    
    - `player.py`: plays the black and white ascii animation -- no audio
    - `play_with_audio.py`: play the black and white ascii animation with audio using pygame mixer
    - `play_color.py`: play the colored version with audio. It will also open an alternate buffer.
