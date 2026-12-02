# Configuración de Gunicorn: se carga automáticamente porque está en el
# directorio de trabajo del contenedor (/app). Los parámetros del CMD del
# Dockerfile (--bind y --workers 3) se siguen aplicando.
#
# Con workers "sync" (el valor por defecto), cada worker queda bloqueado por
# las conexiones que el navegador abre por adelantado y no usa (preconnect);
# a los 30 s Gunicorn las corta y responde "500 Internal Server Error".
# Los workers "gthread" vigilan esas conexiones en segundo plano y los hilos
# solo atienden peticiones reales, así que el error desaparece.
worker_class = "gthread"
threads = 4
