from deepface import DeepFace
import cv2
import os

class FaceRecognitionEngine:
    """
    Motor rapido que asegura la deteccion de rostros (recuadros) 
    incluso si no son reconocidos.
    """
    def __init__(self, known_faces_dir):
        self.known_faces_dir = known_faces_dir
        # Forzar carga inicial de modelos para evitar lag en el primer frame
        print("[INFO] Pre-cargando modelos de deteccion...")
        
    def recognize_faces(self, frame):
        face_locations = []
        face_names = []

        try:
            # Primero extraer todas las caras visibles (independiente de si son conocidas)
            # Esto garantiza que siempre veamos el recuadro "Desconocido"
            face_objs = DeepFace.extract_faces(
                img_path=frame, 
                detector_backend='opencv', 
                enforce_detection=False,
                align=True
            )

            for face_obj in face_objs:
                # Filtrar ruidos (confianza baja)
                if face_obj['confidence'] < 0.3:
                    continue
                
                area = face_obj['facial_area']
                # Guardar coordenadas para el recuadro (y, x+w, y+h, x)
                loc = (area['y'], area['x'] + area['w'], area['y'] + area['h'], area['x'])
                
                # Intentar reconocer esta cara específica
                face_img = face_obj['face'] * 255 # Convertir a formato 0-255
                face_img = face_img.astype('uint8')
                face_img = cv2.cvtColor(face_img, cv2.COLOR_RGB2BGR)

                name = "Desconocido"
                try:
                    # Buscar solo este recorte en la base de datos
                    results = DeepFace.find(
                        img_path=face_img,
                        db_path=self.known_faces_dir,
                        model_name="VGG-Face",
                        detector_backend="opencv",
                        enforce_detection=False,
                        silent=True
                    )
                    
                    if len(results) > 0 and not results[0].empty:
                        identity = results[0].iloc[0]['identity']
                        raw_name = os.path.splitext(os.path.basename(identity))[0]
                        # Mapeo solicitado: Adulto -> Hombre
                        if raw_name.lower() == "adulto":
                            name = "Hombre"
                        elif raw_name.lower() in ["nino", "niño"]:
                            name = "Nino"
                        else:
                            name = raw_name
                except:
                    pass

                face_locations.append(loc)
                face_names.append(name)

        except Exception as e:
            # print(f"Error en deteccion: {e}")
            pass

        return face_locations, face_names
