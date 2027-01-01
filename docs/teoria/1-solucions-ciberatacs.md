# 1. Proposta de solucions a ciberatacs

!!! abstract "Resultat d'aprenentatge"
    **RA1.** Proposa solucions a ciberatacs detectats reconeixent l'origen i motius de l'atac.

    A la pràctica: Guia del laboratori · [A2](../a2-recollida-osint.md), [A7](../a7-forense.md) i [A8](../a8-informe-contingencia.md).

## 1.1 Evidències sobre els efectes d'un atac

Una **evidència digital** és qualsevol dada que ajuda a saber què va passar. És fràgil: es pot canviar només de mirar-la.

### Esdeveniment, incident i bretxa

| Terme | Significat | Exemple |
| --- | --- | --- |
| **Esdeveniment** | Qualsevol cosa que passa | Un inici de sessió |
| **Alerta** | Un esdeveniment que una eina considera sospitós | Vint intents fallits |
| **Incident** | Afecta la confidencialitat, la integritat o la disponibilitat | Algú ha entrat |
| **Bretxa de dades** | Incident que afecta dades personals | S'han copiat dades de clients |

### Senyals que deixa un atac

| Efecte | On es veu |
| --- | --- |
| Accessos no autoritzats | Registres d'autenticació, horaris o llocs estranys |
| Comptes nous o amb més permisos | Directori, `/etc/passwd`, grup d'administradors |
| Processos desconeguts | Memòria, llista de processos |
| Persistència | Tasques programades, serveis, claus del registre, `authorized_keys` |
| Connexions a fora | Tallafoc, DNS, flux de xarxa |
| Fitxers xifrats o esborrats | Sistema de fitxers, còpies d'ombra eliminades |
| Registres buits | L'absència també és una evidència |

### Indicadors

Un **indicador de compromís** (IoC) és una dada concreta: un resum, una adreça, un domini. Un **indicador d'atac** (IoA) descriu un comportament.

La **piràmide del dolor** ordena els indicadors segons el que li costa a l'atacant canviar-los:

```text
  tàctiques i tècniques   ▲  molt difícil de canviar
  eines                   │
  artefactes              │
  dominis                 │
  adreces IP              │
  resums de fitxers       ▼  trivial
```

Bloquejar un resum atura **aquell** fitxer; detectar la tècnica atura **aquell atacant**.

### Conservar les evidències

[![De més a menys volàtil: registres de la CPU, memòria, temporals, disc, registres remots i còpies](../assets/images/ordre-volatilitat.svg){ width="800" loading=lazy }](../assets/images/ordre-volatilitat.svg)

**Ordre de volatilitat** (RFC 3227): primer el que desapareix abans.

1. Registres del processador i memòria cau.
2. Memòria RAM, processos, connexions, taules ARP i de rutes.
3. Fitxers temporals.
4. Disc.
5. Registres remots.
6. Configuració física i topologia.
7. Còpies de seguretat i suports d'arxiu.

!!! warning "No apaguis l'equip per costum"
    Apagar-lo destrueix la memòria, on hi pot haver processos, claus i connexions. Normalment s'**aïlla de la xarxa** i es captura la memòria. Si el disc s'està xifrant en aquell moment, pot convenir tallar el corrent: és una decisió, no un reflex.

## 1.2 Anàlisi forense de les evidències detectades. Interpretació

L'**anàlisi forense digital** identifica, conserva, analitza i presenta evidències de manera que un altre expert arribi a les mateixes conclusions.

### Principis

- **No alterar** l'original: es treballa sobre una còpia.
- **Integritat** demostrable amb resums criptogràfics.
- **Cadena de custòdia**: qui ha tingut cada evidència, quan i per a què.
- **Repetibilitat**: mètode i eines documentats.
- **Objectivitat**: es descriu el que hi ha, i se separa del que es dedueix.

### Fases

| Fase | Què es fa |
| --- | --- |
| **Identificació** | Quins equips i dades són rellevants |
| **Adquisició** | Imatge bit a bit amb bloquejador d'escriptura, bolcat de memòria |
| **Preservació** | Resums, còpies, emmagatzematge segur |
| **Anàlisi** | Buscar, correlacionar i datar |
| **Presentació** | Informe comprensible |

