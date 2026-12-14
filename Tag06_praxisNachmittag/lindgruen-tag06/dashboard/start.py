"""Baut das Dashboard, startet den lokalen Server und öffnet den Browser.

Wird von start-mac.command und start-windows.bat aufgerufen.
"""
import socket
import subprocess
import sys
import threading
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PROJEKT = Path(__file__).resolve().parent.parent


def belegt(port):
    try:
        with socket.create_connection(("localhost", port), timeout=0.3):
            return True
    except OSError:
        return False


def oeffnen(adresse):
    # Auf dem Mac Safari, sonst der Standardbrowser
    if sys.platform != "darwin" or subprocess.run(["open", "-a", "Safari", adresse]).returncode:
        webbrowser.open(adresse)


if subprocess.run([sys.executable, str(PROJEKT / "dashboard" / "bauen.py")]).returncode:
    sys.exit("Das Dashboard konnte nicht gebaut werden. Die Meldung oben nennt den Grund.")

port = next((p for p in range(8000, 8050) if not belegt(p)), None)
if port is None:
    sys.exit("Kein freier Port zwischen 8000 und 8049 gefunden.")

server = ThreadingHTTPServer(("127.0.0.1", port), partial(SimpleHTTPRequestHandler, directory=str(PROJEKT)))
adresse = f"http://localhost:{port}/"
print(f"Dashboard: {adresse}\nBeenden: Strg+C (Mac: Ctrl+C) oder dieses Fenster schließen.", flush=True)
threading.Timer(0.5, oeffnen, [adresse]).start()
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer beendet.")
