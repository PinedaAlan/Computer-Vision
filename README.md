# Sistema de Reconocimiento Facial para Hogares Inteligentes

Este proyecto es un sistema de visión por computadora diseñado para hogares inteligentes. Identifica a los residentes y automatiza el ambiente (luces, música, temperatura) según sus preferencias personales.

---

## 🛠️ Requisitos e Instalación

### 1. Requisitos del Sistema
- Python 3.10 o superior (Probado en Python 3.12).
- Cámara web.

### 2. Instalación Simplificada

```powershell
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
.\venv\Scripts\activate

# Instalar dependencias esenciales
pip install -r requirements.txt
```

> [!IMPORTANT]
> En la primera ejecución, el sistema descargará automáticamente los modelos de inteligencia artificial necesarios (~500MB). Asegúrate de tener conexión a internet.

---

## 📁 Configuración de Rostros

Para registrar personas, simplemente coloca una foto clara de su rostro en la carpeta `known_faces/`. El nombre del archivo será el nombre que el sistema asigne a la persona (ej: `Papa.jpg`, `Hijo.jpg`).

El sistema tiene comportamientos predefinidos para:
- **"Adulto"**: Configuración relajante.
- **"Nino"**: Configuración infantil y seguridad.
- **"Invitado"**: Modo bienvenida.

---

## 💻 Ejecución

Ejecuta el comando:
```powershell
python src/main.py
```

Al iniciar, podrás elegir entre:
1. **Modo Estándar:** Rápido y fluido para cualquier computadora.
2. **Modo Alta Precisión:** Utiliza algoritmos más profundos para mayor seguridad.

Para salir de la cámara, presiona la tecla **'q'**.

---

## ⚙️ Estructura
- `src/main.py`: Gestión de cámara y selección de modo.
- `src/fast_engine.py`: Motor estándar rápido (Optimizado con DeepFace).
- `src/deepface_engine.py`: Motor de alta precisión (DeepFace Full).
- `src/home_automation.py`: Acciones simuladas de la casa inteligente.
- `requirements.txt`: Dependencias optimizadas.