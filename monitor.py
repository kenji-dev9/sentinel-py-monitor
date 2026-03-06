import asyncio
import logging
from models import EventoSeguridad  # <--- ESTO UNE AMBOS ARCHIVOS


class SentinelMonitor:
    def __init__(self):
        self.activo = True
        logging.basicConfig(level=logging.INFO,
                            format='%(levelname)s: %(message)s')

    async def analizar_log(self, nombre_stream: str):
        logging.info(f"📡 Monitoreando: {nombre_stream}...")
        while self.activo:
            await asyncio.sleep(3)
            # Simulamos datos que llegan
            datos_ataque = {
                "id_evento": "EVT-ATAQUE-666",
                "servicio": "S3",
                "severidad": "CRITICAL",
                "ip_origen": "200.1.2.3"  # <--- IP que NO empieza con 192.168.
            }

            try:
                evento = EventoSeguridad(**datos_ataque)
            except Exception as e:
                logging.error(f"🚨 INTRUSIÓN DETECTADA: {e}")

    async def ejecutar_todo(self):
        await asyncio.gather(self.analizar_log("CloudWatch-Chile"), self.analizar_log("CloudWatch-USA"))


if __name__ == "__main__":
    monitor = SentinelMonitor()
    asyncio.run(monitor.ejecutar_todo())
