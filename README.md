# Sistema de Asistencia con Reconocimiento Facial (OpenCV Puro)

Este proyecto implementa un sistema de asistencia automática usando reconocimiento facial basado en histogramas RGB. 
Se registra la asistencia cuando un rostro previamente registrado es detectado frente a la cámara.

---

## ✅ Características

- Reconocimiento facial sin TensorFlow ni dlib
- 100% compatible con Windows y Python 3.10+
- Registro automático en `data/attendance.csv`
- Se evita el doble registro el mismo día
- Configuración extremadamente ligera

---

## ⚙️ Requisitos

- Python 3.10+
- Cámara web funcional

---

## 📦 Instalación

```bash
pip install -r requirements.txt
```

---

## 🧍 Registro de usuario (rostro)

```bash
python src/register_face.py
```

Esto guardará:
```
data/faces/NOMBRE.jpg
data/faces/NOMBRE.npy
```

---

## 👁️ Reconocimiento y asistencia

```bash
python src/recognize.py
```

Si el rostro coincide:
```
Asistencia registrada
```
Y una fila se añade en:
```
data/attendance.csv
```

---

## 📂 Estructura de carpetas

```
src/
 ├─ register_face.py
 ├─ recognize.py
 └─ utils/
     ├─ face_utils.py
     └─ csv_handler.py
data/
 ├─ faces/
 └─ attendance.csv
```

---

## 🛠 Tecnologías usadas

- OpenCV
- NumPy
- pandas

---

## 👤 Autor

Sebastian Hernandez
