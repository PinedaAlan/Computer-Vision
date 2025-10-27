# src/register_face.py
# Captura rostro + genera descriptor RGB automáticamente

import os
import cv2
from utils.face_utils import (
    detect_face, ensure_faces_dir, FACES_FOLDER,
    compute_descriptor_from_bgr, save_descriptor
)

def main():
    ensure_faces_dir()

    name = input("Ingresa el nombre del usuario (ej. Juan): ").strip()
    if not name:
        print("Nombre inválido. Cancelando registro.")
        return

    img_path = os.path.join(FACES_FOLDER, f"{name}.jpg")

    if os.path.exists(img_path):
        print(f"[AVISO] Ya existe una imagen para '{name}'. Se sobrescribirá.")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("No se pudo abrir la cámara.")
        return

    print("Acércate a la cámara. Captura automática al detectar el rostro.")

    captured = False

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] No se pudo leer la cámara.")
            break

        detection = detect_face(frame)
        if detection is not None:
            x, y, w, h, roi = detection

            # Dibujar ROI para feedback visual
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0,255,0), 2)
            cv2.putText(frame, "Capturando...", (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

            # 1) Guardar imagen
            cv2.imwrite(img_path, roi)

            # 2) Generar descriptor RGB
            desc = compute_descriptor_from_bgr(roi)
            save_descriptor(name, desc)

            print(f"[OK] Rostro guardado -> {img_path}")
            print(f"[OK] Descriptor guardado -> {name}.npy")
            captured = True

        cv2.imshow("Registro (Q para salir)", frame)

        if captured:
            break

        if cv2.waitKey(1) & 0xFF in (ord('q'), ord('Q')):
            break

    cap.release()
    cv2.destroyAllWindows()
    print(f"[FINALIZADO] Registro completado para '{name}'.")

if __name__ == "__main__":
    main()
