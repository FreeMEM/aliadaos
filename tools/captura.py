#!/usr/bin/env python3
"""Arranca AliadaOS en QEMU, sin ventana, entra con la cuenta de prueba y deja capturas en Full HD.

Uso: DASHOS=ruta tools/captura.py CARPETA

Antes, `tools/componer.sh`. DASHOS es la misma copia de DashOS. Capturas: 1-entrada, 2-escritorio y 3-shell (con lo que dice `Version`).
Sale con 1 si no llega a alguna. La cuenta de prueba la pone el disco de DashOS: no va en un sistema para instalar.
"""
import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DASHOS = os.path.abspath(os.environ["DASHOS"])
ANCHO, ALTO = 1920, 1080
ESPECIALES = {" ": ("spc",), "-": ("slash",), ".": ("dot",), ":": ("shift", "dot")}


class Maquina:
    def __init__(self, qmp, serie):
        self.serie = serie
        hasta = time.time() + 600       # antes de QEMU se compila el cargador
        while True:
            self.s = socket.socket(socket.AF_UNIX)
            try:
                self.s.connect(qmp)
                break
            except OSError:
                if time.time() > hasta:
                    raise SystemExit("captura: QEMU no arranca")
                time.sleep(0.5)
        self.f = self.s.makefile("rwb")
        self.f.readline()
        self.orden("qmp_capabilities")

    def orden(self, nombre, **args):
        self.f.write(json.dumps({"execute": nombre, **({"arguments": args} if args else {})}).encode() + b"\n")
        self.f.flush()
        while True:
            r = json.loads(self.f.readline())
            if "error" in r:
                raise SystemExit(f"captura: QMP {nombre}: {r['error']}")
            if "return" in r:
                return

    def texto(self):
        try:
            with open(self.serie, errors="replace") as f:
                return re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", f.read())
        except OSError:
            return ""

    def esperar(self, patron, segundos):
        hasta = time.time() + segundos
        while time.time() < hasta:
            m = re.findall(patron, self.texto())
            if m:
                return m[-1]
            time.sleep(0.25)
        return None

    def tecla(self, *nombres):
        self.orden("send-key", keys=[{"type": "qcode", "data": n} for n in nombres])
        time.sleep(0.15)

    def teclear(self, t, intro=True):
        for c in t:
            self.tecla(*(ESPECIALES.get(c) or (("shift", c.lower()) if c.isupper() else (c,))))
        if intro:
            self.tecla("ret")

    def ir(self, x, y):
        self.orden("input-send-event", events=[
            {"type": "abs", "data": {"axis": e, "value": int(v * 32767 / (t - 1))}} for e, v, t in (("x", x, ANCHO), ("y", y, ALTO))])
        time.sleep(0.2)

    def clic(self, x, y):
        self.ir(x, y)
        for baja in (True, False):
            self.orden("input-send-event", events=[{"type": "btn", "data": {"down": baja, "button": "left"}}])
            time.sleep(0.1)

    def capturar(self, ruta, espera):
        time.sleep(espera)
        self.orden("screendump", filename=ruta, format="png")
        print("captura:", ruta)


def guion(m, carpeta):
    def foto(nombre, espera=3):
        m.capturar(os.path.join(carpeta, nombre + ".png"), espera)

    if not m.esperar(r"\[guardian\] pantalla de entrada pintada", 300):
        foto("0-sin-entrada", 0)
        return "no llega a la pantalla de entrada"
    foto("1-entrada")
    m.teclear("Ana")
    time.sleep(0.5)
    m.teclear("clave de Ana")
    if not m.esperar(r"\[guardian\] entra Ana", 60):
        foto("1b-no-entra", 0)
        return "no entra"
    boton = m.esperar(r"\[barra\] botones: lanzador en \((\d+), (\d+)\)", 60)
    m.ir(ANCHO - 40, ALTO // 2)
    foto("2-escritorio", 10)
    if not boton:
        return "la barra no sale"
    m.clic(*map(int, boton))
    if not m.esperar(r"\[barra\] lanzador abierto", 15):
        return "el lanzador no se abre"
    m.teclear("shell", intro=False)
    time.sleep(2)
    m.tecla("ret")
    if not m.esperar(r"\[shell\] menús de la ventana", 60):
        foto("3-sin-shell", 0)
        return "el Shell no se abre"
    time.sleep(3)
    m.teclear("Version")
    m.ir(ANCHO - 40, ALTO // 2)
    foto("3-shell", 4)
    return None


def main():
    carpeta = os.path.abspath(sys.argv[1])
    os.makedirs(carpeta, exist_ok=True)
    build = os.path.join(AQUI, "build")
    trabajo = "target/distro"
    with tempfile.TemporaryDirectory() as tmp:
        qmp = os.path.join(tmp, "qmp")
        # El guion de DashOS borra y rehace su carpeta: la serie de otra vez no cuenta.
        serie = os.path.join(DASHOS, "kernel", trabajo, "serie.txt")
        if os.path.exists(serie):
            os.remove(serie)
        entorno = {**os.environ, "COMPUESTO": os.path.join(build, "aliadaos-pc.sys"), "DISCO": os.path.join(build, "aliadaos-pc.img"),
                   "CARPETA_X86": trabajo, "VENTANA": "none", "AUDIO": "none", "QMP": qmp, "PANTALLA": f"{ANCHO}x{ALTO}"}
        if os.path.exists("/dev/kvm"):
            entorno["ACCEL"] = "kvm"
        p = subprocess.Popen([os.path.join(DASHOS, "tools", "qemu_x86_a_mano.sh")], env=entorno, start_new_session=True)
        try:
            mal = guion(Maquina(qmp, serie), carpeta)
        finally:
            try:
                os.killpg(p.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            p.wait()
        if os.path.exists(serie):
            with open(serie, "rb") as a, open(os.path.join(carpeta, "serie.txt"), "wb") as b:
                b.write(a.read())
    if mal:
        raise SystemExit(f"captura: {mal}")


main()
