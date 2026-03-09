class HomeAutomation:
    def __init__(self, ui_handler=None):
        self.current_user = None
        self.ui = ui_handler

    def apply_settings(self, user_name):
        if self.current_user == user_name:
            return

        self.current_user = user_name
        # Mensaje limpio para la UI
        msg = f"BIENVENIDO {user_name.upper()}"
        print(f"\n[SISTEMA] {msg}")
        
        if self.ui:
            self.ui.update_automation_info(msg, is_alert=False)
        
        if user_name == "Hombre":
            self._set_adult_mode()
        elif user_name == "Nino":
            self._set_child_mode()
        elif user_name == "Invitado":
            self._set_guest_mode()
        else:
            self._set_default_mode()

    def _set_adult_mode(self):
        print(" -> Luces: Relax | Musica: Jazz")

    def _set_child_mode(self):
        print(" -> Luces: Colores | Musica: Infantil")

    def _set_guest_mode(self):
        print(" -> Luces: Bienvenida")

    def _set_default_mode(self):
        print(" -> Luces: Estandar")

    def handle_unknown(self):
        if self.current_user == "Desconocido":
            return
        self.current_user = "Desconocido"
        msg = "ALERTA: DESCONOCIDO"
        print(f"\n[ALERTA] {msg}")
        
        if self.ui:
            self.ui.update_automation_info(msg, is_alert=True)
