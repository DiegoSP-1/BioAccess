#ACTIVAR EL ENTORNO VIRTUAL
#./venv/Scripts/activate

import cv2
import os
import numpy as np

# Cargar el clasificador de caras
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Inicializar el reconocedor de caras
recognizer = cv2.face.LBPHFaceRecognizer_create()

# Cargar todas las imágenes autorizadas de la carpeta Images y entrenar el modelo
faces = []
labels = []
label_dict = {}
current_label = 0
images_folder = "Images"
for filename in os.listdir(images_folder):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
        image_path = os.path.join(images_folder, filename)
        image = cv2.imread(image_path)
        if image is not None:
            gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            detected_faces = face_cascade.detectMultiScale(gray_image, scaleFactor=1.1, minNeighbors=5)
            for (x, y, w, h) in detected_faces:
                face_roi = gray_image[y:y+h, x:x+w]
                faces.append(face_roi)
                labels.append(current_label)
                label_dict[current_label] = filename
                print(f"Cara detectada en {filename}: etiqueta {current_label}")
            current_label += 1

if not faces:
    print("No se encontraron caras en las imágenes de referencia.")
    exit()

# Entrenar el reconocedor
recognizer.train(faces, np.array(labels))
print("Modelo entrenado con las imágenes de la carpeta Images.")
'''
cv2.rectangle(image, (face_loc[3], face_loc[0]), (face_loc[1], face_loc[2]), (0, 255, 0))
cv2.imshow("Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()'''

######################################################################################
# Video Streaming

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
     ret, frame = cap.read()
     if ret == False: break
     frame = cv2.flip(frame, 1)

     gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
     faces = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5)
     for (x, y, w, h) in faces:
          face_roi = gray_frame[y:y+h, x:x+w]
          label, confidence = recognizer.predict(face_roi)
          if confidence < 100:  # Umbral de confianza
               text = f"Autorizado: {label_dict.get(label, 'Desconocido')}"
               color = (125, 220, 0)
          else:
               text = "Desconocido"
               color = (50, 50, 255)

          cv2.rectangle(frame, (x, y + h), (x + w, y + h + 30), color, -1)
          cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
          cv2.putText(frame, text, (x, y + h + 20), 2, 0.7, (255, 255, 255), 1)


     cv2.imshow("Frame", frame)
     k = cv2.waitKey(1)
     if k == 27 & 0xFF:
          break

cap.release()
cv2.destroyAllWindows()