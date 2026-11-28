import json, os, re, subprocess, sys, threading, time, winreg, tkinter as tk, winsound, hid

BASE_DIR = getattr(sys, chr(95) + "MEIPASS", os.path.expanduser("~"))
G435_DIR = os.path.join(BASE_DIR, "G435-Battery-app")
if os.path.exists(G435_DIR) and G435_DIR not in sys.path:
    sys.path.insert(0, G435_DIR)

try:
    from dongle import Dongle, DongleError, find_path as find_g435_path
    from protocol import parse_status, voltage_to_percent
    G435_OK = True
except Exception:
    G435_OK = False

POS_FILE = os.path.join(os.path.expanduser("~"), "universal_widget_pos.json")
STATE_FILE = os.path.join(os.path.expanduser("~"), "universal_g435_state.json")
ICO_M, ICO_H, ICO_W = "\U0001f5b1", "\U0001f3a7", "\u26a0"

def load_h_cache():
    try:
        return json.load(open(STATE_FILE, encoding="utf-8")).get("pct")
    except Exception:
        return None

def save_h_cache(pct):
    try:
        json.dump({"pct": pct}, open(STATE_FILE, "w", encoding="utf-8"))
    except Exception:
        pass

def get_bt_devices():
    m_pct, h_pct = None, None
    try:
        ps = "Get-PnpDevice | Where-Object {$_.InstanceId -like 'BTHENUM*' -and $_.Status -eq 'OK'} | ForEach-Object { $p = Get-PnpDeviceProperty -InstanceId $_.InstanceId -KeyName '{104EA319-6EE2-4701-BD47-8DDBF425BBE5} 2' -ErrorAction SilentlyContinue; if ($p -and $p.Data -ne $null) { Write-Output ($_.FriendlyName + '|' + $p.Data) } }"
        out = subprocess.check_output(("powershell", "-NoProfile", "-Command", ps), creationflags=0x08000000, timeout=4).decode("utf-8", errors="ignore")
        for line in out.splitlines():
            if "|" not in line:
                continue
            name, val = line.rsplit("|", 1)
            val = int(val.strip())
            if not (0 <= val <= 100):
                continue
            nl = name.lower()
            if any(k in nl for k in ("mouse", "g pro", "viper", "deathadder", "superlight", "attack", "ajazz", "aerox")):
                m_pct = m_pct if m_pct is not None else val
            elif any(k in nl for k in ("headset", "headphone", "audio", "buds", "pods", "g435", "g733", "arctis", "cloud", "kraken", "blackshark", "barracuda", "hs")):
                h_pct = h_pct if h_pct is not None else val
    except Exception:
        pass
    return m_pct, h_pct

def get_compx_mouse():
    try:
        for d in hid.enumerate(0x3151):
            if d.get("usage_page") == 0xFFFF and d.get("usage") == 0x2:
                h = hid.device()
                h.open_path(d.get("path"))
                r = h.get_feature_report(0x00, 65)
                h.close()
                if r and len(r) > 8:
                    b1, b3, b8 = int(r.__getitem__(1)), int(r.__getitem__(3)), int(r.__getitem__(8))
                    val = b8 if (b1 != 0 and 0 < b8 <= 100) else b3
                    if 0 < val <= 100:
                        return val
    except Exception:
        pass
    return None

def get_logitech_hidpp_mouse():
    try:
        for d in hid.enumerate(0x046D):
            if d.get("usage_page") in (0xFF00, 0xFF43) and d.get("usage") in (1, 2):
                h = hid.device()
                h.open_path(d.get("path"))
                h.set_nonblocking(True)
                while h.read(64):
                    pass
                for dev_idx in (0x01, 0xFF):
                    h.write(bytes((0x10, dev_idx, 0x00, 0x0A, 0x10, 0x00, 0x00)))
                    time.sleep(0.05)
                    ans = h.read(64)
                    if ans and len(ans) >= 5 and ans.__getitem__(2) == 0x00 and ans.__getitem__(4) > 0:
                        h.write(bytes((0x10, dev_idx, ans.__getitem__(4), 0x0A, 0x00, 0x00, 0x00)))
                        time.sleep(0.05)
                        bat = h.read(64)
                        if bat and len(bat) >= 5 and 0 < bat.__getitem__(4) <= 100:
                            h.close()
                            return int(bat.__getitem__(4))
                h.close()
    except Exception:
        pass
    return None