Una **imatge forense** copia tots els sectors, també l'espai lliure, on hi ha restes de fitxers esborrats. Copiar carpetes no és suficient.

### Tipus d'anàlisi

| Tipus | Què aporta | Exemples d'eines |
| --- | --- | --- |
| **Memòria** | Processos, connexions, claus, codi injectat | Volatility 3 |
| **Disc** | Fitxers, esborrats, dates, historial | Autopsy, The Sleuth Kit |
| **Xarxa** | Converses, dades extretes | Wireshark, Zeek |
| **Registres** | Seqüència d'accions | SIEM, `journalctl`, visor d'esdeveniments |
| **Mòbils i núvol** | Aplicacions, ubicació, registres d'auditoria | Eines específiques i API del proveïdor |
| **Programari maliciós** | Què fa un fitxer | Entorn aïllat, desassemblador |

### Dates dels fitxers

Un sistema de fitxers desa quan s'ha **modificat** (M), **accedit** (A), canviat les **metadades** (C) i **creat** (B). Un atacant les pot falsejar (*timestomping*): per això es comparen amb altres fonts, com el diari del sistema de fitxers.

### Interpretar

Una **línia de temps** posa totes les fonts en una sola seqüència, amb la **mateixa zona horària**.

| Hora (UTC) | Font | Fet | Lectura |
| --- | --- | --- | --- |
| 02:11:04 | Tallafoc | Connexió a la VPN des d'un país inusual | Possible accés inicial |
| 02:13:40 | Directori | Inici de sessió correcte de `mserra` | Credencial vàlida: robada? |
| 02:20:15 | Servidor | Es crea el compte `suport2` | Persistència |
| 02:41:00 | Tallafoc | 4 GB cap a un núvol extern | Possible extracció |

Cal distingir **fets** («hi ha una connexió a les 02:11»), **inferències** («la credencial era robada») i **hipòtesis** pendents de comprovar. S'ha de buscar també el que **contradiu** la teoria: el biaix de confirmació fa veure només el que hi encaixa.

### Causa arrel

La tècnica dels **cinc perquès** va del símptoma a l'origen:

> Fitxers xifrats → algú tenia permisos d'administrador → el compte era d'un tècnic → la contrasenya s'havia filtrat → no hi havia segon factor → **no hi havia cap política que l'exigís**.

Restaurar els fitxers arregla el símptoma. La solució és la política.

### Motius dels atacants

| Perfil | Motivació | Comportament |
| --- | --- | --- |
| Ciberdelinqüència | Diners | Ràpida, oportunista, *ransomware* |
| Estats | Informació, sabotatge | Pacient, sigil·losa (APT) |
| Activisme | Visibilitat | Webs alterades, DDoS |
| Persona interna | Venjança, diners, error | Té accés legítim |
| Curiositat | Repte | Eines públiques |

Saber el motiu ajuda a preveure què buscava i si tornarà.

## 1.3 Ciberinvestigació (xarxes socials, ciberassetjament, altres)

### OSINT

L'**OSINT** (*Open Source Intelligence*) obté informació de fonts **obertes**: webs, registres públics, xarxes socials, imatges i documents. Que una dada sigui pública **no vol dir** que se'n pugui fer qualsevol cosa: continua sent una dada personal.

| Font | Què aporta |
| --- | --- |
| Registres de domini i DNS | Titularitat, servidors, dates |
| Transparència de certificats | Subdominis |
| Cercadors i memòria cau | Documents, pàgines antigues |
| Metadades de fitxers | Autor, programari, data, de vegades ubicació |
| Imatges | Cerca inversa, detalls del lloc |
| Xarxes socials | Relacions, horaris, contingut publicat |

### El cicle de la investigació

1. **Pregunta** concreta i autoritzada.
2. **Fonts** previstes.
3. **Recollida**, amb captura, adreça i data.
4. **Verificació** amb una segona font independent.
5. **Anàlisi** i grau de confiança.
6. **Informe**, i esborrat del que no cal.

### Ciberassetjament i altres delictes contra persones

