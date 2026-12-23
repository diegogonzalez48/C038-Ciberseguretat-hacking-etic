# 2. Anàlisi de la seguretat

!!! abstract "Resultat d'aprenentatge"
    **RA2.** Analitza la seguretat aplicant les tècniques d'una possible amenaça.

    A la pràctica: Guia del laboratori · [A1](../a1-etica-legal.md), [A2](../a2-recollida-osint.md), [A3](../a3-vulnerabilitats.md), [A4](../a4-xarxa-wifi.md), [A5](../a5-web.md) i [A6](../a6-explotacio.md).

!!! danger "Primer, el permís"
    Les tècniques d'aquesta pàgina només es poden fer servir en sistemes propis o amb **autorització escrita** i dins de l'abast acordat.

## 2.1 Introducció al Hacking ètic

El **hacking ètic** fa servir les tècniques d'un atacant, amb permís, per trobar i corregir debilitats. El que el diferencia d'un atac no és la tècnica: és l'**autorització**, l'**objectiu** i l'**informe**.

### Tipus de proves

| Prova | Pregunta | Profunditat |
| --- | --- | --- |
| **Anàlisi de vulnerabilitats** | Quines debilitats hi ha? | Àmplia, poc profunda |
| **Test d'intrusió** (*pentest*) | Fins on es pot arribar amb elles? | Un abast concret |
| **Exercici d'equip vermell** | Ens n'adonaríem? | Objectiu realista, sigil·lós |
| **Auditoria** | Complim la norma? | Contra un estàndard |
| **Programa de recompenses** | Què hi troba la comunitat? | Continu, amb regles públiques |

### Quanta informació es dona

| | Caixa negra | Caixa grisa | Caixa blanca |
| --- | --- | --- | --- |
| Es coneix | Res | Part: un usuari, un plànol | Tot: codi, configuració |
| Simula | Un atacant extern | Un empleat o client | Una revisió completa |
| Aprofita el temps | Poc | Bé | Molt bé |

### Equips

**Vermell** ataca, **blau** defensa i **porpra** és la col·laboració de tots dos: cada atac es comprova contra la defensa i se'n millora la detecció.

### Fases d'un test d'intrusió

1. **Preacord**: abast, regles, dates, contactes, autorització.
2. **Reconeixement**.
3. **Escaneig i enumeració**.
4. **Anàlisi de vulnerabilitats**.
5. **Explotació**.
6. **Postexplotació**.
7. **Informe** i segona prova.

Metodologies de referència: **PTES**, **OSSTMM**, **NIST SP 800-115** i **OWASP WSTG** per al web.

### Regles del joc

| Punt | Exemple |
| --- | --- |
| **Abast** | 10.70.0.0/24, sense la impressora |
| **Exclusions** | Cap denegació de servei ni enginyeria social |
| **Horari** | Dilluns a divendres, de 15 a 20 h |
| **Contacte d'emergència** | Telèfon de qui pot aturar la prova |
| **Dades** | Com es guarden i quan s'esborren |
| **Troballa crítica** | S'avisa a l'instant, sense esperar l'informe |

### Ètica professional

Confidencialitat, no fer més mal del necessari, no sortir de l'abast encara que sigui fàcil, i **divulgació coordinada**: si trobes una vulnerabilitat en un producte, avises primer el fabricant i acordeu quan es fa pública.

## 2.2 Normativa vigent

