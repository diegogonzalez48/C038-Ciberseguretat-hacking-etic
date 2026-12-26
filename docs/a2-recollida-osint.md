# A2 · Recollida d'informació, OSINT i ciberintel·ligència

> **RA2.** Analitza la seguretat aplicant les tècniques d'una possible amenaça.
> **RA1.** Proposa solucions a ciberatacs detectats reconeixent l'origen i motius de l'atac.

!!! abstract "A2 · Recollida d'informació, OSINT i ciberintel·ligència (13 h, setmanes 4–8)"
    - **Pt2.1** Recollida passiva del domini propi i prova de transferència de zona contra el DNS de 0375.
    - **Pt2.2** Escaneig i enumeració de la VLAN del laboratori amb Nmap.
    - **Pt2.3** Ciberinvestigació OSINT sobre l'organització fictícia i informe d'exposició.
    - **Pt2.4** Fitxa de ciberintel·ligència d'un incident publicat i web no indexada.
    - **D2** Documentació en Markdown al repositori Git.

## 1. Recollida passiva i activa

| Tipus | Toca l'objectiu? | Exemples | Risc legal |
| --- | --- | --- | --- |
| **Passiva** | No | whois, DNS públic, registres de certificats, cercadors, xarxes socials | Baix, però s'han de respectar les dades personals |
| **Activa** | Sí | Escaneig de ports, enumeració de serveis, transferència de zona | Requereix autorització |

## 2. Recollida passiva

```bash
whois empresa.lab                     # registrador, dates, servidors de noms
dig empresa.lab ANY +noall +answer    # registres publicats
dig empresa.lab MX +short; dig empresa.lab TXT +short   # correu, SPF, DMARC
theHarvester -d empresa.lab -b crtsh  # subdominis a partir de certificats
```

- **Certificate Transparency** (crt.sh): cada certificat TLS públic queda registrat i revela subdominis.
- **Shodan** i **Censys** indexen serveis exposats a Internet; al curs només es consulten, sobre el teu domini.
- **Google dorks**: operadors com `site:`, `filetype:` o `intitle:` per trobar documents publicats per error.

### Transferència de zona (AXFR)

```bash
dig @10.70.0.40 empresa.lab AXFR
```

Si el servidor la permet a qualsevol, regala tot l'inventari de noms. Amb `allow-transfer` i TSIG
(MP08 A1 i C037) ha de respondre `Transfer failed`. Documenta el resultat com a troballa o com a control verificat.

## 3. Escaneig i enumeració amb Nmap

```bash
sudo nmap -sn 10.70.0.0/24                         # descobriment d'equips
sudo nmap -sS -p- --min-rate 2000 10.70.0.10       # tots els ports TCP (SYN)
sudo nmap -sU --top-ports 50 10.70.0.10            # ports UDP principals
sudo nmap -sV -sC -O -p 21,22,80,139,445 10.70.0.10 -oA meta2   # versions, scripts per defecte i sistema
```

| Opció | Què fa |
| --- | --- |
| `-sS` | Escaneig SYN (mig obert): no completa la connexió |
| `-sT` | Connexió TCP completa (sense privilegis) |
| `-sU` | UDP: lent, perquè la manca de resposta és ambigua |
| `-sV` / `-O` | Detecció de versions i de sistema operatiu |
| `-sC` | Scripts NSE de la categoria `default` |
| `-oA` | Desa el resultat en tots els formats (normal, XML, grepable) |

Estats d'un port: `open`, `closed`, `filtered` (un tallafoc no respon), `open|filtered` (típic d'UDP).

### Enumeració de serveis

```bash
enum4linux-ng -A 10.70.0.10            # SMB: usuaris, recursos compartits, política de contrasenyes
snmpwalk -v2c -c public 10.70.0.10     # SNMP amb comunitat per defecte
nmap --script smtp-enum-users -p25 10.70.0.10
curl -sI http://10.70.0.10/            # capçaleres HTTP: servidor i versions
```

## 4. Ciberinvestigació (OSINT)

L'**OSINT** (*Open Source Intelligence*) obté informació de fonts obertes: webs, xarxes socials, registres
públics, documents i les seves **metadades**.

!!! danger "Només sobre l'organització fictícia"
    Al curs, la ciberinvestigació es fa sobre l'organització i les identitats fictícies que prepara el
    professorat. Investigar persones reals sense base legal vulnera el RGPD i pot ser delicte.