| Conducta | Què és |
| --- | --- |
| **Ciberassetjament** | Fustigació repetida per mitjans digitals |
| ***Grooming*** | Un adult es guanya la confiança d'un menor amb finalitat sexual |
| **Sextorsió** | Amenaça de difondre imatges íntimes |
| **Difusió d'imatges íntimes** sense permís | Delicte encara que la persona les hagués enviat voluntàriament |
| ***Doxing*** | Publicar dades personals per fer mal |
| **Suplantació d'identitat** | Actuar en nom d'una altra persona |

Què ha de fer un tècnic que rep un cas així:

- **Protegir la persona** primer, i no culpar-la.
- **Conservar** les proves: captures amb adreça, data i usuari, sense respondre ni esborrar.
- **No investigar pel seu compte** ni contactar amb el presumpte autor.
- **Derivar**: Mossos d'Esquadra, 017 (línia d'ajuda d'INCIBE), Canal Prioritari de l'AEPD per retirar contingut sensible, i al centre educatiu, el protocol d'assetjament.

!!! danger "Contingut sexual amb menors"
    No es descarrega, no es copia i no es reenvia, ni com a prova. S'avisa immediatament la policia.

### Límits

Crear perfils falsos per entrar en grups privats, enganyar algú perquè doni dades o accedir a un compte amb una contrasenya trobada **no és OSINT**: pot ser delicte. L'agent encobert digital és una figura policial amb autorització judicial.

## 1.4 Tècniques de ciberintel·ligència

La **ciberintel·ligència** (CTI) converteix dades sobre amenaces en **decisions**. Una llista de mil adreces és informació; saber quines afecten la teva organització i què cal fer és intel·ligència.

| Nivell | Per a qui | Pregunta | Exemple |
| --- | --- | --- | --- |
| **Estratègic** | Direcció | Què ens amenaça? | Informe anual del sector |
| **Operatiu** | Responsables de seguretat | Qui ataca i quan? | Campanya contra ajuntaments |
| **Tàctic** | Defensors | Com ho fan? | Tècniques d'ATT&CK |
| **Tècnic** | Eines | Què bloquegem? | IoC |

### Models

**Cyber Kill Chain** descriu un atac com una cadena: reconeixement, preparació, lliurament, explotació, instal·lació, comandament i control, i accions sobre l'objectiu. Tallar una baula atura l'atac.

**MITRE ATT&CK** és una matriu de **tàctiques** (per què) i **tècniques** (com) observades en atacs reals. Serveix per tenir un vocabulari comú, comparar incidents i trobar buits de detecció.

El **model del diamant** relaciona quatre vèrtexs: adversari, infraestructura, capacitat i víctima. A partir d'un, es busquen els altres.

### Compartir

| Eina o format | Funció |
| --- | --- |
| **STIX i TAXII** | Format i transport d'intel·ligència |
| **MISP** | Plataforma per compartir indicadors |
| **YARA** | Regles per reconèixer fitxers |
| **Sigma** | Regles de detecció per a registres |

El protocol **TLP** indica amb qui es pot compartir: `RED` (només els presents), `AMBER+STRICT` (l'organització), `AMBER` (l'organització i els clients que ho necessitin), `GREEN` (la comunitat) i `CLEAR` (sense límit).

### Atribuir

Dir **qui** ha atacat és difícil: les eines es comparteixen, les adreces són d'intermediaris i es poden deixar pistes falses (*false flag*). S'expressa amb graus de confiança, i per defensar-se sovint **no cal** saber-ho.

## 1.5 Web no indexada: funcionament, ús, riscos i conseqüències

| | Què és | Com s'hi accedeix |
| --- | --- | --- |
| **Web superficial** | El que troben els cercadors | Navegador |
| **Web profunda** (*deep web*) | El que no s'indexa: correu, banca, intranets | Navegador i credencials |
| **Web fosca** (*dark web*) | Xarxes que necessiten programari propi | Tor, I2P |

La web profunda és normal i molt gran; la fosca n'és una part petita.

### Com funciona Tor

El trànsit passa per tres nodes amb **capes de xifratge**, i cada node només sap qui té al costat:

