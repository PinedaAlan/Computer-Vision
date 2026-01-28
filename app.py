
from flask import Flask, render_template, request
from deepface import DeepFace
import cv2
import os

app = Flask(__name__)

USUARIO_REGISTRADO = "usuarios/usuario1.jpg"

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        cam = cv2.VideoCapture(0)
        ret, frame = cam.read()
        cam.release()
        cv2.imwrite('capturas/login.jpg', frame)

        try:
            result = DeepFace.verify(
                img1_path=USUARIO_REGISTRADO,
                img2_path='capturas/login.jpg'
            )

            if result['verified']:
                return "Acceso concedido"
            else:
                return "Acceso denegado"

        except Exception as e:
            return f"Error: {str(e)}"

    return '''
        <form method="post">
            <button type="submit">Iniciar sesión con rostro</button>
        </form>
    '''

if __name__ == '__main__':
    app.run(debug=True)