import cv2 as cv
'''
Since I have used relative path for both the files kindly take care of that.
cd HelmetWatch/Week1_submissions/Mridul_260644_Week1
python script.py'''
video_path = "dog.mp4"
output_path = "edited_dog.mp4"

capture = cv.VideoCapture(video_path)

width = int(capture.get(3))
height = int(capture.get(4))
fps = int(capture.get(5))

fourcc = cv.VideoWriter_fourcc(*"mp4v")
out = cv.VideoWriter(output_path, fourcc, fps, (width, height))

while True:
    ret , frame = capture.read()

    if not ret:
        break
    if cv.waitKey(20) & 0XFF==ord('d'):
        break
    else:
        cv.rectangle(frame, (10,10), (1270,710), thickness=2, color=(0,255,0))
        cv.putText(frame, 
                   f"Time = {int(capture.get(0))}ms\nFrame = {int(capture.get(1))}", 
                (20,650), fontFace=cv.FONT_HERSHEY_TRIPLEX, fontScale=1.0, 
                color=(255,0,0), thickness=2)
        cv.imshow("Video", frame)
        out.write(frame)

capture.release()
out.release()
cv.destroyAllWindows()