[![El node d'entrada sap qui ets, el de sortida sap on vas, i cap no sap les dues coses](../assets/images/tor-nodes.svg){ width="800" loading=lazy }](../assets/images/tor-nodes.svg)

- El node de sortida veu el trànsit si no va per HTTPS.
- Els **serveis de ceba** (`.onion`) no surten de la xarxa: tampoc no se sap on és el servidor.
- L'anonimat el trenca sobretot **l'usuari**: iniciar sessió, baixar fitxers o donar dades.

### Usos

| Legítims | Il·lícits |
| --- | --- |
| Evitar la censura | Venda de dades i credencials |
| Protegir fonts periodístiques i denunciants | Lloguer de programari maliciós |
| Privadesa | Publicació de dades robades per grups de *ransomware* |

Fer servir Tor **és legal** a Espanya. El que és delicte fora ho és també a dins.

### Riscos i conseqüències

- Programari maliciós i estafes.
- Contingut il·legal: només veure'n o tenir-ne cert tipus ja és delicte.
- Conseqüències penals per comprar o vendre.
- En una empresa, connexions a Tor sense motiu són un **senyal d'alerta**.

Per a una organització, l'interès és saber si **les seves dades hi han aparegut**. Es fa amb serveis de vigilància especialitzats, no enviant-hi personal sense formació ni cobertura legal.

## 1.6 Documentació i realització d'informes de ciberseguretat

### Tipus

| Informe | Quan | Per a qui |
| --- | --- | --- |
| **Avís inicial** | Primeres hores | Direcció, equip de resposta |
| **Seguiment** | Durant l'incident | Implicats |
| **Forense o tècnic** | En acabar l'anàlisi | Tècnics, jurídic |
| **Executiu** | En tancar | Direcció |
| **Lliçons apreses** | Unes setmanes després | Tothom |

### Estructura

1. **Resum executiu**: què ha passat, impacte, estat i què es demana. Una pàgina.
2. Abast i limitacions.
3. Cronologia.
4. Anàlisi: vector d'entrada, tècniques, sistemes i dades afectats.
5. Causa arrel.
6. Resposta feta.
7. **Recomanacions** amb prioritat, responsable i termini.
8. Annexos: evidències amb resum, indicadors, eines i versions.

### Escriure bé

- Fets amb font i hora; hipòtesis marcades com a tals.
- Frases curtes i sense culpar persones: s'analitzen **processos**.
- Dades personals i secrets tapats.
- Marcat TLP i control de qui el rep.

### Notificar

| Norma | A qui | Termini |
| --- | --- | --- |
| **RGPD**, article 33 | Autoritat de control (APDCAT o AEPD) | 72 hores des que se'n té constància, si hi ha risc per a les persones |
| **RGPD**, article 34 | Persones afectades | Sense dilació, si el risc és **alt** |
| **NIS2** | CSIRT o autoritat | Alerta en 24 h, notificació en 72 h, informe final en un mes |
| **ENS** | CCN-CERT | Segons la perillositat |

NIS2 afecta entitats essencials i importants. A desembre de 2026, Espanya encara no ha publicat la llei que la transposa: cal comprovar-ne l'estat. Mentrestant s'apliquen el Reial decret llei 12/2018 i, al sector públic i els seus proveïdors, l'ENS.

## 1.7 Plans de contingència per garantir la resiliència

La **resiliència** és la capacitat de continuar funcionant durant un incident i recuperar-se. Parteix d'una idea: **algun dia passarà**.

### Els plans

| Pla | Pregunta |
| --- | --- |
| **Resposta a incidents** | Què fem quan ens ataquen? |
| **Continuïtat de negoci** (BCP) | Com seguim treballant? |
| **Recuperació de desastres** (DRP) | Com tornem a aixecar els sistemes? |
| **Comunicació de crisi** | Qui parla, amb qui i què diu? |

### Anàlisi d'impacte

L'**anàlisi d'impacte en el negoci** (BIA) decideix què és crític.

| Terme | Significat |
| --- | --- |
| **RTO** | Temps màxim per recuperar el servei |
| **RPO** | Dades que ens podem permetre perdre, en temps |
| **MTD** | Aturada màxima que l'organització suporta |

[![RPO, RTO i MTD en una línia de temps, i les fases de la resposta a sota](../assets/images/temps-incident.svg){ width="800" loading=lazy }](../assets/images/temps-incident.svg)

L'RTO ha de ser més petit que l'MTD. Un RPO d'una hora no es compleix amb una còpia nocturna.

### Cicle de resposta

El model clàssic té sis fases: **preparació, identificació, contenció, eradicació, recuperació i lliçons apreses**. La revisió 3 del NIST SP 800-61 (2025) l'organitza segons les funcions del CSF 2.0: governar, identificar, protegir, detectar, respondre i recuperar.

| Fase | Accions |
| --- | --- |
| Contenció | Aïllar equips, bloquejar comptes, segmentar |
| Eradicació | Eliminar la persistència, corregir la vulnerabilitat, canviar credencials |
| Recuperació | Restaurar des d'una còpia **neta**, vigilar més de l'habitual |

Restaurar abans d'eradicar vol dir **tornar-se a infectar**.

### Còpies que resisteixen un atac

La regla **3-2-1-1-0**: tres còpies, dos suports, una fora, una **immutable o desconnectada** i zero errors en provar la restauració. El *ransomware* busca i destrueix les còpies accessibles des de la xarxa.

### Exemple: *ransomware*

1. Aïllar els equips de la xarxa, sense apagar-los.
2. Activar l'equip de resposta i el canal de comunicació **alternatiu**.
3. Determinar l'abast i la variant; buscar un desxifrador públic a [No More Ransom](https://www.nomoreransom.org/).
4. Comprovar si s'han extret dades: hi pot haver obligació de notificar.
5. Denunciar.
6. Eradicar i restaurar per ordre de criticitat.
7. Lliçons apreses.

Es recomana **no pagar**: no garanteix la recuperació ni que no publiquin les dades, i finança el següent atac.

### Provar el pla

| Prova | Esforç |
| --- | --- |
| Revisió del document | Baix |
| **Exercici de taula**: es discuteix un cas | Baix |
| Simulacre parcial: restaurar un servei | Mitjà |
| Interrupció completa | Alt |

Un pla que no s'ha provat és una suposició. I s'ha de poder llegir quan **no hi ha xarxa**: una còpia en paper dels contactes no és una antiguitat.

## Complements

### Solucions segons el vector

| Vector d'entrada | Solució immediata | Solució de fons |
| --- | --- | --- |
| Pesca | Bloquejar el compte, buscar altres víctimes | MFA resistent a la pesca, formació |
| Servei sense pedaç | Aïllar-lo i actualitzar-lo | Gestió de vulnerabilitats |
| Credencial reutilitzada | Canvi i tancament de sessions | MFA, comprovació de filtracions |
| Accés remot exposat | Tancar-lo | VPN i confiança zero |
| Proveïdor compromès | Tallar la connexió | Mínim privilegi i segmentació per a tercers |
| Persona interna | Retirar accessos, assessorament jurídic | Separació de funcions, registres |

## Aprofundiment

### Cas forense: la data que no quadra

S'investiga una imatge de disc petita. Primer, la integritat (sortides reals d'un laboratori amb fitxers inofensius):

```text
$ sha256sum disc.img copia.img
b83d495cc26c0e2c…4154ce8e02f  disc.img
b83d495cc26c0e2c…4154ce8e02f  copia.img       ← còpia idèntica: es treballa amb aquesta

$ printf X >> copia.img && sha256sum copia.img
26e58413352409b5…42d1ccfb7    copia.img       ← un sol byte de més
```

El resum s'anota **abans** de començar i es torna a calcular al final. Si coincideix, l'anàlisi no ha tocat res.

Després, la **línia de temps** amb The Sleuth Kit:

```bash
fls -r -m / copia.img > cos.txt
mactime -b cos.txt -z UTC -d
```

```text
Fri Jan 05 2024 09:00:00  m...  /actualitza.sh
Mon Nov 30 2026 15:00:00  macb  /clients.csv
Tue Dec 01 2026 08:00:00  macb  /index.html
Mon Dec 14 2026 02:20:15  .acb  /actualitza.sh
```

`actualitza.sh` surt **dues vegades**. El detall ho aclareix:

```text
$ istat -z UTC copia.img 14
File Modified:   2024-01-05 09:00:00 (UTC)
Inode Modified:  2026-12-14 02:20:15 (UTC)
File Created:    2026-12-14 02:20:15 (UTC)
```

Diu que es va modificar **gairebé tres anys abans de ser creat** en aquest disc. Hi ha dues explicacions:

| Hipòtesi | Què s'hi esperaria |
| --- | --- |
| Es va **copiar** conservant la data original (`cp -p`, un arxiu `tar`) | Altres fitxers del mateix paquet amb dates semblants |
| Algú va **falsejar** la data (`touch -d`) perquè semblés antic | Un fitxer sol, a una hora estranya, en un lloc on no toca |

La data de modificació la pot canviar qualsevol amb `touch`; la de **canvi de metadades** (C) la posa el nucli i no es pot triar amb una ordre normal. El fet és la discrepància. «Falsejament» és una **inferència** que s'ha de sostenir amb una altra font: qui tenia sessió oberta a les 02:20?

### Reconèixer un fitxer amb YARA

```text
rule Tasca_Lab {
  strings:
    $a = "tasca de prova del laboratori"
    $b = "#!/bin/sh"
  condition:
    $b at 0 and $a
}
```

```text
$ yara -s regla.yar actualitza.sh
Tasca_Lab actualitza.sh
0xc:$a: tasca de prova del laboratori
0x0:$b: #!/bin/sh
```

La regla mira **contingut**, no el nom ni el resum: si canvien una línia que no surt a la regla, encara el troba. Una bona regla combina diversos trets propis; una cadena comuna, com només `#!/bin/sh`, marcaria mig sistema. Abans de fer-la servir es prova contra fitxers **bons**.

### Una detecció escrita amb Sigma

Sigma descriu què s'ha de buscar als registres, sense dependre del producte:

```yaml
title: Usuari afegit a un grup privilegiat fora d'horari
logsource: { product: windows, service: security }
detection:
  selection: { EventID: [4728, 4732] }
  condition: selection
falsepositives: [Manteniment planificat]
level: high
tags: [attack.persistence, attack.t1098]
```

El filtre horari s'afegeix al SIEM. Esdeveniments de Windows que convé conèixer:

| Codi | Què registra |
| --- | --- |
| **4624 / 4625** | Inici de sessió correcte / fallit. El **tipus** diu com: 2 a la consola, 3 per xarxa, 10 per escriptori remot |
| **4672** | Sessió amb privilegis especials |
| **4688** | Procés creat (si s'ha activat) |
| **4720** | Compte creat |
| **4728 / 4732** | Membre afegit a un grup global / local |
| **1102** | **Registre de seguretat esborrat** |

### Per què els registres s'han d'enviar fora

Cada línia es pot encadenar amb el resum de l'anterior. Els quatre fets de la cronologia, i els mateixos després de canviar **només el tercer**:

```text
original   459c12749710  93f24a032d07  a839ca1499ec  cfd8fbe91ad9
modificat  459c12749710  93f24a032d07  a11d88a2fc8f  f217057f3ec3
```

El tercer resum canvia **i també el quart**: no es pot retocar una línia sense refer tota la resta. Si l'últim resum s'ha enviat cada hora a un altre servidor, la manipulació queda al descobert. És la idea que hi ha darrere dels registres immutables i del segellat de `journald`.

### De la cronologia a les tècniques

El cas de l'apartat 1.2, traduït a MITRE ATT&CK:

| Fet | Tàctica | Tècnica | Què ho hauria detectat o aturat |
| --- | --- | --- | --- |
| VPN amb un compte vàlid des d'un lloc inusual | Accés inicial | T1078 Comptes vàlids; T1133 Serveis remots externs | MFA resistent a la pesca; alerta de viatge impossible |
| Es crea `suport2` | Persistència | T1136 Crear un compte | Alerta 4720 fora d'horari |
| 4 GB a un núvol extern | Extracció | T1567 Extracció a un servei web | Límit i alerta de volum de sortida |

Repetit amb diversos incidents, el mapa mostra **on no veiem res**. L'objectiu no és cobrir tota la matriu, sinó les tècniques que fan servir els qui ataquen organitzacions com la nostra.

### Quin grau de confiança?

En intel·ligència no es diu «ha estat X». Es valoren per separat la **font** i la **informació** (sistema de l'Almirallat):

| Font | | Informació | |
| --- | --- | --- | --- |
| **A** | Totalment fiable | **1** | Confirmada per altres fonts |
| **C** | Bastant fiable | **3** | Possiblement certa |
| **F** | No es pot jutjar | **6** | No es pot jutjar |

Un butlletí del CCN-CERT confirmat al nostre registre és **A1**. Una captura en un fòrum, **F6**: pot ser certa, però no se'n fa dependre una decisió. I cada indicador té **caducitat**: una adreça IP bloquejada fa dos anys avui pot ser d'una escola.

### Verificar una imatge sense caure en la trampa

Una foto circula com a «avui, inundació al centre». Mètode, sense identificar particulars:

1. **Origen**: cerca inversa. És la primera publicació o una còpia?
2. **Metadades**, si hi són.
3. **Lloc**: rètols, matrícules (país, no persona), muntanyes, mobiliari urbà.
4. **Moment**: ombres, temps que feia, obres, cartells.
5. **Coherència**: hi ha altres fotos del mateix fet des d'angles diferents?

Metadades reals d'una imatge de prova, abans i després de netejar-la:

```text
$ exiftool foto.jpg
Artist        : Anna Exemple
Software      : Editor 1.0
Modify Date   : 2026:12:01 10:22:31
GPS Position  : 41 deg 30' 0.00" N, 2 deg 0' 0.00" E

$ exiftool -all= foto.jpg && exiftool -Artist -GPSPosition foto.jpg
(cap resultat)
```

Les xarxes socials les solen eliminar; el correu i els núvols, no. **No tenir-ne** no demostra res, i tenir-ne tampoc: s'editen amb la mateixa facilitat. Les imatges, veus i vídeos generats amb IA fan que «ho sembla» ja no sigui un argument. La defensa és el **procediment**: confirmar una petició estranya per un segon canal conegut.

### Decidir l'RTO i l'RPO amb números

Una botiga en línia factura 24 000 € diaris amb un marge del 30 %, i de mitjana rep 10 comandes per hora:

| Opció | RPO | RTO | Cost anual | Pèrdua per incident |
| --- | --- | --- | --- | --- |
| Còpia nocturna | 24 h | 24 h | 1 500 € | 7 200 € de marge i fins a 240 comandes per refer |
| Còpia cada hora i servidor de reserva | 1 h | 4 h | 6 000 € | 1 200 € i 10 comandes |
| Rèplica contínua | Segons | 15 min | 22 000 € | 75 € |

Amb un incident l'any, la primera opció costa 1 500 + 7 200 = 8 700 €; la segona, 6 000 + 1 200 = **7 200 €**, i la tercera, 22 075 €. Guanya la segona, i encara més si es compta refer les comandes i la reputació. Amb un incident cada tres anys (3 900, 6 400 i 22 025 € l'any) guanyaria la primera: el resultat depèn de la **freqüència estimada**, que s'ha de justificar. I cap **rèplica** no substitueix una còpia: si es xifren les dades, la rèplica copia el xifratge en segons.

### Exercici de taula: guió

> Divendres, 17:40. Tres persones diuen que els fitxers tenen una extensió estranya. El responsable és de vacances.

| Minut | Injecció | Què s'espera de l'equip |
| --- | --- | --- |
| 0 | El que hi ha a dalt | Qui activa el pla? On és el document, si la xarxa ha caigut? |
| 10 | El servidor de còpies tampoc respon | Hi ha còpia desconnectada? Qui en té la clau? |
| 20 | Un periodista truca a recepció | Qui parla i què es diu? |
| 30 | Una nota diu que han copiat dades | Delegat de protecció de dades: comença a comptar el termini de 72 h? |
| 45 | Direcció demana pagar i «acabar d'una vegada» | Arguments, denúncia, criteri escrit |
| 60 | Tancament | Tres coses que han anat bé i tres accions amb responsable i data |

L'èxit de l'exercici és **trobar els forats**, no fer-ho perfecte.

## Exercicis resolts

??? example "1. Ordenar la recollida"
    Arribes a un servidor encès i sospitós. Ordena: imatge del disc, memòria RAM, registres del tallafoc, connexions actives, foto de la pantalla.

    1. Foto de la pantalla i hora (no altera res). 2. **Memòria RAM**, que ja conté processos i connexions. 3. Connexions actives amb ordres, si no s'ha pogut capturar la memòria. 4. Imatge del disc. 5. Registres del tallafoc: són en un altre equip, però cal **demanar que no se sobreescriguin** des del primer moment. Cada ordre executada també deixa rastre: s'apunta.

??? example "2. Fet, inferència o hipòtesi?"
    a) «L'usuari `mserra` va iniciar sessió a les 02:13:40 UTC.» b) «La Marta va entrar al servidor de matinada.» c) «La contrasenya es podria haver obtingut amb un correu de pesca.»

    a) **Fet**: ho diu el registre. b) **Inferència mal feta**: el registre identifica un **compte**, no una persona. c) **Hipòtesi**: s'ha de comprovar buscant el correu i altres víctimes.