!!! note "Orientació, no assessorament"
    Aquest apartat resumeix les normes que afecten la feina. En un cas real, consulta un professional del dret i el text vigent al [BOE](https://www.boe.es/).

### 2.2.1 Codi penal

| Article | Conducta |
| --- | --- |
| **197** | Descobrir secrets: apoderar-se de missatges o dades reservades |
| **197 bis** | **Accedir a un sistema sense autorització** saltant-se mesures de seguretat, o interceptar transmissions no públiques |
| **197 ter** | Produir o facilitar programes o contrasenyes per cometre els delictes anteriors |
| **249** | Estafa informàtica |
| **264** | Danyar, esborrar o fer inaccessibles dades o programes |
| **264 bis** | Obstaculitzar o interrompre un sistema (denegació de servei) |
| **264 ter** | Produir o facilitar eines per causar els danys anteriors |

Idees importants:

- **No cal fer mal**: només entrar ja és delicte.
- «Estava obert» o «volia avisar» no són autorització.
- Tenir eines de seguretat és legal; el que compta és la **finalitat**.
- Les empreses també poden tenir responsabilitat penal.

### 2.2.2 Llei orgànica de protecció de dades (LOPD)

El nom vigent és **LOPDGDD** (Llei orgànica 3/2018), que complementa el **RGPD** (Reglament UE 2016/679).

Què implica per a qui fa proves de seguretat:

| Situació | Obligació |
| --- | --- |
| La prova pot accedir a dades personals | Contracte d'**encarregat del tractament** |
| Es troben dades personals | Demostrar l'accés amb el **mínim**: una fila tapada, no tota la taula |
| Evidències | Xifrades, amb accés limitat i data d'esborrat |
| Es descobreix una bretxa real | Avisar el client, que és qui ha de notificar |

### 2.2.3 Llei de serveis de la societat de la informació i el comerç electrònic

La **LSSI** (Llei 34/2002) regula els serveis en línia:

- Informació del titular al web (**avís legal**).
- Comunicacions comercials: cal **consentiment previ** i una manera fàcil de donar-se de baixa.
- **Galetes**: informació i consentiment per a les que no són necessàries.
- Contractació electrònica: informació prèvia i confirmació.
- Col·laboració amb les autoritats i retirada de contingut il·lícit.

### Altres normes

| Norma | Àmbit |
| --- | --- |
| **ENS** (RD 311/2022) | Sector públic i els seus proveïdors |
| **NIS2** (UE 2022/2555) | Entitats essencials i importants |
| **DORA** (UE 2022/2554) | Sector financer; exigeix proves de resiliència |
| **CRA** (UE 2024/2847) | Fabricants de productes digitals |
| **Llei de propietat intel·lectual** | Programari, enginyeria inversa |

## 2.3 Riscos i límits de la utilització de dades

Durant una prova passen per les mans contrasenyes, correus i dades de clients. El risc més gran d'un test pot ser **el mateix test**.

| Risc | Límit |
| --- | --- |
| Recollir massa | Només el que cal per demostrar la troballa |
| Desar-ho sense protecció | Disc xifrat, repositori privat |
| Pujar-ho a un servei extern | No enviar fitxers del client a eines en línia sense permís: poden fer-los públics |
| Conservar-ho per sempre | Esborrat segur en la data acordada |
| Fer-ho servir per a una altra cosa | Ni per a formació ni per a demostracions |
| Enganxar-ho en una IA generativa | Tractar-ho com un tercer: sense dades reals ni secrets |

### Principis

**Minimització**, **limitació de la finalitat**, **limitació del termini** i **confidencialitat**. Una dada que no s'ha recollit no es pot filtrar.

### Dades trobades a Internet

Una contrasenya filtrada és pública de fet, però **no es pot fer servir** per entrar en un compte sense autorització. Comprovar si un domini propi apareix en filtracions és legítim; comprar bases robades, no.

### Dades de prova

Al laboratori es treballa amb persones i empreses **inventades**, i amb adreces i dominis reservats per a documentació (`example.com`, `192.0.2.0/24`).

## 2.4 Comprovació de protocols de seguretat. Auditories

### Protocols segurs i insegurs

| Insegur | Problema | Alternativa |
| --- | --- | --- |
| Telnet | Tot en clar | SSH |
| FTP | Credencials en clar | SFTP |
| HTTP | Sense xifrar ni autenticar | HTTPS (TLS 1.2 o 1.3) |
| SNMPv1 i v2c | Comunitat en clar | SNMPv3 |
| SMBv1 | Vulnerable | SMB 3 amb signatura |
| LDAP | Credencials en clar | LDAPS o StartTLS |
| WEP, WPA | Trencats | WPA2 o WPA3 |
| TLS 1.0 i 1.1 | Obsolets | TLS 1.2 o 1.3 |

### Què es comprova en un protocol

1. **Versió**: accepta versions antigues?
2. **Algorismes**: permet xifratges febles?
3. **Autenticació**: valida qui hi ha a l'altra banda?
4. **Certificats**: vigents, amb nom correcte i cadena completa?
5. **Reducció** (*downgrade*): es pot forçar una versió pitjor?

Un protocol segur mal configurat és insegur: HTTPS amb un client que ignora els errors de certificat no protegeix.

### Auditoria

Una **auditoria** compara la realitat amb un **criteri** escrit (ENS, ISO/IEC 27001, CIS, política interna) i recull **evidències**.

| Tipus | Qui la fa |
| --- | --- |
| Primera part (interna) | La mateixa organització |
| Segona part | Un client al seu proveïdor |
| Tercera part | Una entitat independent que certifica |

Fases: planificació, recollida d'evidències (documents, entrevistes, proves), avaluació, informe i seguiment.

| Resultat | Significat |
| --- | --- |
| Conformitat | Es compleix i es pot demostrar |
| No-conformitat menor | Incompliment puntual |
| No-conformitat major | El control no existeix o no funciona |
| Observació | Es podria millorar |

Complir no és el mateix que ser segur: una auditoria mira si hi ha còpies; un bon tècnic mira si es poden **restaurar**.

## 2.5 Recollida d'informació tècnica (sistemes, serveis, infraestructures i altres)

Com més se sap de l'objectiu, menys soroll es fa després.

| | Passiva | Activa |
| --- | --- | --- |
| Contacte amb l'objectiu | No | Sí |
| Deixa rastre | No al seu sistema | Sí |
| Exemples | DNS públic, certificats, cercadors | Escaneig de ports, enumeració |
| Autorització | Segons les dades | **Sempre** |

### Què es busca

| Àmbit | Informació |
| --- | --- |
| **Infraestructura** | Rangs d'adreces, dominis, proveïdors, núvol |
| **Sistemes** | Equips actius, sistema operatiu |
| **Serveis** | Ports, programari i versió |
| **Aplicacions** | Tecnologia, rutes, formularis, API |
| **Persones** | Format dels correus, càrrecs |
| **Documents** | Metadades, configuracions publicades |

### Escaneig de ports

| Estat | Què vol dir |
| --- | --- |
| **Obert** | Hi ha un servei que respon |
| **Tancat** | L'equip respon, però no hi ha servei |
| **Filtrat** | No se sap: un tallafoc ho impedeix |

| Tècnica | Com funciona |
| --- | --- |
| **Connexió completa** | Acaba l'encaixada TCP; no necessita privilegis i queda registrada |
| **SYN** | Envia SYN i no completa la connexió; més ràpida |
| **UDP** | Lenta: molts serveis no responen si la petició no és vàlida |
| **Detecció de versió** | Interroga el servei per identificar-lo |

L'**enumeració** va més enllà: noms d'usuari, recursos compartits, polítiques i estructura del directori.

### Com es defensa

Menys informació pública, serveis innecessaris tancats, segmentació, alertes d'escaneig i **esquers** (*honeypots*) que ningú hauria de tocar.

## 2.6 Anàlisi de vulnerabilitats (sistemes, serveis, infraestructures i altres)

### Vocabulari

| Terme | Significat |
| --- | --- |
| **Vulnerabilitat** | Debilitat que es pot aprofitar |
| **Amenaça** | Qui o què la podria aprofitar |
| **Risc** | Probabilitat × impacte |
| **Exploit** | Codi o mètode que l'aprofita |
| **Dia zero** | Es coneix o s'explota abans que hi hagi pedaç |

### Identificadors

| Sigla | Què és |
| --- | --- |
| **CVE** | Una vulnerabilitat concreta d'un producte |
| **CWE** | El **tipus** d'error (CWE-89: injecció SQL) |
| **CPE** | Nom normalitzat d'un producte i versió |
| **CVSS** | Gravetat, de 0 a 10 |
| **EPSS** | Probabilitat que s'exploti els 30 dies següents |
| **KEV** | Catàleg de CISA de les que s'exploten |

| CVSS | Gravetat |
| --- | --- |
| 0,1–3,9 | Baixa |
| 4,0–6,9 | Mitjana |
| 7,0–8,9 | Alta |
| 9,0–10,0 | Crítica |

### Procés

1. **Inventari** del que s'ha d'analitzar.
2. **Escaneig**, amb credencials si es pot: veu molt més.
3. **Validació**: descartar falsos positius.
4. **Priorització**: gravetat, explotació, exposició i valor de l'actiu.
5. **Tractament**: corregir, mitigar, acceptar o eliminar.
6. **Comprovació**.

| Resultat | Problema que causa |
| --- | --- |
| **Fals positiu** | Es perd temps; l'equip deixa de creure l'eina |
| **Fals negatiu** | Es creu que és segur i no ho és |

Un fals positiu típic: la distribució ha corregit l'error **sense canviar** el número de versió (*backport*), i l'escàner només mira el número.

### On es busquen

| Àmbit | Debilitats habituals |
| --- | --- |
| Sistemes | Pedaços, permisos, serveis sobrants |
| Serveis | Versions, configuració per defecte, xifratge |
| Xarxa | Segmentació, protocols de capa 2, gestió exposada |
| Web | OWASP Top 10 |
| Identitat | Contrasenyes, privilegis, comptes antics |
| Núvol | Emmagatzematge públic, claus filtrades, permisos amplis |
| Persones | Pesca, procediments febles |

## 2.7 Explotació de vulnerabilitats (sistemes, serveis, infraestructures i altres)

**Explotar** demostra que una debilitat té un impacte real. No sempre cal: si explotar pot fer caure un servei, n'hi ha prou amb l'evidència de la versió i la configuració.

### Decidir si s'explota

| Pregunta | Si la resposta és no |
| --- | --- |
| És dins de l'abast? | No es fa |
| Es pot fer sense posar en risc el servei? | S'acorda abans amb el client, o no es fa |
| Hi ha manera de desfer-ho? | Es pregunta |
| Aporta alguna cosa a l'informe? | No cal |

### Famílies de tècniques

| Família | Idea | Què la frena |
| --- | --- | --- |
| **Corrupció de memòria** | S'escriu fora de l'espai reservat i es desvia l'execució | ASLR, memòria no executable, llenguatges segurs |
| **Injecció** | Les dades es tracten com a ordres | Separar codi i dades |
| **Errors de lògica** | L'aplicació permet una seqüència no prevista | Disseny i proves |
| **Configuració** | Permisos o valors per defecte | Línies de base |
| **Credencials** | Endevinar-les o reutilitzar-les | MFA, bloqueig, claus d'accés |
| **Xarxa** | Posar-se al mig | Xifratge, seguretat de capa 2 |
| **Enginyeria social** | Enganyar una persona | Formació i procediments |

### Atacs a contrasenyes

| Atac | Com és |
| --- | --- |
| **Força bruta** | Totes les combinacions |
| **Diccionari** | Paraules probables, amb regles |
| **Ruixat** (*password spraying*) | **Una** contrasenya comuna contra molts comptes: evita el bloqueig |
| **Farciment de credencials** | Parelles filtrades en altres llocs |
| **Fora de línia** | Contra resums robats: sense límit d'intents |

### Després de l'accés

| Fase | Objectiu | Detecció |
| --- | --- | --- |
| **Escalada de privilegis** | Passar d'usuari a administrador | Canvis de grup, ús de `sudo` |
| **Moviment lateral** | Arribar a altres equips | Connexions entre estacions |
| **Persistència** | Continuar-hi després d'un reinici | Tasques, serveis, comptes nous |
| **Comandament i control** | Rebre ordres | Connexions periòdiques a fora |
| **Extracció** | Treure dades | Volum i destinació inusuals |

En un test real, la persistència i l'extracció només se **simulen** o es fan amb dades de prova, si s'ha acordat.

### Deixar-ho com estava

Es tanquen les sessions, s'esborren fitxers i comptes creats, i s'entrega una **llista del que s'ha tocat**. Els exploits públics poden portar codi maliciós: no se n'executa cap sense llegir-lo i provar-lo abans al laboratori.

## 2.8 Realització d'informes i proposta de millora

L'informe és **el producte** que rep el client. Una intrusió brillant mal explicada no millora res.

### Estructura

1. **Resum executiu**: risc global, tres missatges i què s'ha de fer primer.
2. Abast, dates, metodologia i limitacions.
3. Resum de troballes per gravetat.
4. **Fitxes** de cada troballa.
5. Cadena d'atac: com es combinen.
6. **Proposta de millora**.
7. Annexos.

### Fitxa

| Camp | Contingut |
| --- | --- |
| Títol i identificador | Clar i sense tecnicismes innecessaris |
| Gravetat | CVSS amb el vector, i risc en aquest context |
| Actius afectats | Llista |
| Descripció i causa | Per què passa |
| Evidència | Reproduïble i amb dades tapades |
| Impacte | Què podria passar al negoci |
| **Recomanació** | Concreta: què, on i com |
| Referències | CVE, CWE, guia del fabricant |

### Proposta de millora

| Termini | Criteri | Exemple |
| --- | --- | --- |
| **Immediat** | Risc alt, esforç baix | Tancar el port, canviar la contrasenya |
| **Curt** | Risc alt, esforç mitjà | Aplicar pedaços, MFA |
| **Mitjà** | Causa de fons | Segmentar la xarxa, gestionar vulnerabilitats |
| **Continu** | Organització | Formació, revisió periòdica |

Cada acció té **responsable**, **termini** i **comprovació**. Es destaca també **el que funciona bé**: és informació útil i ajuda a mantenir-ho.

### Lliurament

L'informe es xifra, es numera i s'entrega només a qui consta al contracte. Després de les correccions es fa una **segona prova** (*retest*), que és el que tanca realment la troballa.

## Complements

### Quan una prova surt malament

Si un servei cau: s'atura la prova, s'avisa el contacte d'emergència, es dona el registre del que s'ha fet i s'ajuda a recuperar-lo. Per això s'anota **cada ordre amb l'hora**.

### Limitacions que cal escriure

Un test mira **un moment** i **un abast**. «No s'han trobat vulnerabilitats» no vol dir que no n'hi hagi.

## Preguntes de repàs

??? question "Trobes un servidor sense contrasenya a Internet i hi entres per avisar el propietari. És hacking ètic?"
    No. Sense autorització és un accés il·lícit, encara que la intenció sigui bona. Es pot avisar sense entrar-hi.

??? question "Durant el test descobreixes una subxarxa que no surt a l'abast i sembla vulnerable. Què fas?"
    No la toques. Ho comuniques al client i, si vol, s'amplia l'abast per escrit.

??? question "Quina diferència hi ha entre CVE i CWE?"
    CVE identifica una vulnerabilitat concreta d'un producte; CWE, el tipus d'error.

??? question "Un port surt «filtrat». Hi ha un servei?"
    No se sap: alguna cosa, normalment un tallafoc, impedeix saber-ho.

??? question "L'escàner diu que l'OpenSSH és vulnerable, però el sistema està actualitzat. Què pot passar?"
    Que la distribució hagi corregit l'error sense canviar el número de versió. Es comprova amb els avisos de la distribució.

??? question "Per què el ruixat de contrasenyes evita el bloqueig de comptes?"
    Perquè fa molt pocs intents a cada compte i els reparteix entre molts usuaris.

??? question "Has demostrat que pots llegir la taula de clients. Quantes files poses a l'informe?"
    Una o dues, amb les dades tapades: n'hi ha prou per demostrar-ho.

??? question "Què converteix una troballa en «tancada»?"
    Una segona prova que demostra que ja no es pot reproduir.
