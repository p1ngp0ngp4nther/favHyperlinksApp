import json
import os
import shutil
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import tkinter as tk
from tkinter import messagebox, simpledialog

JSON_FILE = "links.json"
PORT = 8765


class ActionHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/delete"):
            query = parse_qs(urlparse(self.path).query)
            try:
                row = int(query.get("row", [0])[0])
                col = int(query.get("col", [0])[0])
                if delete_and_shift(row, col):
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(b"OK")
                else:
                    self.send_response(500)
                    self.end_headers()
            except Exception:
                self.send_response(400)
                self.end_headers()
            return
        return super().do_GET()


def delete_and_shift(row_idx, col_idx):
    try:
        data = load_links()
        # Alle folgenden Links in der Zeile nach links verschieben
        for c in range(col_idx, 19):
            current_key = f"{row_idx}_{c}"
            next_key = f"{row_idx}_{c+1}"
            if next_key in data:
                data[current_key] = data[next_key]
            else:
                if current_key in data:
                    del data[current_key]
                break
        # Letzten Platz in der Reihe löschen, falls er belegt war
        last_key = f"{row_idx}_19"
        if col_idx == 19 and last_key in data:
            del data[last_key]

        save_links(data)
        return True
    except Exception as e:
        print(f"Fehler beim Löschen: {e}")
        return False


def start_server():
    server = HTTPServer(("127.0.0.1", PORT), ActionHandler)
    server.serve_forever()


def load_links():
    if not os.path.exists(JSON_FILE):
        if os.path.exists("links.example.json"):
            shutil.copy("links.example.json", JSON_FILE)
        else:
            return {}
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_links(data):
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def process_url(url):
    url = url.strip()
    if not url.startswith("http"):
        return

    row = simpledialog.askinteger(
        "Zeile wählen",
        f"URL erkannt:\n{url[:50]}...\n\nIn welche Zeile (1-10) soll der Link?",
        minvalue=1,
        maxvalue=10,
    )
    if row is None:
        return

    caption = simpledialog.askstring(
        "Abkürzung", "Kurze Beschriftung für den Button (z.B. MAIL, NEWS):"
    )
    if not caption:
        return

    data = load_links()
    row_idx = row - 1

    # Nächsten freien Platz in dieser Zeile suchen (Spalte 0 bis 19)
    placed = False
    for col in range(20):
        key = f"{row_idx}_{col}"
        if key not in data or not data[key].get("url"):
            data[key] = {"caption": caption.upper(), "url": url}
            placed = True
            break

    if placed:
        save_links(data)
        status_label.config(text=f"Gespeichert: {caption.upper()} (Zeile {row})")
    else:
        messagebox.showwarning("Zeile voll", f"Zeile {row} hat bereits 20 Links!")


def on_text_change(event):
    content = drop_entry.get().strip()
    if content.startswith("http"):
        drop_entry.delete(0, tk.END)
        # Kurz verzögern, damit das Drop-Event sauber abschließt
        root.after(100, lambda: process_url(content))


# Lokalen Webserver im Hintergrund starten
threading.Thread(target=start_server, daemon=True).start()

# GUI einrichten
root = tk.Tk()
root.title("Link Dropper")
root.geometry("300x110")
root.attributes("-topmost", True)  # Immer im Vordergrund

tk.Label(
    root, text="Firefox-Tab hier hineinziehen\n(oder URL einfügen):", pady=5
).pack()

drop_entry = tk.Entry(root, width=35, justify="center")
drop_entry.pack(pady=5)
drop_entry.bind("<KeyRelease>", on_text_change)
drop_entry.bind("<<Paste>>", lambda e: root.after(50, lambda: on_text_change(e)))

btn_open = tk.Button(
    root,
    text="Dashboard im Browser öffnen",
    command=lambda: webbrowser.open(f"http://127.0.0.1:{PORT}/index.html"),
)
btn_open.pack(pady=2)

status_label = tk.Label(root, text="Bereit", fg="green", font=("sans-serif", 8))
status_label.pack()

root.mainloop()