def get_headsetcontrol_battery():
    exe = os.path.join(BASE_DIR, "headsetcontrol.exe")
    if not os.path.exists(exe):
        return None
    try:
        out = subprocess.check_output((exe, "-b"), creationflags=0x08000000, timeout=3).decode("utf-8", errors="ignore")
        m = re.search(r"Battery:\s*(\d+)%", out)
        if m and 0 <= int(m.group(1)) <= 100:
            return int(m.group(1))
    except Exception:
        pass
    return None

def level_color(l):
    return "#a0a0a0" if l is None else ("#ff4b4b" if l <= 20 else ("#ffd23c" if l <= 45 else "#50eb78"))

def load_pos():
    try:
        d = json.load(open(POS_FILE, encoding="utf-8"))
        return int(d.get("x")), int(d.get("y"))
    except Exception:
        return None

def save_pos(x, y):
    try:
        json.dump({"x": x, "y": y}, open(POS_FILE, "w", encoding="utf-8"))
    except Exception:
        pass

def toggle_autostart():
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    app_name = "UniversalBatteryWidget"
    script_path = os.path.join(os.path.expanduser("~"), "UniversalBatteryWidget.pyw")
    exe_path = f'"{sys.executable}"' if getattr(sys, "frozen", False) else f'pyw.exe -3.13 "{script_path}"'
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_ALL_ACCESS) as k:
            try:
                winreg.QueryValueEx(k, app_name)
                winreg.DeleteValue(k, app_name)
            except FileNotFoundError:
                winreg.SetValueEx(k, app_name, 0, winreg.REG_SZ, exe_path)
    except Exception:
        pass
