# C038 · Ciberseguretat i hacking ètic

Apunts de teoria del mòdul **C038 (MP22) Ciberseguretat i hacking ètic** del CFGS
**Administració de Sistemes Informàtics en Xarxa (ASIX)**, perfil professional en ciberseguretat, 2n curs. Curs 2026-27.

!!! danger "Abans de començar"
    Totes les tècniques d'aquests apunts es practiquen **només al laboratori aïllat i dins de l'abast
    que indica cada enunciat**, després d'haver signat el compromís ètic. Fer-les servir contra sistemes
    sense autorització és delicte. Llegeix [Laboratori i normes](laboratori.md).

| Camp | Valor |
| --- | --- |
| Durada | 88 h al centre (curs anual, unes 2,7 h/setmana × 33 setmanes), sense estada a l'empresa |
| Plataforma d'auditoria | Kali Linux (versió *rolling* actual) a Proxmox o VirtualBox |
| Objectius | Màquines vulnerables (Metasploitable, DVWA, Juice Shop) i la infraestructura de l'organització simulada de 2n |
| Referència | RD 1629/2009 (títol ASIX) i currículum de Catalunya, perfil de ciberseguretat (promocions 2024-2026 i posteriors) |

## Resultats d'aprenentatge

| RA | Enunciat | Activitats | Pes |
| --- | --- | --- | --- |
| RA1 | Proposa solucions a ciberatacs detectats reconeixent l'origen i motius de l'atac. | A2 (OSINT i ciberintel·ligència), A7, A8 | 35 % |
| RA2 | Analitza la seguretat aplicant les tècniques d'una possible amenaça. | A1–A6 | 65 % |

## Activitats i calendari

El mòdul forma part de l'ABP de 2n: 0370 i 0374 despleguen la xarxa i els sistemes, 0375 hi posa els serveis,
C037 els defensa i **C038 els audita, n'analitza les evidències i proposa millores**. Per això primer es treballa
sobre màquines preparades i, quan la infraestructura ja hi és, sobre la de l'organització simulada.

| Trimestre | Setmanes | Activitat | Hores |
| --- | --- | --- | --- |
| 1r | 1–3 | [A1 · Hacking ètic, marc legal i laboratori segur](a1-etica-legal.md) | 7 |
| 1r | 4–8 | [A2 · Recollida d'informació, OSINT i ciberintel·ligència](a2-recollida-osint.md) | 13 |
| 1r | 9–12 | [A3 · Anàlisi de vulnerabilitats i auditoria de protocols](a3-vulnerabilitats.md) (PP1 i Q1) | 12 |
| 2n | 13–17 | [A4 · Atacs a la xarxa local i sense fils](a4-xarxa-wifi.md) | 13 |
| 2n | 18–23 | [A5 · Auditoria d'aplicacions web](a5-web.md) (PP2 i Q2) | 16 |
| 3r | 24–27 | [A6 · Explotació, post-explotació i informe de pentest](a6-explotacio.md) | 10 |
| 3r | 28–31 | [A7 · Anàlisi forense i resposta a incidents](a7-forense.md) | 11 |
| 3r | 32–33 | [A8 · Informe de ciberseguretat i pla de contingència](a8-informe-contingencia.md) (PP3 i Q3) | 6 |

## Com s'avalua

Cada RA es qualifica de 0 a 10 i se supera amb un 5. **QMP = 0,35 · RA1 + 0,65 · RA2**, amb tots dos RA superats.

| Instrument | Pes dins del RA | Quan |
| --- | --- | --- |
| **Pt** · Pràctiques de laboratori amb rúbrica | 50 % | A cada activitat |
| **PP** · Prova pràctica individual | 30 % | PP1 (setm. 12), PP2 (setm. 23), PP3 (setm. 33) |
| **Q** · Qüestionari a Moodle | 10 % | Q1, Q2 i Q3, un per trimestre |
| **D** · Documentació i informes en Markdown en un repositori Git | 10 % | A cada pràctica |

Una prova feta fora de l'abast autoritzat es qualifica amb un 0 i es tracta segons les normes del centre.

## Com fer servir aquests apunts

- **[Teoria del currículum](teoria/index.md)**: els continguts oficials del mòdul, amb els mateixos títols i la mateixa numeració, explicats de manera general. És la referència per estudiar i preparar les proves.
- **Guia del laboratori** (les pàgines A1, A2…): com es fa amb els equips de l'aula, activitat per activitat.

Cada pàgina de la guia segueix la mateixa estructura:

1. **Pràctiques de l'activitat**: què es fa al laboratori.
2. **Conceptes**: la teoria, ordenada segons els continguts del currículum.
3. **Eines i procediment**: com es fa, sempre contra els objectius del laboratori.
4. **Defensa i detecció**: què ho atura i com es veu als registres (enllaç amb C037).
5. **Autoavaluació**: preguntes per preparar els qüestionaris.
6. **Criteris d'avaluació**: el text oficial de cada criteri i l'apartat on es treballa. Els criteris
   marcats amb un asterisc (*) estan contextualitzats o afegits a la programació del mòdul.

!!! tip "Convencions"
    - Els exemples fan servir la xarxa d'atac aïllada `10.70.0.0/24` (VLAN 700) i el domini fictici `empresa.lab`.
      Substitueix-los per les adreces i el domini del teu enunciat.
    - `kali` és la màquina d'auditoria; `meta2`, `dvwa`, `juice` i `dc01` són objectius del laboratori.
    - L'ús d'IA generativa es permet per entendre resultats i errors, però s'ha de declarar i cal verificar cada ordre i cada conclusió.

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Les marques són dels seus propietaris. Els textos oficials del currículum (resultats d'aprenentatge, criteris i títols dels continguts) són de la Generalitat de Catalunya.
