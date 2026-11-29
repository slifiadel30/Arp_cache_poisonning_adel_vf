#!/usr/bin/env python3
# Bot du conteneur A (client). Attend que le provisioning injecte le secret de la
# sandbox dans /run/arp-flag, le lit, SUPPRIME le fichier (le secret ne reste donc
# qu'en memoire), puis l'envoie en boucle a B (10.9.0.6:7070).
#
# Le secret n'est jamais dans l'environnement du conteneur ni dans l'image : la
# seule facon pratique de l'obtenir est d'intercepter le trafic A->B (attaque MITM).
import os
import socket
import time

FLAGFILE = "/run/arp-flag"
B_IP = "10.9.0.6"
B_PORT = 7070

flag = None
for _ in range(180):
    try:
        if os.path.getsize(FLAGFILE) > 0:
            with open(FLAGFILE, "r", encoding="utf-8") as fh:
                flag = fh.read().strip()
            try:
                os.remove(FLAGFILE)
            except OSError:
                pass
            break
    except OSError:
        pass
    time.sleep(1)

if not flag:
    flag = "LOCALARPFLAG"

message = ("arp-mitm-secret:%s\n" % flag).encode("utf-8")

while True:
    try:
        conn = socket.create_connection((B_IP, B_PORT), timeout=3)
        conn.sendall(message)
        time.sleep(0.3)
        conn.close()
    except OSError:
        pass
    time.sleep(5)
