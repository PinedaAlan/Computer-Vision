import cv2
import numpy as np

class UIHandler:
    """
    Gestiona la superposicion de mensajes y la visibilidad del historial.
    """
    def __init__(self):
        self.message_log = []
        self.max_messages = 5
        self.automation_status = "Sistema Listo"
        self.status_color = (0, 255, 0)
        self.show_history = True # Flag para ocultar/mostrar historial

    def toggle_history(self):
        """Cambia el estado de visibilidad del historial."""
        self.show_history = not self.show_history

    def update_automation_info(self, status, is_alert=False):
        """Actualiza el mensaje principal sin acentos."""
        clean_status = status.replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u").replace("ñ", "n")
        clean_status = clean_status.replace("Á", "A").replace("É", "E").replace("Í", "I").replace("Ó", "O").replace("Ú", "U").replace("Ñ", "N")
        
        self.automation_status = clean_status
        self.status_color = (0, 0, 255) if is_alert else (0, 255, 0)
        
        if not self.message_log or self.message_log[-1] != clean_status:
            self.message_log.append(clean_status)
            if len(self.message_log) > self.max_messages:
                self.message_log.pop(0)

    def draw_ui(self, frame, engine_name):
        engine_name = engine_name.replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
        h, w = frame.shape[:2]

        # Overlay superior (siempre visible)
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, 65), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)

        # Texto de Estado
        cv2.putText(frame, f"MODO: {engine_name.upper()}", (15, 25), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.putText(frame, f"STATUS: {self.automation_status.upper()}", (15, 52), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.status_color, 2)
        
        # Instruccion para el usuario
        cv2.putText(frame, "[H] Historial | [Q] Salir", (w - 200, 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)

        # Panel de historial (Solo si esta activo)
        if self.show_history:
            # Posicion flotante (esquina inferior derecha)
            panel_w, panel_h = 260, 140
            rect_start = (w - panel_w - 10, h - panel_h - 10)
            rect_end = (w - 10, h - 10)
            
            # Fondo semi-transparente para el historial
            sub_overlay = frame.copy()
            cv2.rectangle(sub_overlay, rect_start, rect_end, (30, 30, 30), -1)
            cv2.addWeighted(sub_overlay, 0.8, frame, 0.2, 0, frame)
            
            cv2.rectangle(frame, rect_start, rect_end, (150, 150, 150), 1)
            
            cv2.putText(frame, "ULTIMOS EVENTOS:", (rect_start[0] + 10, rect_start[1] + 25), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

            for i, msg in enumerate(reversed(self.message_log)):
                y_pos = rect_start[1] + 55 + (i * 18)
                if y_pos < rect_end[1] - 5:
                    cv2.putText(frame, f"> {msg}", (rect_start[0] + 10, y_pos), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)

        return frame