??? example "3. Quan s'ha de notificar?"
    Dilluns a les 9:00, un proveïdor avisa que fa cinc dies van copiar una base amb noms i DNI dels teus clients. Quan venç el termini del RGPD?

    El responsable (tu) en té constància **dilluns a les 9:00**: el termini acaba **dijous a les 9:00**. Els cinc dies són un problema del contracte amb el proveïdor, que havia d'avisar sense dilació. Si falta informació, es notifica igualment i es completa després. Amb DNI, cal valorar si el risc és alt i s'ha d'avisar també les persones.

??? example "4. Una alumna rep amenaces"
    Et demanen que «entris al compte» de qui l'amenaça per saber qui és. Què fas?

    No hi entres: seria un delicte i podria invalidar la prova. L'acompanyes, conserves les captures amb adreça, data i usuari, no respons, i ho derives: direcció i protocol del centre, família si és menor, Mossos o 017. L'autoritat judicial pot demanar les dades a la plataforma; tu, no.

??? example "5. Escriure una recomanació útil"
    Millora: «S'ha de conscienciar els usuaris».

    «Activar l'MFA amb claus FIDO2 per als 14 comptes amb accés remot abans del 31 de gener. Responsable: administració de sistemes. Comprovació: informe del directori amb 14 de 14 comptes i un intent d'accés només amb contrasenya, que ha de fallar. Cost: 14 claus i 6 hores.» La formació hi pot anar **a més**, no en lloc seu.

