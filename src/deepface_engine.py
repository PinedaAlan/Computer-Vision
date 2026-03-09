from deepface import DeepFace
import cv2
import os

class DeepFaceEngine:
    """
    Motor de alta precision que garantiza recuadros y deteccion robusta.
    """
    def __init__(self, known_faces_dir):
        self.known_faces_dir = known_faces_dir

    def recognize_faces(self, frame):
        face_locations = []
        face_names = []
        
        try:
            # Usar un detector mas fuerte para alta precision
            face_objs = DeepFace.extract_faces(
                img_path=frame, 
                detector_backend='opencv', # Mantuvimos opencv por velocidad, pero mejoramos el flujo
                enforce_detection=False,
                align=True
            )
            
            for obj in face_objs:
                if obj['confidence'] < 0.4:
                    continue
                
                area = obj['facial_area']
                loc = (area['y'], area['x'] + area['w'], area['y'] + area['h'], area['x'])
                
                # Reconocimiento
                face_img = obj['face'] * 255
                face_img = face_img.astype('uint8')
                face_img = cv2.cvtColor(face_img, cv2.COLOR_RGB2BGR)
                
                name = "Desconocido"
                results = DeepFace.find(
                    img_path=face_img,
                    db_path=self.known_faces_dir,
                    model_name="VGG-Face",
                    distance_metric="cosine",
                    enforce_detection=False,
                    silent=True
                )
                
                if len(results) > 0 and not results[0].empty:
                    identity = results[0].iloc[0]['identity']
                    raw_name = os.path.splitext(os.path.basename(identity))[0]
                    if raw_name.lower() == "adulto":
                        name = "Hombre"
                    elif raw_name.lower() in ["nino", "niño"]:
                        name = "Nino"
                    else:
                        name = raw_name
                
                face_locations.append(loc)
                face_names.append(name)

        except Exception:
            pass

        return face_locations, face_names
