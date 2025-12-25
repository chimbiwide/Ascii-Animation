import cv2
import os
from pathlib import Path

def extract_frames(video_path:str, output_folder:str, target_fps:int=10) -> int:
    #Create output directory
    Path(output_folder).mkdir(parents=True,exist_ok=True)
    #Open the video file
    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        raise ValueError(f"Could not open video at {video_path}")

    og_fps = video.get(cv2.CAP_PROP_FPS)
    total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = total_frames / og_fps

    #Print the stats
    print("Video Stats")
    print(f"Original FPS: {og_fps:.2f}")
    print(f"Total Frames: {total_frames}")
    print(f"Duration: {duration:.2f} seconds")
    print(f"target FPS: {target_fps}")

    #Caculate the frame interval
    frame_interval = max(1, int(og_fps / target_fps))
    expected_frames = total_frames // frame_interval
    
    print(f"Frame Interval: {frame_interval}")
    print(f"Expected Number of Frames: {expected_frames}")

    frame_count = 0 #the current position in the video
    saved_count = 0 # number of frames saved

    while True:
        # Read the frame
        # Frame would be a numpy array of shape
        success, frame = video.read()

        if not success:
            break

        if frame_count % frame_interval == 0:
            filename = f"{output_folder}/frame_{saved_count:05d}.png"
            cv2.imwrite(filename, frame)
            saved_count += 1

            if saved_count % 50 == 0:
               progress = (frame_count / total_frames) * 100
               print(f"{progress:.1f}% ({saved_count} frames saved)")
        frame_count+=1

    video.release()
    print(f"saved {saved_count} frames to {output_folder}")
    return saved_count

def get_video_info(video_path:str) -> dict:
    """Used to get some info about the video without actually trying to extract it, test method"""
    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        raise ValueError(f"Could not open video: {video_path}")

    info = {
        "fps": video.get(cv2.CAP_PROP_FPS),
        "frame_count": int(video.get(cv2.CAP_PROP_FRAME_COUNT)),
        "width": int(video.get(cv2.CAP_PROP_FRAME_WIDTH)),
        "height": int(video.get(cv2.CAP_PROP_FRAME_HEIGHT)),
    }
    video.release()
    return info


if __name__ == "__main__":
    info = get_video_info("./SnowHalation.mp4")
    print(info)

    num_frames = extract_frames(
        video_path="./SnowHalation.mp4",
        output_folder="./frames",
        target_fps=10
    )
    print(f"Converted video to {num_frames}")
