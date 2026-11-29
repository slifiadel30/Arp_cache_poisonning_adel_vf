# SEED Lab — ARP Cache Poisoning Attack (CyberRangeCZ)

Adaptation auto-évaluable du [SEED Lab « ARP Cache Poisoning Attack »](https://seedsecuritylabs.org/Labs_20.04/Networking/ARP_Attack/)
pour la plateforme CyberRangeCZ.

## Scénario

Une seule VM (`seed`) héberge trois conteneurs sur un même LAN
(bridge Docker `10.9.0.0/24`) :

| Machine | IP | Rôle |
|-|-|-|
| Host A | `10.9.0.5` | client (serveur telnet + bot qui envoie un secret à B) |
| Host B | `10.9.0.6` | serveur (telnet + puits TCP) |
| Host M | `10.9.0.105` | **l'attaquant** — c'est vous |

L'élève se connecte à la VM (compte `seed` / `dees`), joue le rôle de M avec
`docker exec`, et mène l'attaque d'empoisonnement de cache ARP décrite dans le
SEED Lab (requête, réponse, ARP gratuit), puis le **MITM** sur le trafic A↔B.

## Notation

- **Observation** : valeurs que l'on n'obtient qu'en réalisant l'attaque
  (p. ex. la MAC de M injectée dans le cache ARP de A).
- **QCM** auto-évaluables pour les questions conceptuelles (réponse = lettre).
- **Flag unique par sandbox** : un bot sur A envoie en continu un secret à B
  (TCP 7070). Sur un bridge Docker (commutateur), M ne voit ce trafic qu'après
  avoir empoisonné les caches ARP de A et B et activé le routage. Le secret ne
  vit qu'en mémoire du bot et sur le fil : on le capture via le MITM.

## Déploiement

1. **Sandboxes → Definition** : URL de ce dépôt, branche `main`.
2. **Pool** de taille 1 pour tester, puis *Allocate*.
3. **Trainings → Definition** : importer `training.json`.

> Les tests d'intégration (branche `verification`) montent la pile, injectent un
> flag, **réalisent l'attaque complète depuis M et vérifient la capture**.

## Licence

Contenu pédagogique : CC BY-NC-SA 4.0 (voir `ATTRIBUTION.txt`). Structure
technique : MIT (voir `LICENSES/`).
