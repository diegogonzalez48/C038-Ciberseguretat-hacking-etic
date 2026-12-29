# A8 · Informe de ciberseguretat i pla de contingència

> **RA1.** Proposa solucions a ciberatacs detectats reconeixent l'origen i motius de l'atac.
> **RA2.** Analitza la seguretat aplicant les tècniques d'una possible amenaça.

!!! abstract "A8 · Informe de ciberseguretat i pla de contingència (6 h, setmanes 32–33)"
    - **Pt8.1** Informe de ciberseguretat de l'organització simulada.
    - **Pt8.2** Pla de contingència i continuïtat amb un exercici de taula.
    - **D8** Document final. **PP3 i Q3** a la setmana 33. Es presenta i s'integra a 0379.

Aquesta activitat consolida tot el curs: les troballes de l'A3, l'A5 i l'A6 i l'anàlisi de l'A7 es converteixen
en un informe per a l'organització i en un pla per resistir i recuperar-se d'un incident.

## 1. L'informe de ciberseguretat

A diferència de l'informe de pentest (tècnic), l'informe de ciberseguretat parla a **direcció**: estat global,
risc i prioritats.

| Secció | Contingut |
| --- | --- |
| Resum executiu | Nivell de risc, 3–5 conclusions clau, sense tecnicismes |
| Estat de seguretat | Troballes agrupades per àrea i gravetat |
| Risc residual | Què queda després de les correccions ja fetes (C037) |
| Full de ruta | Mesures prioritzades per impacte i esforç, amb terminis |
| Compliment | Relació amb NIS2, ENS i RGPD segons escaigui |

## 2. Notificació d'incidents

Segons el tipus d'entitat i d'incident, hi ha obligacions de notificar:

- **RGPD**: bretxes de dades personals amb risc, a l'autoritat de control, en 72 hores.
- **NIS2 / futura llei espanyola**: incidents significatius, als CSIRT de referència i a l'autoritat competent.
- **CSIRT de referència**: INCIBE-CERT (ciutadania i empreses), CCN-CERT (sector públic), l'Agència de
  Ciberseguretat de Catalunya i els CSIRT sectorials.

!!! tip "Terminis i simulacre: Incidents segurs"
    Material opcional. La [L5](https://diegogonzalez48.github.io/Incidents-Segurs/l5-avisar/) explica a qui s'avisa i quan, amb un guió que calcula els terminis. El [lab 2](https://diegogonzalez48.github.io/Incidents-Segurs/labs/lab2/) és un exercici de taula a punt per jugar, útil per a l'apartat 4.

## 3. Continuïtat i contingència

| Concepte | Significat |
| --- | --- |
| **BCP** | Pla de continuïtat de negoci: mantenir les funcions essencials |
| **DRP** | Pla de recuperació davant de desastres: restaurar els sistemes |
| **RTO** | Temps objectiu de recuperació (quant es pot estar sense el servei) |
| **RPO** | Punt objectiu de recuperació (quantes dades es poden perdre) |

**Còpies 3-2-1**: tres còpies, en dos suports diferents, una fora de les instal·lacions. Una còpia **immutable
o fora de línia** és el que resisteix el ransomware, que busca xifrar també les còpies accessibles.

El **NIST CSF 2.0** organitza la gestió en sis funcions: Governar, Identificar, Protegir, Detectar, Respondre i
Recuperar. L'**ENS** (RD 311/2022) fixa mesures obligatòries per al sector públic.

## 4. Exercici de taula

Davant d'un escenari (per exemple, ransomware que xifra un servidor de fitxers), l'equip decideix pas a pas:
detecció, contenció (aïllar), eradicació, recuperació des de còpies i comunicació. Es mesura si es compleixen
l'RTO i l'RPO acordats i què caldria millorar.

!!! tip "De la taula al teclat: Còpies segures"
    El [lab 4 de Còpies segures](https://diegogonzalez48.github.io/Copies-Segures/labs/lab4-simulacre/) és aquest mateix escenari fet de debò, en una màquina d'un sol ús: contenir, desar proves, triar la còpia bona i restaurar amb cronòmetre. Dura unes 3 hores, és opcional i no obris la solució abans de fer-lo. Les
    [plantilles](https://diegogonzalez48.github.io/Copies-Segures/annexos/plantilles/) de pla, registre i informe també serveixen per a la Pt8.2.

## 5. Presentació

Cada equip presenta l'informe i el pla davant de «direcció» (el professorat) en uns 10 minuts, i el document
s'integra al projecte intermodular (0379).

## Autoavaluació

??? question "Quina diferència hi ha entre RTO i RPO?"
    L'RTO és quant de temps pot estar caigut un servei; l'RPO és quantes dades (quant temps de feina) es poden perdre com a màxim.

??? question "Per què una còpia de seguretat immutable o fora de línia és clau contra el ransomware?"
    Perquè el ransomware intenta xifrar també les còpies accessibles des de la xarxa; una còpia que no es pot modificar permet recuperar-se sense pagar.

??? question "En quin termini s'ha de notificar una bretxa de dades personals amb risc segons el RGPD?"
    En 72 hores des que se'n té coneixement.

??? question "A qui es diferencia l'informe de ciberseguretat de l'informe de pentest?"
    L'informe de pentest és tècnic i detalla cada vulnerabilitat; l'informe de ciberseguretat resumeix el risc i les prioritats per a direcció.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 1g Documenta i realitza un informe de ciberseguretat. | 1, 2 |
| 1h Proposa solucions de contingència per garantir la resiliència. | 3, 4 |
| 2g Realitza un informe i proposta de millora. | 1, 5 |