class UniversalApp:
    def setup(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.88)
        self.root.configure(bg="#1e1e1e")
        self.frame = tk.Frame(self.root, bg="#1e1e1e", padx=8, pady=3)
        self.frame.pack()
        f = ("Segoe UI", 10, "bold")
        self.m_lbl = tk.Label(self.frame, text=f"{ICO_M} --%", font=f, fg="#a0a0a0", bg="#1e1e1e")
        self.m_lbl.pack(side="left")
        self.s_lbl = tk.Label(self.frame, text="  |  ", font=f, fg="#555555", bg="#1e1e1e")
        self.s_lbl.pack(side="left")
        self.h_lbl = tk.Label(self.frame, text=f"{ICO_H} --%", font=f, fg="#a0a0a0", bg="#1e1e1e")
        self.h_lbl.pack(side="left")
        self.root.update_idletasks()
        saved = load_pos()
        x, y = saved if saved else (self.root.winfo_screenwidth() - self.root.winfo_width() - 10, self.root.winfo_screenheight() - self.root.winfo_height() - 55)
        self.root.geometry(f"+{x}+{y}")
        self.menu = tk.Menu(self.root, tearoff=0)
        self.menu.add_command(label="Refresh", command=self.force_refresh)
        self.menu.add_command(label="Autostart On/Off", command=toggle_autostart)
        self.menu.add_command(label="Exit", command=self.close_app)
        for w in (self.frame, self.m_lbl, self.s_lbl, self.h_lbl):
            w.bind("<Button-1>", self.start_move)
            w.bind("<B1-Motion>", self.do_move)
            w.bind("<ButtonRelease-1>", self.stop_move)
            w.bind("<Button-3>", lambda e: self.menu.post(e.x_root, e.y_root))
        self.run_flag, self.m_lvl, self.h_lvl, self.g435_lvl = True, None, None, load_h_cache()
        self.g435_conn, self.next_g435, self.m_not, self.h_not, self.toast, self.busy = False, 0.0, False, False, None, False
        if G435_OK:
            threading.Thread(target=self.g435_loop, daemon=True).start()
        self.poll_all()

    def start_move(self, e):
        self._x, self._y = e.x_root - self.root.winfo_x(), e.y_root - self.root.winfo_y()

    def do_move(self, e):
        self.root.geometry(f"+{e.x_root - self._x}+{e.y_root - self._y}")

    def stop_move(self, e):
        save_pos(self.root.winfo_x(), self.root.winfo_y())

    def close_app(self):
        self.run_flag = False
        self.root.destroy()

    def show_alert(self, msg):
        try:
            winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
        except Exception:
            pass
        if self.toast:
            try:
                self.toast.destroy()
            except Exception:
                pass
        t = tk.Toplevel(self.root)
        t.overrideredirect(True)
        t.attributes("-topmost", True)
        t.attributes("-alpha", 0.94)
        t.configure(bg="#2b1818", highlightbackground="#ff4b4b", highlightthickness=1)
        l = tk.Label(t, text=msg, font=("Segoe UI", 9, "bold"), fg="#ff6b6b", bg="#2b1818", padx=10, pady=6)
        l.pack()
        l.bind("<Button-1>", lambda e: t.destroy())
        t.update_idletasks()
        rx = max(10, self.root.winfo_x() + self.root.winfo_width() - t.winfo_width())
        ry = self.root.winfo_y() - t.winfo_height() - 8
        if ry < 10:
            ry = self.root.winfo_y() + self.root.winfo_height() + 8
        t.geometry(f"+{rx}+{ry}")
        self.toast = t
        t.after(6000, lambda: t.destroy() if t.winfo_exists() else None)

    def refresh_ui(self):
        if not self.run_flag:
            return
        fh = self.g435_lvl if self.g435_conn else self.h_lvl
        self.m_lbl.config(text=f"{ICO_M} {self.m_lvl}%" if self.m_lvl is not None else f"{ICO_M} --%", fg=level_color(self.m_lvl))
        self.h_lbl.config(text=f"{ICO_H} {fh}%" if fh is not None else f"{ICO_H} --%", fg=level_color(fh))
        alerts = []
        if self.m_lvl is not None and self.m_lvl <= 15 and not self.m_not:
            self.m_not = True
            alerts.append(f"{ICO_M} {self.m_lvl}%")
        elif self.m_lvl is not None and self.m_lvl >= 20:
            self.m_not = False
        if fh is not None and fh <= 15 and not self.h_not:
            self.h_not = True
            alerts.append(f"{ICO_H} {fh}%")
        elif fh is not None and fh >= 20:
            self.h_not = False
        if alerts:
            self.show_alert(f"{ICO_W} Low battery: " + " | ".join(alerts))

    def worker(self):
        m = get_compx_mouse() or get_logitech_hidpp_mouse()
        bt_m, bt_h = get_bt_devices()
        self.m_lvl = m if m is not None else bt_m
        h = get_headsetcontrol_battery()
        self.h_lvl = h if h is not None else bt_h
        self.busy = False
        try:
            self.root.after(0, self.refresh_ui)
        except Exception:
            pass

    def poll_all(self):
        if not self.run_flag:
            return
        if not self.busy:
            self.busy = True
            threading.Thread(target=self.worker, daemon=True).start()
        self.root.after(30000, self.poll_all)

    def force_refresh(self):
        self.next_g435 = 0.0
        if not self.busy:
            self.busy = True
            threading.Thread(target=self.worker, daemon=True).start()

    def on_frame(self, frame):
        st = parse_status(frame)
        if st is None or st.connected == self.g435_conn:
            return
        self.g435_conn = st.connected
        if st.connected:
            self.next_g435 = time.time() + 5.0
        try:
            self.root.after(0, self.refresh_ui)
        except Exception:
            pass

    def g435_loop(self):
        while self.run_flag:
            p = find_g435_path()
            if not p:
                self.g435_conn = False
                try:
                    self.root.after(0, self.refresh_ui)
                except Exception:
                    pass
                time.sleep(5)
                continue
            d = None
            try:
                d = Dongle(p, on_frame=self.on_frame)
                self.next_g435 = time.time() + 2.0
                while self.run_flag:
                    if time.time() >= self.next_g435:
                        self.next_g435 = time.time() + 60.0
                        try:
                            lnk = d.headset_linked()
                            self.g435_conn = lnk
                            if lnk:
                                pct = voltage_to_percent(d.read_battery_mv())
                                self.g435_lvl = pct
                                save_h_cache(pct)
                            self.root.after(0, self.refresh_ui)
                        except DongleError:
                            self.next_g435 = time.time() + 10.0
                    d.poll(500)
            except Exception:
                time.sleep(2)
            finally:
                if d:
                    try:
                        d.close()
                    except Exception:
                        pass

app = UniversalApp()
app.setup()
app.root.mainloop()
