# A3 · Anàlisi de vulnerabilitats i auditoria de protocols

> **RA2.** Analitza la seguretat aplicant les tècniques d'una possible amenaça.

!!! abstract "A3 · Anàlisi de vulnerabilitats i auditoria de protocols (12 h, setmanes 9–12)"
    - **Pt3.1** Greenbone i Nuclei contra Metasploitable i un servidor de 0375; verificació manual i priorització.
    - **Pt3.2** Auditoria de Telnet, SNMPv1/v2c i HTTP als equips fora de suport, amb captures.
    - **Pt3.3** Auditoria de la configuració per defecte del DIR-882 amb OpenWrt i de les regles del tallafoc.
    - **D3** Informe d'anàlisi de vulnerabilitats. **PP1 i Q1** a la setmana 12.

## 1. Vocabulari

| Terme | Significat |
| --- | --- |
| **Vulnerabilitat** | Debilitat que un atacant pot aprofitar |
| **Amenaça** | Qui o què pot aprofitar-la |
| **Risc** | Probabilitat × impacte |
| **CVE** | Identificador públic d'una vulnerabilitat concreta (`CVE-2024-3094`) |
| **CWE** | Tipus de debilitat (`CWE-89` injecció SQL) |
| **CVSS 4.0** | Puntuació de gravetat de 0 a 10 (FIRST) |
| **EPSS** | Probabilitat estimada que s'exploti en els propers 30 dies |
| **KEV** | Catàleg de CISA de vulnerabilitats **explotades activament** |

Bases de dades: **CVE** (programa CVE), **NVD** (NIST, amb CVSS), **EUVD** (base europea d'ENISA).

!!! tip "Com prioritzar"
    Una vulnerabilitat a KEV o amb EPSS alt en un servei exposat va abans que una amb CVSS 9 en un servei intern
    sense accés. La puntuació CVSS mesura la gravetat, no el risc per a la teva organització.

## 2. Escàners de vulnerabilitats

| Eina | Tipus | Notes |
| --- | --- | --- |
| Greenbone Community Edition (OpenVAS) | Escàner de xarxa amb milers de proves | Interfície web, informes; pot fer proves autenticades |
| Nuclei | Plantilles YAML per a web i serveis | Ràpid, comunitat molt activa |
| Nikto | Servidors web | Configuracions i fitxers perillosos coneguts |
| Nmap NSE | Scripts `vuln` | Complement puntual |

```bash
nuclei -u http://10.70.0.40 -severity medium,high,critical -o nuclei.txt
nikto -h http://10.70.0.40
sudo nmap --script vuln -p 21,22,80,445 10.70.0.10
```

**Escaneig autenticat**: amb credencials, l'escàner llegeix versions de paquets i configuracions; troba moltes
més vulnerabilitats i dona menys falsos positius.

### Falsos positius i negatius

- **Fals positiu**: l'escàner informa d'una vulnerabilitat que no hi és (per exemple, per la versió del
  *banner* quan la distribució ja hi ha aplicat el pedaç, cas habitual a Ubuntu i AlmaLinux).
- **Fals negatiu**: n'hi ha una i no la detecta.

Cada troballa important es **verifica a mà** abans de posar-la a l'informe.

## 3. Auditoria de protocols insegurs

Als equips fora de suport de la topologia aïllada (VLAN 701):

```bash
sudo tcpdump -i eth0 -w telnet.pcap port 23         # i inicia una sessió Telnet al switch
onesixtyone -c /usr/share/seclists/Discovery/SNMP/common-snmp-community-strings.txt 10.70.1.2
snmpwalk -v2c -c public 10.70.1.2 system
```

A Wireshark, *Follow TCP Stream* sobre Telnet mostra l'usuari i la contrasenya; a SNMPv1/v2c la comunitat
viatja en clar. La recomanació és SSHv2 i SNMPv3 amb `authPriv`, que ja configura 0370.

| Protocol insegur | Problema | Alternativa |
| --- | --- | --- |
| Telnet | Credencials i sessió en clar | SSHv2 |
| SNMPv1/v2c | Comunitat en clar, sovint `public`/`private` | SNMPv3 authPriv |
| HTTP | Sessió i formularis en clar | HTTPS amb TLS 1.2/1.3 |
| FTP | Credencials en clar | SFTP o FTPS |
| WEP | Xifratge trencat | WPA3 (o WPA2-AES amb clau robusta) |

## 4. Configuració per defecte i tallafocs

### DIR-882 amb OpenWrt

Revisa: contrasenya de `root` (OpenWrt arrenca sense), LuCI i SSH escoltant a la interfície WAN, versió
(la sèrie 25.12 és la que té actualitzacions de seguretat), serveis innecessaris i Wi-Fi obert per defecte.

```bash
sudo nmap -sS -sV -p- 10.70.1.1          # des de la LAN i des de la WAN
```

### Regles del tallafoc

Una auditoria de tallafoc compara la **política documentada** amb el **comportament real**: des de cada zona
(verda, taronja, Internet simulada) s'escanegen les altres i s'anota què passa. Tot el que no està a la política
i és accessible és una troballa.

## 5. Informe d'anàlisi de vulnerabilitats

Estructura mínima: resum executiu (per a direcció), abast i metodologia, taula de troballes (identificador,
servei, CVE/CWE, CVSS, EPSS/KEV, evidència, recomanació) i pla de correcció prioritzat.

## Autoavaluació

??? question "Per què un escàner pot marcar com a vulnerable un servidor Ubuntu actualitzat?"
    Perquè compara la versió del banner i Ubuntu aplica pedaços de seguretat sense canviar la versió principal (backporting): és un fals positiu típic.

??? question "Què indica que una CVE sigui al catàleg KEV?"
    Que s'ha observat explotació activa al món real: cal prioritzar-la.

??? question "Com demostres que SNMPv2c és insegur?"
    Amb una captura on la comunitat apareix en clar, o endevinant-la amb un diccionari.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 2c* Comprova els protocols de seguretat (Telnet, SNMPv1/v2c, HTTP, configuracions per defecte, tallafoc). | 3, 4 |
| 2e Analitza les vulnerabilitats (sistemes, serveis, infraestructures i altres). | 1, 2, 5 |
| 2h* Interpreta documentació professional en llengua anglesa. | 2 (documentació de Greenbone, Nuclei i CVSS) |
