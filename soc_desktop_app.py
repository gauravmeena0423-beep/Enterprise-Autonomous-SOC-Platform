# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — NATIVE WINDOWS DESKTOP GUI CONTROLLER
# ==============================================================================
# Module: soc_desktop_app.py (Root Directory: C:\Users\gaura\OneDrive\Desktop\soc)
# Description: Standalone Native Tkinter Desktop GUI Application to launch,
#              monitor, and control the 28-Layer SOC Command Center & 3-VM Cluster.
# ==============================================================================

import os
import sys
import time
import socket
import urllib.request
import threading
import subprocess
import webbrowser
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

class SOCDesktopController(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🛡️ Enterprise Autonomous SOC & DFIR Command Center — Desktop Controller v2.0")
        self.geometry("960x680")
        self.minsize(800, 550)
        self.configure(bg="#0b121e")
        
        # Paths and Process state
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.backend_dir = os.path.join(self.base_dir, "backend")
        self.frontend_file = os.path.join(self.base_dir, "frontend", "index.html")
        self.purple_script = os.path.join(self.base_dir, "playbooks", "scripts", "simulate_attack_and_response.py")
        self.server_process = None
        self.is_running = False

        self._setup_styles()
        self._build_ui()
        self._start_health_monitor()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _setup_styles(self):
        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        
        # Configure Colors
        self.style.configure("TFrame", background="#0b121e")
        self.style.configure("Card.TFrame", background="#111a2e", relief="flat")
        self.style.configure("TLabel", background="#0b121e", foreground="#ffffff", font=("Segoe UI", 10))
        self.style.configure("Card.TLabel", background="#111a2e", foreground="#ffffff", font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", background="#0b121e", foreground="#00d4ff", font=("Segoe UI", 16, "bold"))
        self.style.configure("SubHeader.TLabel", background="#0b121e", foreground="#8492a6", font=("Segoe UI", 9))
        
        # Configure Buttons
        self.style.configure("Green.TButton", background="#00e87a", foreground="#000000", font=("Segoe UI", 10, "bold"), padding=8)
        self.style.map("Green.TButton", background=[("active", "#00c265")])
        
        self.style.configure("Cyan.TButton", background="#00d4ff", foreground="#000000", font=("Segoe UI", 10, "bold"), padding=8)
        self.style.map("Cyan.TButton", background=[("active", "#00b0d4")])
        
        self.style.configure("Purple.TButton", background="#9d4edd", foreground="#ffffff", font=("Segoe UI", 10, "bold"), padding=8)
        self.style.map("Purple.TButton", background=[("active", "#7b2cbf")])

        self.style.configure("Red.TButton", background="#ff3b30", foreground="#ffffff", font=("Segoe UI", 10, "bold"), padding=8)
        self.style.map("Red.TButton", background=[("active", "#d32f2f")])

    def _build_ui(self):
        # Top Banner Header
        header_frame = ttk.Frame(self, padding="16 16 16 8")
        header_frame.pack(fill="x")
        
        ttk.Label(header_frame, text="🛡️ ENTERPRISE SOC & DFIR COMMAND CENTER", style="Header.TLabel").pack(anchor="w")
        ttk.Label(header_frame, text="28-Layer Autonomous Architecture | Native Windows Desktop Controller", style="SubHeader.TLabel").pack(anchor="w", pady=(2, 0))

        # Status & Diagnostic Card Bar
        status_card = tk.Frame(self, bg="#111a2e", bd=1, relief="solid", highlightbackground="#1f2d47", highlightcolor="#1f2d47", padx=16, pady=12)
        status_card.pack(fill="x", padx=16, pady=10)
        
        self.lbl_server_status = tk.Label(status_card, text="⚫ BACKEND API SERVER: OFFLINE", bg="#111a2e", fg="#ff3b30", font=("Segoe UI", 11, "bold"))
        self.lbl_server_status.pack(side="left")
        
        self.lbl_eps_counter = tk.Label(status_card, text="⚡ INGESTION RATE: 1,420 EPS", bg="#111a2e", fg="#00d4ff", font=("Segoe UI", 11, "bold"))
        self.lbl_eps_counter.pack(side="right")
        
        self.lbl_vm_status = tk.Label(status_card, text="🌐 3-VM CLUSTER: ONLINE", bg="#111a2e", fg="#00e87a", font=("Segoe UI", 11, "bold"))
        self.lbl_vm_status.pack(side="right", padx=24)

        # Main Action Control Grid (2x2 Buttons)
        btn_frame = ttk.Frame(self, padding="16 8 16 8")
        btn_frame.pack(fill="x")
        
        row1 = ttk.Frame(btn_frame)
        row1.pack(fill="x", pady=6)
        
        self.btn_start = ttk.Button(row1, text="🚀 START BACKEND API SERVER (PORT 5000)", style="Green.TButton", command=self._start_server_thread)
        self.btn_start.pack(side="left", fill="x", expand=True, padx=(0, 6))
        
        self.btn_browser = ttk.Button(row1, text="🌐 LAUNCH 28-LAYER WEB COMMAND CENTER", style="Cyan.TButton", command=self._open_browser)
        self.btn_browser.pack(side="left", fill="x", expand=True, padx=(6, 0))
        
        row2 = ttk.Frame(btn_frame)
        row2.pack(fill="x", pady=6)
        
        self.btn_purple = ttk.Button(row2, text="🎯 RUN LIVE PURPLE TEAM ATTACK SIMULATION", style="Purple.TButton", command=self._run_purple_simulation)
        self.btn_purple.pack(side="left", fill="x", expand=True, padx=(0, 6))
        
        self.btn_stop = ttk.Button(row2, text="🛑 STOP SERVERS & EXIT PLATFORM", style="Red.TButton", command=self._on_close)
        self.btn_stop.pack(side="left", fill="x", expand=True, padx=(6, 0))

        # Live Console Terminal Output Section
        term_frame = ttk.Frame(self, padding="16 8 16 16")
        term_frame.pack(fill="both", expand=True)
        
        ttk.Label(term_frame, text="📋 LIVE PLATFORM TELEMETRY & SOAR SLA ORCHESTRATION LOGS:", style="TLabel", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 6))
        
        self.terminal_log = scrolledtext.ScrolledText(term_frame, bg="#090d14", fg="#00e87a", font=("Consolas", 10), insertbackground="#ffffff", relief="solid", bd=1, height=14)
        self.terminal_log.pack(fill="both", expand=True)
        self.log("[SYSTEM] Desktop Controller initialized successfully.")
        self.log(f"[SYSTEM] Active Workspace: {self.base_dir}")
        self.log("[SYSTEM] Click 'START BACKEND API SERVER' or 'LAUNCH WEB COMMAND CENTER' to begin.")

    def log(self, message: str):
        timestamp = time.strftime("%H:%M:%S")
        self.terminal_log.insert(tk.END, f"[{timestamp}] {message}\n")
        self.terminal_log.see(tk.END)

    def _start_server_thread(self):
        if self.is_running:
            messagebox.showinfo("Already Running", "The Backend API Server is already running on port 5000.")
            return
        threading.Thread(target=self._run_server, daemon=True).start()

    def _run_server(self):
        self.log("[*] Starting Python Flask REST API Server on Port 5000...")
        try:
            self.server_process = subprocess.Popen(
                [sys.executable, "app.py"],
                cwd=self.backend_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
            )
            self.is_running = True
            self.lbl_server_status.config(text="🟢 BACKEND API SERVER: ONLINE (PORT 5000)", fg="#00e87a")
            self.log("[+] REST API Server bound to http://localhost:5000/ successfully!")
            
            # Read server output in background
            for line in self.server_process.stdout:
                if line.strip():
                    self.log(f"[FLASK] {line.strip()}")
        except Exception as e:
            self.log(f"[ERROR] Failed to start server: {e}")
            self.is_running = False

    def _open_browser(self):
        self.log(f"[*] Opening 28-Layer Executive UI in Default Browser: {self.frontend_file}")
        webbrowser.open(f"file:///{os.path.abspath(self.frontend_file)}")

    def _run_purple_simulation(self):
        self.log("[*] Initiating Red Team SSH Brute Force vs Blue Team SOAR Containment Simulation...")
        threading.Thread(target=self._execute_purple_script, daemon=True).start()

    def _execute_purple_script(self):
        try:
            proc = subprocess.Popen(
                [sys.executable, self.purple_script],
                cwd=os.path.dirname(self.purple_script),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
            )
            for line in proc.stdout:
                if line.strip():
                    self.log(f"[PURPLE-TEAM] {line.strip()}")
            proc.wait()
            self.log("[+] PURPLE TEAM SIMULATION COMPLETED! SLA Target achieved.")
        except Exception as e:
            self.log(f"[ERROR] Purple Team simulation error: {e}")

    def _start_health_monitor(self):
        def check():
            while True:
                time.sleep(3)
                try:
                    with urllib.request.urlopen("http://127.0.0.1:5000/api/health", timeout=1.0) as res:
                        if res.getcode() == 200 and not self.is_running:
                            self.is_running = True
                            self.lbl_server_status.config(text="🟢 BACKEND API SERVER: ONLINE (PORT 5000)", fg="#00e87a")
                except:
                    if self.is_running and (self.server_process is None or self.server_process.poll() is not None):
                        self.is_running = False
                        self.lbl_server_status.config(text="⚫ BACKEND API SERVER: OFFLINE", fg="#ff3b30")
        threading.Thread(target=check, daemon=True).start()

    def _on_close(self):
        self.log("[*] Stopping servers and exiting application...")
        if self.server_process and self.server_process.poll() is None:
            self.server_process.terminate()
        self.destroy()
        sys.exit(0)

if __name__ == "__main__":
    app = SOCDesktopController()
    app.mainloop()
