import cv2

# 1. Sample video open karein
cap = cv2.VideoCapture("week1/sample.mp4")

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0

# 2. Output video save karne ke liye setup
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter("week1/output.mp4", fourcc, fps, (width, height))

frame_num = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_num += 1
    timestamp = frame_num / fps

    # 3. Frame par rectangle draw karein
    cv2.rectangle(frame, (50, 50), (300, 250), (0, 255, 0), 3)

    # 4. Frame number aur timestamp likhein
    text = f"Frame: {frame_num} | Time: {timestamp:.2f}s"
    cv2.putText(frame, text, (50, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

    out.write(frame)

cap.release()
out.release()
print("Done! output.mp4 save ho gaya hai.")