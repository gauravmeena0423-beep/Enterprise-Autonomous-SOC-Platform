# ==============================================================================
# ENTERPRISE SOC & DFIR COMMAND CENTER v2.0 - MASTER LAUNCHER
# ==============================================================================
import os
import sys
import time
import subprocess
import urllib.request
import webbrowser

try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

print("==============================================================================")
print(" [1/3] CLEANING UP ANY OLD SERVER ON PORT 5000...")
print("==============================================================================")
try:
    out = subprocess.check_output("netstat -aon | findstr :5000", shell=True).decode().strip().splitlines()
    for line in out:
        if "LISTENING" in line:
            pid = line.split()[-1]
            if pid != str(os.getpid()):
                os.system(f"taskkill /f /pid {pid} >nul 2>&1")
                print(f" [*] Terminated old server PID: {pid}")
except Exception:
    pass

time.sleep(1)

print("==============================================================================")
print(" [2/3] STARTING BACKEND REST API ENGINE...")
print("==============================================================================")
backend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backend")
python_exe = sys.executable

# Launch backend server in a clean console window
server_process = subprocess.Popen(
    [python_exe, "app.py"],
    cwd=backend_dir,
    creationflags=subprocess.CREATE_NEW_CONSOLE
)
print(f" [*] Backend engine started with PID: {server_process.pid}")

print(" [*] Waiting for server port 5000 to respond...")
server_online = False
for i in range(15):
    try:
        with urllib.request.urlopen("http://127.0.0.1:5000/api") as resp:
            if resp.status == 200:
                print(" [+] Backend engine verified ONLINE & RESPONSIVE!")
                server_online = True
                break
    except Exception:
        time.sleep(0.5)

if not server_online:
    print(" [!] WARNING: Server port check timed out, attempting browser launch anyway...")

print("==============================================================================")
print(" [3/3] LAUNCHING GOOGLE CHROME DIRECTLY TO DASHBOARD...")
print("==============================================================================")
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

url = "http://127.0.0.1:5000/index.html"
if os.path.exists(chrome_path):
    print(" [*] Launching Google Chrome...")
    subprocess.Popen([chrome_path, url])
elif os.path.exists(edge_path):
    print(" [*] Launching Microsoft Edge...")
    subprocess.Popen([edge_path, url])
else:
    print(" [*] Launching Default Browser...")
    webbrowser.open(url)

print("==============================================================================")
print(" [OK] 28-LAYER FORTRESS SUCCESSFULLY LAUNCHED! KEEP THIS CONSOLE RUNNING.")
print("==============================================================================")
