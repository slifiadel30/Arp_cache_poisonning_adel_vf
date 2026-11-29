SEED ARP Cache Poisoning Attack Lab - CyberRangeCZ
==================================================

Vous etes sur la VM. Les trois machines du TP sont des conteneurs Docker :

  A-10.9.0.5     client  (10.9.0.5)   -- serveur telnet + bot
  B-10.9.0.6     serveur (10.9.0.6)   -- serveur telnet + puits TCP (7070)
  M-10.9.0.105   ATTAQUANT (10.9.0.105) -- c'est vous (scapy installe)

Ouvrir un shell sur une machine
-------------------------------
  docker ps                              # lister les conteneurs
  docker exec -it M-10.9.0.105 bash      # shell sur l'attaquant M
  docker exec -it A-10.9.0.5   bash      # shell sur A (pour observer arp -n)
  docker exec -it B-10.9.0.6   bash      # shell sur B

Verifier un cache ARP (sur A ou B)
----------------------------------
  arp -n
  arp -d 10.9.0.6            # supprimer une entree (scenarios de la tache 1)

Tache 1 : empoisonnement du cache ARP (depuis M, avec scapy)
------------------------------------------------------------
  Objectif : faire croire a A que 10.9.0.6 (B) est a la MAC de M.
  Trois methodes a tester (requete / reponse / ARP gratuit).
  Ecrivez vos scripts dans /volumes sur M (partage avec la VM) :
    docker exec -it M-10.9.0.105 bash
    cd /volumes && nano poison.py && python3 poison.py

Taches 2 et 3 : MITM (telnet puis netcat) entre A et B
------------------------------------------------------
  Empoisonnez A ET B, activez le routage sur M (sysctl net.ipv4.ip_forward=1),
  puis lancez un programme sniff-and-spoof (scapy) sur M.

Flag (capture du secret A -> B)
-------------------------------
  Un bot sur A envoie en continu un secret a B sur le port TCP 7070.
  Empoisonnez A et B, activez le routage sur M, et capturez ce trafic
  (ex. tcpdump -i eth0 -nA 'tcp port 7070' sur M, ou un sniff scapy).
  Le secret a la forme  arp-mitm-secret:XXXXXXXX  -- soumettez la partie XXXX.
  Chaque etudiant a son propre secret.