## Preguntes de repàs

??? question "Per què un resum SHA-256 és un indicador feble?"
    Perquè canviar un sol byte del fitxer en dona un altre. És el que menys costa de canviar a l'atacant.

??? question "Un equip s'està comportant de manera sospitosa. L'apagues?"
    Normalment no: es perdria la memòria. S'aïlla de la xarxa i es captura. Si s'estan xifrant dades, tallar el corrent pot ser la millor opció.

??? question "Quina diferència hi ha entre un fet i una inferència en un informe?"
    El fet el demostra una evidència; la inferència és una conclusió raonada. S'han de presentar per separat.

??? question "Una dada publicada en una xarxa social es pot fer servir lliurement?"
    No. Continua sent una dada personal i cal una finalitat i una base legal.

??? question "Què veu el node de sortida de Tor si la web no fa servir HTTPS?"
    Tot el contingut, tot i que no sap qui és el client.

??? question "L'RPO és de 4 hores i es fa una còpia cada nit. És correcte?"
    No. Es poden perdre fins a 24 hores de dades. Cal copiar com a mínim cada 4 hores.

??? question "Per què s'ha d'eradicar abans de restaurar?"
    Perquè si queda la porta d'entrada o la persistència, l'atacant torna.

??? question "Han copiat dades de clients. Quin és el primer termini legal?"
    72 hores per notificar-ho a l'autoritat de protecció de dades, si hi ha risc per a les persones.