Metodologia: planificar (què cal saber) → recollir → processar → analitzar → informar.

```bash
exiftool document.pdf          # autor, programari, dates i, a vegades, rutes internes
spiderfoot -l 127.0.0.1:5001   # interfície web per automatitzar consultes OSINT
```

Casos d'ús legítims: avaluar l'exposició d'una empresa a l'enginyeria social, investigar un cas de
ciberassetjament (amb els cossos policials), verificar la identitat d'un perfil fraudulent.

!!! tip "Una font oberta que s'oblida: la història de Git"
    Material opcional. Un secret esborrat d'un repositori continua als commits anteriors. Al [lab 1 de Git segur](https://diegogonzalez48.github.io/Git-Segur/labs/lab1-clau/) el busques i el treus d'un repositori inventat, i al [lab 2](https://diegogonzalez48.github.io/Git-Segur/labs/lab2-heretat/) revises un repositori amb deu errors.
    Es fan al teu equip, sense Internet. Provar una clau trobada en un repositori d'altri és accedir a un sistema sense permís.

## 5. Ciberintel·ligència

La **intel·ligència d'amenaces** (CTI) transforma dades sobre atacs en coneixement per decidir.

- **Cicle d'intel·ligència**: direcció, recollida, processament, anàlisi, difusió i retroalimentació.
- **Nivells**: estratègica (direcció), operacional (campanyes), tàctica (TTP) i tècnica (indicadors).
- **Indicadors de compromís (IoC)**: resums de fitxers, adreces IP, dominis, URL, claus de registre.
- **Piràmide del dolor** (David Bianco): canviar un resum o una IP no costa res a l'atacant; canviar les seves
  **TTP** (tàctiques, tècniques i procediments) sí. Per això ATT&CK és més útil que una llista d'IP.

Fonts: avisos de **CCN-CERT**, **INCIBE-CERT**, l'**Agència de Ciberseguretat de Catalunya**, **CISA** (inclòs
el catàleg KEV) i **ENISA**. Plataformes per compartir: **MISP** i **OpenCTI**.

## 6. Web no indexada

| Capa | Què és | Exemple |
| --- | --- | --- |
| Web superficial | Indexada pels cercadors | Pàgines públiques |
| Web profunda | No indexada: requereix sessió o no té enllaços | Correu, banca, intranets |
| Web fosca | Només accessible amb programari específic (Tor, I2P) | Serveis `.onion` |

**Tor** encamina el trànsit per tres relés amb xifratge per capes (*onion routing*), de manera que cap relé
coneix alhora l'origen i el destí. Té usos legítims (periodistes, dissidents, mitjans com la BBC o ProPublica
publiquen versions `.onion`) i il·legítims (mercats il·legals, fòrums de filtracions, grups de ransomware).

**Riscos**: estafes, programari maliciós, contingut il·legal, exposició a investigacions policials. Al curs la
web fosca es treballa amb una demostració del professorat; **no s'hi navega des del laboratori**.

## Autoavaluació

??? question "Per què una transferència de zona oberta és una vulnerabilitat?"
    Perquè revela tots els noms i adreces de la zona, és a dir, l'inventari d'objectius, sense haver d'endevinar-los.

??? question "Què vol dir que un port surti com a filtered?"
    Que no hi ha resposta o arriba un error ICMP: probablement un tallafoc descarta els paquets.

??? question "Per què les TTP són més valuoses que les IP en ciberintel·ligència?"
    Perquè l'atacant canvia fàcilment d'IP o de fitxer, però canviar la manera de treballar li costa molt (piràmide del dolor).

??? question "Quina diferència hi ha entre web profunda i web fosca?"
    La profunda no està indexada però s'hi accedeix amb un navegador normal (amb sessió); la fosca necessita programari específic com Tor.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 2d Recull informació tècnica (sistemes, serveis, infraestructures i altres). | 1, 2, 3 |
| 1d* Realitza una ciberinvestigació per trobar l'origen (sobre identitats fictícies del laboratori). | 4 |
| 1e* Aplica tècniques de ciberintel·ligència per cercar i relacionar els atacants (IoC, ATT&CK, fonts dels CERT). | 5 |
| 1f Coneix la web no indexada amb els seus riscos i conseqüències. | 6 |
