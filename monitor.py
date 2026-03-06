import asyncio
import logging
from datetime import datetime
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

# Usamos Dataclasses para una gestión de datos limpia y moderna


@dataclass
class CloudEvent:
    event_id: str
    service: str
    severity: str
    timestamp: datetime
    metadata: Dict[str, Any]


class SentinelMonitor:
    def __init__(self, name: str):
        self.name = name
        self.is_running = True
        # Configuración de logging profesional
        logging.basicConfig(level=logging.INFO,
                            format='%(asctime)s - %(levelname)s - %(message)s')

    # Un decorador personalizado para auditar el tiempo de ejecución
    def audit_performance(func):
        async def wrapper(*args, **kwargs):
            start = datetime.now()
            result = await func(*args, **kwargs)
            end = datetime.now()
            logging.info(
                f"⏱️ Ejecución de {func.__name__} tomó: {end - start}")
            return result
        return wrapper

    @audit_performance
    async def process_log_stream(self, stream_id: int):
        """Simula el procesamiento de un flujo de logs de AWS CloudWatch"""
        logging.info(f"🚀 Iniciando monitoreo en Stream #{stream_id}...")

        while self.is_running:
            # Simulamos la llegada de un evento sospechoso
            await asyncio.sleep(2)  # No bloquea el hilo principal
            event = CloudEvent(
                event_id=f"EVT-{stream_id}-{datetime.now().microsecond}",
                service="S3",
                severity="CRITICAL",
                timestamp=datetime.now(),
                metadata={"ip": "192.168.1.100", "action": "PutObject"}
            )
            logging.warning(
                f"🚨 [STREAM {stream_id}] Amenaza detectada en {event.service}: {event.event_id}")

    async def start_global_monitoring(self, num_streams: int):
        # Ejecutamos múltiples tareas concurrentes
        tasks = [self.process_log_stream(i) for i in range(num_streams)]
        await asyncio.gather(*tasks)


if __name__ == "__main__":
    monitor = SentinelMonitor("Matias-Guard")
    try:
        asyncio.run(monitor.start_global_monitoring(num_streams=3))
    except KeyboardInterrupt:
        monitor.is_running = False
        print("\n🛑 Monitoreo detenido por el usuario.")
