# src/recognize.py
# Reconocimiento + registro de asistencia (OpenCV puro, RGB descriptor)

import cv2
import numpy as np
from utils.face_utils import (
    detect_face,
    list_registered_images, base_name,
    load_descriptor, compute_descriptor_from_bgr,
    rgb_hist_similarity
)
from utils.csv_handler import register_attendance

# Tolerancia alta (como pediste)
THRESHOLD = 0.75


def load_known_descriptors():
    """
    Carga los descriptores (.npy) asociados a cada imagen registrada.
    Retorna dict name -> descriptor |ignora los que no tengan .npy|.
    """
    known = {}
    for img_path in list_registered_images():
        name = base_name(img_path)
        desc = load_descriptor(name)
        if desc is not None:
            known[name] = desc
    return known


def main():
    known = load_known_descriptors()
    if not known:
        print("No hay usuarios registrados. Ejecuta primero: python src/register_face.py")
        return

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("No se pudo abrir la cámara.")
        return

    print("Reconocimiento en marcha. Presiona Q para salir.")
    notified_today = set()

    while True:
        ret, frame = cap.read()
        if not ret:
            print("No se pudo leer frame de la cámara.")
            break

        display = frame.copy()
        detection = detect_face(frame)
        name_pred = None

        if detection is not None:
            x, y, w, h, roi = detection

            # Descriptor del rostro actual
            current_desc = compute_descriptor_from_bgr(roi)

            # Buscar el descriptor más parecido
            best_match = None
            best_score = -2.0  # menor a -1 mínimo
            for name, stored_desc in known.items():
                score = rgb_hist_similarity(current_desc, stored_desc)
                if score > best_score:
                    best_score = score
                    best_match = name

            # Validar umbral
            if best_match and best_score >= THRESHOLD:
                name_pred = best_match

            # Dibujar bounding box + nombre
            color = (0,255,0) if name_pred else (0,0,255)
            label = name_pred if name_pred else "Desconocido"
            cv2.rectangle(display, (x, y), (x + w, y + h), color, 2)
            cv2.putText(display, label, (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

            # Registrar asistencia
            if name_pred:
                if name_pred not in notified_today:
                    ok = register_attendance(name_pred)
                    if ok:
                        cv2.putText(display, "Asistencia registrada", (10, 30),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                        print(f"[OK] Asistencia registrada: {name_pred}")
                    else:
                        cv2.putText(display, "Ya registrado hoy", (10, 30),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2)
                        print(f"[INFO] Ya había asistencia previa: {name_pred}")
                    notified_today.add(name_pred)

        cv2.imshow("Reconocimiento (Q para salir)", display)

        # Salir
        if cv2.waitKey(1) & 0xFF in (ord('q'), ord('Q')):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
