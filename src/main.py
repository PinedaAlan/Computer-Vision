import cv2
import os
import sys
from home_automation import HomeAutomation
from ui_handler import UIHandler

def select_engine():
    print("\n" + "="*45)
    print("  SISTEMA DE RECONOCIMIENTO FACIAL SMART HOME")
    print("="*45)
    print("Seleccione la modalidad de procesamiento:")
    print("1. Modo Estándar (Rápido) - Balanceado para PC")
    print("2. Modo Alta Precisión - Más lento, mayor seguridad")
    print("-" * 45)
    
    choice = input("Ingrese su opción (1 o 2): ").strip()
    
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    known_faces_dir = os.path.join(base_dir, "known_faces")
    
    if choice == "2":
        from deepface_engine import DeepFaceEngine
        print("[INFO] Cargando modelo de Alta Precision...")
        return DeepFaceEngine(known_faces_dir), "Alta Precision"
    else:
        from fast_engine import FaceRecognitionEngine
        print("[INFO] Cargando modelo Estandar (Rapido)...")
        return FaceRecognitionEngine(known_faces_dir), "Estandar"

def main():
    # Inicializar UI y Reconocedor
    recognizer, engine_mode = select_engine()
    ui = UIHandler()
    smart_home = HomeAutomation(ui_handler=ui)
    
    print(f"\n[SISTEMA] Iniciando ventana visual...")
    video_capture = cv2.VideoCapture(0)
    
    if not video_capture.isOpened():
        print("[ERROR] No se pudo acceder a la cámara.")
        return

    while True:
        ret, frame = video_capture.read()
        if not ret:
            break

        # Procesar rostros
        face_locations, face_names = recognizer.recognize_faces(frame)

        # Lógica de automatización
        if face_names:
            primary_user = face_names[0]
            if primary_user == "Desconocido":
                smart_home.handle_unknown()
            else:
                smart_home.apply_settings(primary_user)
        else:
            # Si no hay nadie, podríamos resetear el status tras un tiempo
            pass

        # Dibujar Cuadros de Rostros
        for (top, right, bottom, left), name in zip(face_locations, face_names):
            color = (0, 0, 255) if name == "Desconocido" else (0, 255, 0)
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

        # Dibujar Interfaz de Usuario (Mensajes en pantalla)
        frame = ui.draw_ui(frame, engine_mode)

        # Mostrar ventana
        cv2.imshow('Smart Home Vision System', frame)

        key = cv2.waitKey(1) & 0xFF
        # 'q' para salir
        if key == ord('q'):
            break
        # 'h' para ocultar/mostrar historial
        elif key == ord('h'):
            ui.toggle_history()

    video_capture.release()
    cv2.destroyAllWindows()
    print(f"\n[INFO] Sistema finalizado.")

if __name__ == "__main__":
    main()
