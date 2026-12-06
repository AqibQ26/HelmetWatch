import cv2

# 1. Opening the video
capture = cv2.VideoCapture("inputHWsv.mp4")

# Get video properties (width, height, FPS) for saving
width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = capture.get(cv2.CAP_PROP_FPS) or 30.0  # Fallback to 30 if FPS isn't detected

# 2. Set up VideoWriter to save the output video
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter("outputHWsv.mp4", fourcc, fps, (width, height))

frame_num = 0

while capture.isOpened():
    ret, frame = capture.read()
    if not ret:
        break

    frame_num += 1
    # Calculate current timestamp in seconds
    time_sec = frame_num / fps

    # 3. Draw a rectangle (top-left to bottom-right coordinates, green color, thickness 3)
    cv2.rectangle(frame, (50, 50), (300, 300), (0, 255, 0), 3)

    # 4. Write frame number and time on each frame
    label = f"Frame: {frame_num} | Time: {time_sec:.2f}s"
    cv2.putText(frame, label, (50, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    # Write the modified frame to output video
    out.write(frame)

    # Optional: Preview the video while processing (press 'q' to stop early)
    cv2.imshow("Week 1 Output", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
capture.release()
out.release()
cv2.destroyAllWindows()
print("Succesfully made outputHWsv.mp4")
