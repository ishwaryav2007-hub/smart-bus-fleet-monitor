from ultralytics import YOLO
import cv2
import easyocr
import sqlite3
from datetime import datetime
import time

print("Loading OCR...")
reader = easyocr.Reader(['en'], gpu=False)
print("OCR Loaded!")

print("Loading YOLO...")
model = YOLO("runs/detect/train-3/weights/best.pt")

print("YOLO Loaded!")


cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera")
    exit()

print("Real-Time Camera Started")
print("Press ESC to exit")

last_seen = {}

while True:

    ret, frame = cap.read()

    if not ret:
        break

    detections = model(frame, conf=0.3)

    print("Objects:", len(detections[0].boxes))

    for r in detections:

     for box in r.boxes.xyxy:
        print("Plate Found")


        x1, y1, x2, y2 = map(
            int,
            box
        )
        cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0,255,0),
                4
            )

        cv2.putText(
                frame,
                "PLATE",
                (x1, y1-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

        plate = frame[
            y1:y2,
            x1:x2
        ]
        cv2.imshow("Plate", plate)

        results = reader.readtext(
            plate
        )
        for result in results:

         raw_text = result[1].replace(" ", "").upper()
         print("OCR:", raw_text)

         bus_no = raw_text

         if len(bus_no) >= 10:

            bus_no = (
                bus_no[:2] +
                bus_no[2:4]
                .replace("O", "0")
                .replace("I", "1")
                .replace("B", "8")
                .replace("S", "5")
                .replace("Z", "2")
                .replace("L", "1")
                .replace("T", "7")
                .replace("Q", "0")
                .replace("D", "0")
                +
                bus_no[4:6]
                +
                bus_no[6:]
                .replace("O", "0")
                .replace("I", "1")
                .replace("B", "8")
                .replace("S", "5")
                .replace("Z", "2")
                .replace("L", "1")
                .replace("T", "7")
                .replace("Q", "0")
                .replace("D", "0")
            )
            print("Corrected:", bus_no)

            current = time.time()

            if (
                bus_no not in last_seen
                or current - last_seen[bus_no] > 2
            ):

                last_seen[bus_no] = current

                conn = sqlite3.connect("buses.db")
                cur = conn.cursor()

                cur.execute(
                    "SELECT route FROM buses WHERE bus_no=?",
                    (bus_no,)
                )

                bus = cur.fetchone()
                print("Database:", bus)

                if bus:
                    print("bus found")

                    cur.execute(
                        """
                        INSERT INTO attendance
                        VALUES (?,?)
                        """,
                        (
                            bus_no,
                            datetime.now().strftime(
                                "%Y-%m-%d %H:%M:%S"
                            )
                        )
                    )

                    conn.commit()
                    print("Attendance inserted")

                    print("Detected:", bus_no)
                    print("Route:", bus[0])

                conn.close()

    cv2.imshow(
        "Bus Management System",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()