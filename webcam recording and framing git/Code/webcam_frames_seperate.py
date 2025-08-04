import cv2
import time
import os
import platform

def check_webcam():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return False
    else:
        print("Webcam accessed successfully!")
        ret, frame = cap.read()
        if ret:
            cv2.imshow('Webcam Test Frame' , frame)
            cv2.waitKey(2000)
        cap.release()
        cv2.destroyAllWindows()
        return True

def record_video(output_file = 'input_video.avi', duration = 10, fps = 20, resolution = (640,480)):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam for recording")
        return False

    width, height = resolution

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter(output_file, fourcc, fps, (width, height))

    frame_count = 0
    start_time = time.time()

    print("Recording started...")
    while(time.time() - start_time) < duration:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break  
        out.write(frame)
        frame_count += 1

    print(f"Recording finished. Total frames: {frame_count}")
    cap.release()
    out.release()
    return True

def save_frames_from_video(video_path='input_video.avi', frames_dir = 'frames'):
    if not os.path.exists(frames_dir):
        os.makedirs(frames_dir)

    cap = cv2.VideoCapture(video_path)
    index = 0

    print("Saving frames from video...")
    while True:
        ret, frame = cap.read()
        if not ret:
            break 
        filename = os.path.join(frames_dir, f'frame_{index:04d}.jpg')
        cv2.imwrite(filename, frame)
        index +=1

    cap.release()
    print(f"Saved {index} frames to '{frames_dir}/'")

def increase_brightness(frame, factor = 1.3):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    hsv[:, :,2] = cv2.multiply(hsv[:,:,2], factor)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

def create_video_from_frames(frames_dir='frames', output_file='output_video.avi', fps=20, brighten = False):
    images = sorted([img for img in os.listdir(frames_dir) if img.endswith(".jpg")])
    if not images:
        print("No frames found in directory!")
        return False

    first_frame = cv2.imread(os.path.join(frames_dir, images[0]))
    height, width, _ = first_frame.shape

    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter(output_file, fourcc, fps, (width, height))

    print("Creating video from frames...")
    for img_name in images:
        frame = cv2.imread(os.path.join(frames_dir, img_name))
        if brighten:
            frame = increase_brightness(frame)
        out.write(frame)

    out.release()
    print(f"Video saved as '{outpuut_file}'")
    return True

def play_video(file_path):
    print(f"Playing video: {file_path}")
    if platform.system() == "Windows":
        os.startfile(file_path)
    elif platform.system() == "Darwin":
        os.system(f"open '{file_path}'")
    else:
        os.system(f"xdg-open '{file_path}'")

def main():
    if check_webcam():
        if record_video():
            save_frames_from_video()
            create_video_from_frames(brighten=True)
            play_video('output_video.avi')

if __name__ == "__main__":
    main()     
