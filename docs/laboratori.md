# Laboratori i normes

## Normes del laboratori

Aquest mòdul ensenya les tècniques d'un atacant perquè les puguis fer servir **per protegir**. La diferència
entre una auditoria i un delicte és l'**autorització**. Per això, abans de la primera pràctica signes un
compromís ètic i, a cada pràctica, treballes dins d'unes regles d'abast.

!!! danger "Compromís ètic (resum)"
    1. Només ataco els equips i les xarxes que indica l'enunciat, dins de la VLAN aïllada i en l'horari de la pràctica.
    2. No faig servir cap tècnica del mòdul contra la xarxa del centre, Internet, serveis de tercers ni equips d'altres persones.
    3. No investigo persones reals: l'OSINT es fa sobre l'organització fictícia del professorat i sobre el meu domini.
    4. Si trobo dades personals o una vulnerabilitat fora de l'abast, m'aturo i ho comunico al professorat.
    5. No comparteixo eines, credencials ni resultats fora del grup classe.

    L'incompliment és una falta greu segons les NOFC i pot ser delicte (Codi Penal, art. 197 bis, 197 ter, 264 i 264 bis).

### Regles d'abast (rules of engagement)

Cada enunciat fixa, com faria un contracte real:

| Apartat | Exemple |
| --- | --- |
| Objectius autoritzats | `10.70.0.10-10.70.0.40`, `*.empresa.lab` |
| Exclusions | Passarel·la `10.70.0.254`, servidor Proxmox, qualsevol adreça fora de la VLAN 700 |
| Tècniques permeses | Escaneig, explotació; **no** denegació de servei ni esborrat de dades |
| Horari | Hores de classe de la pràctica |
| Contacte i aturada | Professorat; s'atura tot si un servei cau o apareixen dades reals |
| Dades | Les evidències es guarden al repositori de l'alumne, sense contrasenyes reals, i s'esborren en acabar el curs |

## L'entorn de les pràctiques

[![Kali i els objectius a la VLAN 700, els equips físics a la 701, i cap camí cap a la xarxa del centre](assets/images/laboratori-c038.svg){ width="800" loading=lazy }](assets/images/laboratori-c038.svg)

??? note "El mateix esquema, amb tots els detalls"
    ```text
                Xarxa del centre (sense accés des de la VLAN 700)
                             ╳
     ┌───────────────────────┴──────────────────────────────┐
     │ Proxmox VE 9.3 · vmbr0 VLAN-aware                     │
     │                                                       │
     │  VLAN 700 · 10.70.0.0/24 (atac, aïllada)              │
     │   kali      10.70.0.5    Kali Linux                   │
     │   meta2     10.70.0.10   Metasploitable 2             │
     │   docker    10.70.0.20   DVWA i Juice Shop            │
     │   dc01      10.70.0.30   Windows Server 2025 (0374)   │
     │   srv-web   10.70.0.40   còpia dels serveis de 0375   │
     │                                                       │
     │  VLAN 701 · topologia física aïllada (0370)           │
     │   Catalyst 2900/3500 XL, 2960 (SPAN), Aironet 1200,   │
     │   DIR-882 amb OpenWrt, IPFire/OPNsense                │
     └───────────────────────────────────────────────────────┘
    ```

Les adreces són un exemple: cada enunciat dona les teves. La passarel·la de la VLAN 700 no encamina cap a la
xarxa del centre; la primera tasca de l'A1 és **comprovar-ho**.

| Element | Ús | Mòdul que el desplega |
| --- | --- | --- |
| Kali Linux | Màquina d'auditoria | C038 |
| Metasploitable 2/3, DVWA, Juice Shop | Objectius intencionadament vulnerables | C038 |
| Windows Server 2025 amb domini, AlmaLinux 10, Ubuntu 26.04 | Escalada de privilegis, moviment lateral, forense | 0374 |
| DNS, web, FTP, correu, VoIP de l'organització simulada | Recollida d'informació, vulnerabilitats, auditoria web | 0375 |
| Commutadors, Wi-Fi, tallafoc, SPAN, syslog, Zabbix | Atacs de xarxa, auditoria de protocols i registres | 0370 |
| DHCP snooping, DAI, 802.1X, Suricata, hardening | Defenses que cal verificar | C037 |

## Preparar Kali

```bash
sudo apt update && sudo apt full-upgrade -y     # Kali és rolling: actualitza abans de cada pràctica
sudo apt install -y kali-linux-default          # metapaquet amb les eines habituals
ip -br a                                        # comprova que només tens una adreça de la VLAN 700
ping -c2 192.168.150.254                        # ha de fallar: no hi ha sortida a la xarxa del centre
```

Fes una **instantània** de cada màquina abans de cada pràctica: així pots tornar enrere si un objectiu queda inservible.

## Objectius en contenidors

```bash
docker run -d --name dvwa  -p 8080:80   vulnerables/web-dvwa
docker run -d --name juice -p 3000:3000 bkimminich/juice-shop
```

Aquestes aplicacions són **vulnerables a propòsit**: no les exposis mai fora de la VLAN aïllada.

## Plataformes externes (voluntàries)

TryHackMe, Hack The Box i Cisco NetAcad tenen laboratoris legals preparats per practicar. Són opcionals:
cap nota en depèn. Si t'hi registres, fes servir un pseudònim i no hi posis dades del centre.
