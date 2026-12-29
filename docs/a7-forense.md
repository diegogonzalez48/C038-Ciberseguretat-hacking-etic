# A7 · Anàlisi forense i resposta a incidents

> **RA1.** Proposa solucions a ciberatacs detectats reconeixent l'origen i motius de l'atac.

!!! abstract "A7 · Anàlisi forense i resposta a incidents (11 h, setmanes 28–31)"
    - **Pt7.1** Adquisició de memòria i disc de les màquines atacades, resums SHA-256 i cadena de custòdia.
    - **Pt7.2** Anàlisi de memòria amb Volatility 3 i de disc amb Autopsy.
    - **Pt7.3** Anàlisi de registres i línia de temps.
    - **D7** Informe forense amb línia de temps, causa arrel i tècniques d'ATT&CK.

Aquesta activitat tanca el cicle porpra: s'investiguen les evidències que han deixat els atacs de l'[A6](a6-explotacio.md).

## 1. Resposta a incidents

El cicle de resposta (NIST SP 800-61) té sis fases: **preparació, detecció i anàlisi, contenció, eradicació,
recuperació i lliçons apreses**. L'anàlisi forense dona suport a la detecció i l'anàlisi, i a la justificació
de les decisions.

## 2. Adquisició d'evidències

Dues regles governen l'adquisició:

- **Ordre de volatilitat**: es recull primer el que desapareix abans. Memòria i estat de xarxa → disc → còpies.
- **Cadena de custòdia**: qui, què, quan i com s'ha recollit cada evidència, perquè sigui fiable.

```bash
sha256sum memoria.lime disc.img > evidencies.sha256   # resum per demostrar integritat
```

Es treballa sempre sobre una **còpia** verificada, no sobre l'original. Al laboratori, les instantànies de
Proxmox fan de font de l'adquisició.

| Font | Eina |
| --- | --- |
| Memòria RAM (Linux) | LiME |
| Memòria RAM (Windows) | WinPmem |
| Disc | Imatge de la instantània de Proxmox, The Sleuth Kit |

## 3. Anàlisi de memòria

**Volatility 3** analitza un bolcat de memòria: processos en execució, connexions de xarxa, ordres executades,
biblioteques injectades i artefactes que no queden al disc. És la via per detectar programari maliciós que
només viu a la memòria.

| Pregunta | Tipus de connector |
| --- | --- |
| Quins processos hi havia? | `windows.pslist`, `linux.pslist` |
| Quines connexions de xarxa? | `windows.netscan` |
| Hi ha injecció de codi? | `windows.malfind` |

## 4. Anàlisi de disc i de registres

Amb **Autopsy** / **The Sleuth Kit**: sistema de fitxers, fitxers esborrats, dates (MAC times), historial i
artefactes. L'anàlisi de registres correlaciona diverses fonts:

| Font | Què aporta |
| --- | --- |
| `journald` / syslog (Linux) | Inicis de sessió, serveis, `sudo` |
| Esdeveniments de Windows | Inicis de sessió (4624/4625), creació de processos |
| Sysmon | Processos, connexions i canvis amb molt detall |
| Zabbix / Splunk | Alertes i correlació centralitzada |

La **línia de temps** (amb **Plaso**) ordena tots els esdeveniments en una sola seqüència i reconstrueix què va
passar, quan i per on va entrar l'atacant. Els **indicadors de compromís** extrets es relacionen amb les
tècniques d'ATT&CK observades a l'A6: així es tanca el cercle entre atac i detecció.

!!! tip "Practica-ho: un servidor i una hora de trànsit"
    Material opcional. Al [lab 1 d'Incidents segurs](https://diegogonzalez48.github.io/Incidents-Segurs/labs/lab1/) reconstrueixes una intrusió ajuntant registres de fusos horaris diferents, i la [L3](https://diegogonzalez48.github.io/Incidents-Segurs/l3-proves/) té un guió de recull amb empremtes.

    Al [lab 2 de Trànsit segur](https://diegogonzalez48.github.io/Transit-Segur/labs/lab2/) busques l'equip compromès en una captura. Cada grup té dades diferents.

## 5. L'informe forense

Resum, abast, metodologia, inventari d'evidències amb resums, línia de temps, **causa arrel**, impacte i
recomanacions. Ha de ser prou rigorós per sostenir una decisió (o, en un cas real, un procediment).

## Autoavaluació

??? question "Per què es recull primer la memòria i després el disc?"
    Per l'ordre de volatilitat: la memòria es perd quan s'apaga l'equip; el disc persisteix.

??? question "Per què es calcula un resum SHA-256 de cada evidència?"
    Per demostrar que la còpia no s'ha alterat: qualsevol canvi modificaria el resum.

??? question "Què pots trobar a la memòria que no és al disc?"
    Processos en execució, connexions actives, claus de xifratge i programari maliciós que només viu a la memòria.

??? question "Què és la causa arrel d'un incident?"
    La debilitat inicial que va permetre l'atac (per exemple, un servei sense pedaç o una contrasenya feble), no només el símptoma final.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 1a Recull evidències sobre els efectes d'un atac. | 2 |
| 1b* Realitza un anàlisi forense de les evidències (memòria, disc i registres, amb cadena de custòdia). | 2, 3, 4 |
| 1c Interpreta l'anàlisi i en dedueix les possibles causes. | 4, 5 |
| 1e* Aplica tècniques de ciberintel·ligència per cercar i relacionar els atacants. | 4 |
| 1i* Interpreta documentació professional en llengua anglesa. | 3, 4 (Volatility, Autopsy, NIST SP 800-61) |
