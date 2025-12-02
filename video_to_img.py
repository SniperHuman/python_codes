import cv2

for i in range(6):
    video_path = f'ex{i}.mp4'
    cap = cv2.VideoCapture(video_path)

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    duration = frame_count / fps
    print(f"fps: {fps}")
    print(f"video lengths: {duration:.2f} 秒")

    interval_sec = 0.1  
    next_save_time = 0.0

    count = 0
    saved = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        current_time = count / fps  

        if current_time >= next_save_time:
            cv2.imwrite(f'nao/ex{i}_{saved}.png', frame)
            saved += 1
            next_save_time += interval_sec

        count += 1

    cap.release()
print(f"Saved {saved} frames.")
