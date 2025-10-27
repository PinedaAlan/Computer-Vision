# src/utils/face_utils.py
# Utilidades de detección y descriptor facial (OpenCV puro, RGB histogram)

import os
import cv2
import numpy as np

# Carpeta donde guardas las caras y los descriptores .npy
FACES_FOLDER = os.path.join("data", "faces")


# -------------------------- Filesystem helpers --------------------------

def ensure_faces_dir() -> None:
    """Crea la carpeta data/faces si no existe."""
    os.makedirs(FACES_FOLDER, exist_ok=True)

def list_registered_images():
    """Lista rutas de imágenes registradas en data/faces."""
    ensure_faces_dir()
    return [
        os.path.join(FACES_FOLDER, f)
        for f in os.listdir(FACES_FOLDER)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

def base_name(path: str) -> str:
    """Devuelve el nombre base sin extensión: data/faces/Juan.jpg -> Juan"""
    return os.path.splitext(os.path.basename(path))[0]

def descriptor_path(name: str) -> str:
    """Ruta al descriptor .npy para un usuario dado."""
    return os.path.join(FACES_FOLDER, f"{name}.npy")

def save_descriptor(name: str, desc: np.ndarray) -> None:
    """Guarda descriptor RGB en .npy junto a la imagen."""
    np.save(descriptor_path(name), desc)

def load_descriptor(name: str):
    """Carga descriptor .npy si existe; si no, None."""
    path = descriptor_path(name)
    if os.path.exists(path):
        return np.load(path)
    return None


# -------------------------- Face detection --------------------------

# Haarcascade de rostros de OpenCV (rápido y suficiente para demo)
_CASCADE_PATH = os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml")
_FACE_CASCADE = cv2.CascadeClassifier(_CASCADE_PATH)

def detect_face(frame_bgr):
    """
    Detecta el rostro principal en un frame BGR.
    Retorna (x, y, w, h, roi_bgr) o None si no hay rostro.
    """
    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    faces = _FACE_CASCADE.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5, minSize=(80, 80))
    if len(faces) == 0:
        return None
    # Tomar el rostro más grande (mayor área) para estabilidad
    x, y, w, h = sorted(faces, key=lambda r: r[2] * r[3], reverse=True)[0]
    roi_bgr = frame_bgr[y:y + h, x:x + w].copy()
    return x, y, w, h, roi_bgr


# -------------------------- RGB descriptor --------------------------

def _rgb_hist(image_bgr: np.ndarray, bins_per_channel: int = 8) -> np.ndarray:
    """
    Calcula histograma 3D RGB (bins_per_channel^3). Devuelve vector normalizado (L2).
    - RGB es más sensible a luz que HSV, pero lo pediste explícitamente.
    - Para mayor robustez podrías igualar hist de luminancia o normalizar gamma antes.
    """
    # Convertir BGR->RGB
    rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)

    # R, G, B cada uno en [0,256)
    hist = cv2.calcHist(
        images=[rgb],
        channels=[0, 1, 2],
        mask=None,
        histSize=[bins_per_channel, bins_per_channel, bins_per_channel],
        ranges=[0, 256, 0, 256, 0, 256]
    )

    # Normalización L2 para que sea comparable entre tamaños/iluminación
    hist = cv2.normalize(hist, None, norm_type=cv2.NORM_L2).flatten().astype("float32")
    return hist

def compute_descriptor_from_bgr(face_bgr: np.ndarray) -> np.ndarray:
    """
    A partir de un rostro (ROI BGR), genera un descriptor RGB.
    - Redimensiona a tamaño fijo para estabilidad
    - Calcula histograma 3D RGB
    """
    # Normalizar tamaño para descriptor consistente
    face_resized = cv2.resize(face_bgr, (160, 160), interpolation=cv2.INTER_AREA)
    desc = _rgb_hist(face_resized, bins_per_channel=8)  # 8x8x8 = 512 dims
    return desc


# -------------------------- Similarity metrics --------------------------

def rgb_hist_similarity(desc_a: np.ndarray, desc_b: np.ndarray) -> float:
    """
    Similaridad usando correlación de OpenCV entre histogramas (rango [-1, 1]).
    1.0 = idéntico; >0.75 suele ser buen match con tolerancia alta.
    """
    # cv2.compareHist espera float32 y shape [N,1] o [bins]
    a = desc_a.astype("float32")
    b = desc_b.astype("float32")
    score = cv2.compareHist(a, b, cv2.HISTCMP_CORREL)  # [-1,1]
    return float(score)
