# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — MASTER NATIVE CONTROLLER (ALL-IN-ONE)
# ==============================================================================
# Module: SOC_MASTER_ALL_IN_ONE.py
# Description: Native Windows GUI controller that automatically orchestrates
#              the backend REST API server, monitors port 5000 health, and launches
#              the web Command Center over HTTP (http://localhost:5000/index.html)
#              in a single unified experience.
# ==============================================================================

import os
import sys
import time
import socket
import urllib.request
import subprocess
import webbrowser
import threading
import tkinter as tk
from tkinter import ttk, messagebox

class SOCMasterController(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Enterprise SOC & DFIR Command Center — Master Controller")
        self.geometry("640x480")
        self.minsize(580, 420)
        self.configure(bg="#0b111e")
        
        # Center window on screen
        self.eval('tk::PlaceWindow . center')
        
        # State variables
        self.server_process = None
        self.port = 5000
        self.api_url = f"http://localhost:{self.port}/api/health"
        self.ui_url = f"http://localhost:{self.port}/index.html"
        self.is_server_running = False
        
        self._init_style()
        self._build_ui()
        
        # Auto-start server and UI on launch
        self.after(500, self._auto_start_sequence)

    def _init_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#0b111e")
        style.configure("Card.TFrame", background="#131c2e", relief="flat", borderwidth=1)
        style.configure("TLabel", background="#0b111e", foreground="#ffffff", font=("Segoe UI", 10))
        style.configure("Card.TLabel", background="#131c2e", foreground="#ffffff", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 16, "bold"), foreground="#00f0ff")
        style.configure("Subtitle.TLabel", font=("Segoe UI", 9), foreground="#64748b")
        
        # Buttons
        style.configure("Action.TButton", font=("Segoe UI", 10, "bold"), padding=8)
        style.map("Action.TButton",
                  background=[("active", "#00c2cf"), ("!disabled", "#00f0ff")],
                  foreground=[("active", "#000000"), ("!disabled", "#000000")])
        
        style.configure("Stop.TButton", font=("Segoe UI", 10, "bold"), padding=8)
        style.map("Stop.TButton",
                  background=[("active", "#d32f2f"), ("!disabled", "#ff453a")],
                  foreground=[("active", "#ffffff"), ("!disabled", "#ffffff")])

    def _build_ui(self):
        # Top Header Banner
        header_frame = ttk.Frame(self)
        header_frame.pack(fill="x", padx=24, pady=(20, 10))
        
        lbl_title = ttk.Label(header_frame, text="🛡️ ENTERPRISE SOC & DFIR FABRIC", style="Title.TLabel")
        lbl_title.pack(anchor="w")
        
        lbl_sub = ttk.Label(header_frame, text="All-In-One Autonomous Orchestration Engine & Host Surveillance", style="Subtitle.TLabel")
        lbl_sub.pack(anchor="w", pady=(2, 0))
        
        # Main Diagnostic Card
        card = ttk.Frame(self, style="Card.TFrame")
        card.pack(fill="both", expand=True, padx=24, pady=12)
        
        # Status Section inside Card
        status_box = ttk.Frame(card, style="Card.TFrame")
        status_box.pack(fill="x", padx=20, pady=20)
        
        ttk.Label(status_box, text="BACKEND API SERVER STATUS:", style="Card.TLabel", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        
        self.lbl_status = tk.Label(status_box, text="🔴 OFFLINE / INITIALIZING...", bg="#131c2e", fg="#ff453a", font=("Segoe UI", 14, "bold"))
        self.lbl_status.pack(anchor="w", pady=(4, 12))
        
        ttk.Label(status_box, text="WEB COMMAND CENTER URL:", style="Card.TLabel", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.lbl_url = tk.Label(status_box, text=self.ui_url, bg="#131c2e", fg="#00f0ff", font=("Consolas", 11, "underline"), cursor="hand2")
        self.lbl_url.pack(anchor="w", pady=(2, 0))
        self.lbl_url.bind("<Button-1>", lambda e: self.open_browser())
        
        # Diagnostic Log / Telemetry View
        ttk.Label(card, text="ORCHESTRATION LOGS:", style="Card.TLabel", font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=20, pady=(10, 4))
        
        log_frame = ttk.Frame(card, style="Card.TFrame")
        log_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.txt_log = tk.Text(log_frame, height=6, bg="#0b111e", fg="#00e87a", font=("Consolas", 9), relief="flat", borderwidth=1)
        self.txt_log.pack(side="left", fill="both", expand=True)
        
        scroll = ttk.Scrollbar(log_frame, orient="vertical", command=self.txt_log.yview)
        scroll.pack(side="right", fill="y")
        self.txt_log.configure(yscrollcommand=scroll.set)
        
        # Bottom Action Control Bar
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=24, pady=(0, 20))
        
        self.btn_launch = ttk.Button(btn_frame, text="🌐 Open Command Center UI", style="Action.TButton", command=self.open_browser)
        self.btn_launch.pack(side="left", fill="x", expand=True, padx=(0, 8))
        
        self.btn_restart = ttk.Button(btn_frame, text="🔄 Restart Server", command=self.restart_server)
        self.btn_restart.pack(side="left", fill="x", expand=True, padx=(8, 8))
        
        self.btn_exit = ttk.Button(btn_frame, text="⏹️ Stop & Exit", style="Stop.TButton", command=self._on_close)
        self.btn_exit.pack(side="left", fill="x", expand=True, padx=(8, 0))

        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def log(self, message: str):
        timestamp = time.strftime("%H:%M:%S")
        self.txt_log.insert("end", f"[{timestamp}] {message}\n")
        self.txt_log.see("end")

    def _auto_start_sequence(self):
        self.log("Initializing autonomous master orchestration...")
        self.start_server()
        # Start background health monitoring loop
        threading.Thread(target=self._monitor_health_loop, daemon=True).start()

    def start_server(self):
        if self._check_port_open(self.port):
            self.log(f"Port {self.port} already active. Connecting to existing engine...")
            self.is_server_running = True
            self._update_status_ui(True)
            self.after(1000, self.open_browser)
            return

        self.log("Launching backend Python REST API service (app.py)...")
        try:
            backend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backend")
            app_py = os.path.join(backend_dir, "app.py")
            
            log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backend_server.log")
            self.log_file_path = log_path
            log_f = open(log_path, "w", encoding="utf-8")
            
            self.server_process = subprocess.Popen(
                [sys.executable, app_py],
                cwd=backend_dir,
                stdout=log_f,
                stderr=subprocess.STDOUT,
                creationflags=flags
            )
            self.log(f"Backend process spawned (PID: {self.server_process.pid}). Waiting for socket binding...")
            
            # Wait for server startup in separate thread to prevent GUI freezing
            threading.Thread(target=self._wait_for_startup, daemon=True).start()
            
        except Exception as e:
            self.log(f"ERROR starting server: {str(e)}")
            messagebox.showerror("Execution Error", f"Failed to start backend server:\n{str(e)}")

    def _wait_for_startup(self):
        attempts = 0
        while attempts < 15:
            time.sleep(0.5)
            if self._check_port_open(self.port):
                self.is_server_running = True
                self.log("🟢 Backend REST API engine confirmed ONLINE!")
                self.after(0, lambda: self._update_status_ui(True))
                # Auto-open web UI once server is live
                self.after(800, self.open_browser)
                return
            
            # Check if process crashed early
            if self.server_process and self.server_process.poll() is not None:
                err_msg = "Process terminated unexpectedly."
                try:
                    if hasattr(self, 'log_file_path') and os.path.exists(self.log_file_path):
                        with open(self.log_file_path, "r", encoding="utf-8", errors="ignore") as rf:
                            err_msg = rf.read().strip() or err_msg
                except Exception:
                    pass
                self.log(f"❌ CRITICAL: Server process crashed!\n{err_msg}")
                self.after(0, lambda: self._update_status_ui(False))
                self.after(0, lambda: messagebox.showerror("Server Crash Diagnostic", f"Backend server crashed during startup:\n\n{err_msg[:600]}"))
                return

            attempts += 1
            
        self.log("⚠️ Server startup timeout! Checking log file for errors...")
        err_msg = "Timeout waiting for port 5000."
        try:
            if hasattr(self, 'log_file_path') and os.path.exists(self.log_file_path):
                with open(self.log_file_path, "r", encoding="utf-8", errors="ignore") as rf:
                    err_msg = rf.read().strip() or err_msg
        except Exception:
            pass
        self.log(f"Log Output:\n{err_msg}")
        self.after(0, lambda: self._update_status_ui(False))

    def _check_port_open(self, port: int) -> bool:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            return s.connect_ex(("127.0.0.1", port)) == 0

    def _monitor_health_loop(self):
        while True:
            time.sleep(3.0)
            is_alive = self._check_port_open(self.port)
            if is_alive != self.is_server_running:
                self.is_server_running = is_alive
                self.after(0, lambda: self._update_status_ui(is_alive))

    def _update_status_ui(self, is_online: bool):
        if is_online:
            self.lbl_status.config(text="🟢 ONLINE / ACTIVE ENGINE (HTTP HOSTED)", fg="#00e87a")
        else:
            self.lbl_status.config(text="🔴 OFFLINE / DISCONNECTED", fg="#ff453a")

    def open_browser(self):
        self.log(f"Opening Web Command Center: {self.ui_url}")
        webbrowser.open(self.ui_url)

    def restart_server(self):
        self.log("Restarting REST API engine...")
        self._stop_server()
        time.sleep(1)
        self.start_server()

    def _stop_server(self):
        if self.server_process:
            self.log(f"Terminating server process (PID: {self.server_process.pid})...")
            try:
                self.server_process.terminate()
                self.server_process.wait(timeout=2)
            except Exception:
                try:
                    self.server_process.kill()
                except Exception:
                    pass
            self.server_process = None
        self.is_server_running = False
        self._update_status_ui(False)

    def _on_close(self):
        self.log("Shutting down SOC Master Controller...")
        self._stop_server()
        self.destroy()
        sys.exit(0)

if __name__ == "__main__":
    app = SOCMasterController()
    app.mainloop()
