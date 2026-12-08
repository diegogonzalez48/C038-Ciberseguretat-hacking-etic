# A6 · Explotació, post-explotació i informe de pentest

> **RA2.** Analitza la seguretat aplicant les tècniques d'una possible amenaça.

!!! abstract "A6 · Explotació, post-explotació i informe de pentest (10 h, setmanes 24–27)"
    - **Pt6.1** Explotació de serveis vulnerables i atacs a contrasenyes.
    - **Pt6.2** Escalada de privilegis a Linux i Windows.
    - **Pt6.3** Moviment lateral al domini de prova i mecanismes de persistència.
    - **D6** Informe de pentest professional.

!!! danger "Entorn controlat"
    L'explotació es fa contra Metasploitable i el domini de prova de 0374, a la VLAN aïllada. Les instantànies
    de les màquines afectades es conserven per analitzar-les a l'[A7](a7-forense.md).

## 1. Del descobriment a l'accés

Amb l'inventari (A2) i les vulnerabilitats prioritzades (A3), l'explotació busca confirmar que una debilitat és
**realment aprofitable**. ATT&CK ordena les fases posteriors a l'accés inicial: execució, persistència, escalada
de privilegis, accés a credencials, moviment lateral i impacte.

## 2. Metasploit (concepte)

**Metasploit Framework** organitza l'explotació en components:

| Component | Funció |
| --- | --- |
| *Exploit* | Aprofita una vulnerabilitat concreta |
| *Payload* | Codi que s'executa després (p. ex. una sessió Meterpreter) |
| *Encoder* | Transforma el payload |
| *Auxiliary* | Escaneig, enumeració, força bruta |
| *Post* | Mòduls de post-explotació |

Flux habitual: triar un mòdul, fixar-ne les opcions (`RHOSTS`, `LHOST`), executar-lo i, si té èxit, obtenir una
sessió. Al curs es treballa contra serveis de Metasploitable que es coneixen vulnerables, per entendre el cicle
complet i, sobretot, **quines evidències deixa** a la màquina objectiu.

## 3. Atacs a contrasenyes

| Tipus | Descripció | Eina |
| --- | --- | --- |
| Força bruta | Totes les combinacions | Hydra |
| Diccionari | Llista de contrasenyes probables | Hydra, John |
| Desxifrat de *hash* fora de línia | Sobre resums capturats | John the Ripper, Hashcat |
| *Password spraying* | Una contrasenya comuna contra molts usuaris | NetExec |

Defenses (C037): contrasenyes llargues, bloqueig per intents, segon factor, i funcions de resum lentes amb sal
(bcrypt, Argon2) per protegir els resums emmagatzemats.

## 4. Escalada de privilegis

Passar d'un usuari sense privilegis a administrador o `root`. L'enumeració local (amb **linPEAS**/**winPEAS**)
busca: permisos incorrectes, binaris SUID, serveis mal configurats, tasques programades modificables,
credencials en fitxers i versions de nucli vulnerables. Cada vector trobat s'acompanya de la seva correcció.

## 5. Moviment lateral i persistència

En un domini Windows de prova, **BloodHound CE** representa en un graf les relacions (qui és administrador d'on,
quins camins porten a Domain Admin). El moviment lateral reutilitza credencials entre màquines (amb **Impacket**
o **NetExec**). La **persistència** (tasques programades, serveis, claus d'inici) permet tornar a entrar; al curs
s'estudia **per saber-la detectar** a l'anàlisi forense, no per deixar-la activa.

| Tàctica ATT&CK | Exemple |
| --- | --- |
| Accés a credencials | Volcat de resums, credencials en fitxers |
| Moviment lateral | Reutilització de credencials entre equips |
| Persistència | Tasca programada, servei nou |

## 6. L'informe de pentest

| Secció | Contingut |
| --- | --- |
| Resum executiu | Risc global i conclusions per a direcció, sense tecnicismes |
| Abast i metodologia | Objectius, dates, estàndard seguit |
| Troballes | Una fitxa per vulnerabilitat: gravetat (CVSS), descripció, reproducció, evidència, recomanació |
| Pla de correcció | Prioritzat per risc i esforç |
| Annexos | Eines, registres, abast tècnic |

Les troballes es traslladen a l'equip de C037 perquè les corregeixi: tanca el cicle porpra.

## Autoavaluació

??? question "Quina diferència hi ha entre un exploit i un payload a Metasploit?"
    L'exploit aprofita la vulnerabilitat per aconseguir execució; el payload és el codi que s'executa després (per exemple, obrir una sessió).

??? question "Per què es desxifren els hash fora de línia en lloc de provar contrasenyes contra el servei?"
    Perquè fora de línia no hi ha bloqueig ni registre i es poden provar milions de combinacions; per això els resums s'han de guardar amb funcions lentes i sal.

??? question "Per què s'estudien les tècniques de persistència en aquest mòdul?"
    Per saber-les reconèixer durant l'anàlisi forense i eliminar-les; no es deixen actives al laboratori.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 2f* Explota les vulnerabilitats, només a l'entorn aïllat i dins de l'abast. | 2, 3, 4, 5 |
| 2g Realitza un informe i proposta de millora. | 6 |
