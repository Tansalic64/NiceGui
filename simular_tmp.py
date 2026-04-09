import subprocess
import time

try:
    for dato in (-3.7, -0.5, 12.0, 12.5, 20.6, 21, 22, 23, 24, 25.7, 26.3, 27.8, 28.9, 29.5, 30.0, 31.2, 32.1, 33.4, 34.0, 35.6):
        subprocess.run(['curl', '-X', 'POST', f'http://localhost:8080/sensor?temperature={dato}'])
        #time.sleep(1)

except subprocess.CalledProcessError as e:
    print(f"El comando falló con código {e.returncode}")
