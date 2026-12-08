# A1 · Hacking ètic, marc legal i laboratori segur

> **RA2.** Analitza la seguretat aplicant les tècniques d'una possible amenaça.

!!! abstract "A1 · Hacking ètic, marc legal i laboratori segur (7 h, setmanes 1–3)"
    - **Pt1.1** Lectura i signatura del compromís ètic i redacció de les regles d'abast d'un encàrrec fictici.
    - **Pt1.2** Laboratori aïllat: Kali, Metasploitable 2, DVWA i Juice Shop a la VLAN 700, prova d'aïllament i instantànies.
    - **D1** Documentació en Markdown al repositori Git.

## 1. Què és el hacking ètic

El **hacking ètic** és l'avaluació de la seguretat d'un sistema fent servir les mateixes tècniques que un
atacant, però **amb l'autorització del propietari**, dins d'un abast acordat i amb l'objectiu de corregir
les debilitats. El resultat és un informe, no un benefici per a qui ataca.

| Figura | Té autorització? | Objectiu |
| --- | --- | --- |
| Auditor / *pentester* | Sí, per escrit | Trobar i comunicar vulnerabilitats |
| Investigador de seguretat | Divulgació responsable o programa de recompenses | Millorar productes |
| Ciberdelinqüent | No | Benefici, dany, espionatge |
| *Hacktivista* | No | Motivació política o social |

### Tipus d'auditoria

- **Caixa negra**: l'auditor no té cap informació prèvia (simula un atacant extern).
- **Caixa grisa**: té informació parcial (un usuari, l'esquema de xarxa).
- **Caixa blanca**: té accés al codi, configuracions i documentació.

### Equips

- **Equip vermell** (*red team*): ataca per posar a prova la detecció i la resposta.
- **Equip blau** (*blue team*): defensa, monitora i respon.
- **Equip porpra** (*purple team*): els dos col·laboren; cada atac es fa servir per millorar una defensa.
  És el model del curs: C038 ataca i C037 defensa.

## 2. Metodologies i fases d'un test d'intrusió

| Metodologia | Àmbit |
| --- | --- |
| NIST SP 800-115 | Guia tècnica d'avaluació de seguretat (planificació, descobriment, atac, informe) |
| PTES | Estàndard d'execució de proves d'intrusió (7 fases) |
| OSSTMM | Metodologia oberta amb mètriques de seguretat operativa |
| OWASP WSTG | Guia de proves d'aplicacions web (A5) |

```text
 Abast i ──► Recollida ──► Anàlisi de ──► Explotació ──► Post-        ──► Informe
 regles       d'informació   vulnerabilitats                explotació
 (A1)         (A2)           (A3)            (A4–A6)        (A6)            (A6, A8)
```

### Cyber Kill Chain i MITRE ATT&CK

La **Cyber Kill Chain** (Lockheed Martin) descriu set etapes d'un atac: reconeixement, preparació de l'arma,
lliurament, explotació, instal·lació, comandament i control, i accions sobre l'objectiu.

**MITRE ATT&CK** és una base de coneixement de tàctiques (el *perquè*: accés inicial, persistència, escalada…)
i tècniques (el *com*: T1110 força bruta, T1557 MITM…) observades en atacs reals. Al curs, **cada atac que facis
s'identifica amb la seva tècnica d'ATT&CK**, i cada defensa, amb la de D3FEND.

## 3. Marc legal

!!! warning "No és assessorament jurídic"
    Aquest resum és orientatiu i pot quedar desfasat. Consulta sempre el text vigent al BOE o a EUR-Lex.

### Codi Penal

| Article | Conducta |
| --- | --- |
| 197 | Descobriment i revelació de secrets (apoderar-se de dades, interceptar comunicacions) |
| 197 bis | Accedir o mantenir-se en un sistema vulnerant les mesures de seguretat sense autorització; interceptar transmissions no públiques |
| 197 ter | Produir, adquirir o facilitar programes o contrasenyes **amb la intenció** de cometre els delictes anteriors |
| 264 i 264 bis | Danys informàtics: esborrar o alterar dades, obstaculitzar el funcionament d'un sistema (p. ex. denegació de servei) |
| 264 ter | Eines i contrasenyes per cometre danys informàtics |

La clau és l'**autorització**: el mateix escaneig és una auditoria amb un contracte signat i un delicte sense.

### Protecció de dades

- **RGPD** (Reglament UE 2016/679) i **LOPDGDD** (LO 3/2018): si durant una auditoria trobes dades personals,
  només les tractes en la mesura necessària, les protegeixes i les destrueixes en acabar.
- Les bretxes de dades s'han de notificar a l'autoritat de control (a Catalunya, l'APDCAT per al sector públic;
  l'AEPD en general) en 72 hores quan suposin un risc.

### Altres normes

- **LSSI-CE** (Llei 34/2002): obligacions dels prestadors de serveis de la societat de la informació (galetes, comunicacions comercials, conservació de dades).
- **Directiva NIS2** (UE 2022/2555): obligacions de ciberseguretat i de notificació d'incidents per a entitats essencials i importants. A Espanya es transposa amb la futura Llei de coordinació i governança de la ciberseguretat, encara en tramitació a finals de 2026.
- **Esquema Nacional de Seguretat** (RD 311/2022): mesures obligatòries per al sector públic i els seus proveïdors.

### El contracte d'auditoria

Un encàrrec real inclou: abast (objectius i exclusions), tècniques permeses, calendari i horari, persones de
contacte, tractament i destrucció de les dades, confidencialitat, criteris d'aturada i lliurables. Sense
aquest document signat pel propietari dels sistemes, **no es comença**.

## 4. Muntar el laboratori

Vegeu [Laboratori i normes](laboratori.md). Comprovacions mínimes:

```bash
ip route                         # la ruta per defecte no ha de sortir de la VLAN 700
ping -c2 192.168.150.254         # passarel·la del centre: ha de fallar
nmap -sn 10.70.0.0/24            # només han d'aparèixer les màquines del laboratori
```

## Autoavaluació

??? question "Què diferencia un test d'intrusió d'un atac?"
    L'autorització escrita del propietari, l'abast acordat i l'objectiu de millorar la seguretat amb un informe.

??? question "Quin article del Codi Penal castiga l'accés no autoritzat a un sistema?"
    L'article 197 bis.

??? question "Què has de fer si en una auditoria trobes una base de dades amb dades personals reals?"
    Aturar-te, no extreure més dades de les necessàries, comunicar-ho al responsable i protegir i destruir les evidències segons el que fixa el contracte i el RGPD.

??? question "Quina diferència hi ha entre una tàctica i una tècnica a MITRE ATT&CK?"
    La tàctica és l'objectiu de l'atacant en aquell moment (per exemple, persistència); la tècnica és com ho aconsegueix (per exemple, una tasca programada).

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 2a* Coneix la normativa vigent (Codi Penal, RGPD i LOPDGDD, LSSI-CE, NIS2, ENS). | 3 |
| 2b Coneix els riscos i límits de la utilització de dades. | 3 (protecció de dades i contracte) |
