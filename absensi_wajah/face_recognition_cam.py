import cv2
import face_recognition

# Data hasil load sebelumnya
known_face_encodings = []
known_face_names = []
known_face_nis = []

# (PASTE KODE LOAD DATASET ANDA DI SINI)

video_capture = cv2.VideoCapture(0)

if not video_capture.isOpened():
    print("[ERROR] Kamera tidak bisa dibuka")
    exit()

print("[INFO] Tekan Q untuk keluar")

while True:
    ret, frame = video_capture.read()
    if not ret:
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

        matches = face_recognition.compare_faces(
            known_face_encodings, face_encoding, tolerance=0.5
        )

        name = "Tidak Dikenal"
        nis = "-"

        if True in matches:
            first_match_index = matches.index(True)
            name = known_face_names[first_match_index]
            nis = known_face_nis[first_match_index]

        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(
            frame,
            f"{nis} - {name}",
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 0),
            2
        )

    cv2.imshow("Absensi Wajah", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
