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

[![De l'autorització a l'informe i la segona prova, en set fases](../assets/images/fases-test.svg){ width="800" loading=lazy }](../assets/images/fases-test.svg)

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

## Aprofundiment

### Què veu l'altra banda quan s'escaneja

Laboratori aïllat: un equip amb un servidor web al port 80, cap servei al 22 i un tallafoc que **descarta** el 3306.

```text
PORT      STATE     SERVICE  REASON
22/tcp    closed    ssh      reset ttl 64
80/tcp    open      http     syn-ack ttl 64
3306/tcp  filtered  mysql    no-response
```

La columna `REASON` ensenya la prova darrere de cada estat. La captura feta **a l'equip escanejat**:

```text
10.70.0.66.40506 > 10.70.0.10.22: Flags [S]
10.70.0.10.22 > 10.70.0.66.40506: Flags [R.]        ← tancat: respon amb un reset
10.70.0.66.40506 > 10.70.0.10.80: Flags [S]
10.70.0.10.80 > 10.70.0.66.40506: Flags [S.]        ← obert
10.70.0.66.40506 > 10.70.0.10.80: Flags [R]         ← no completa la connexió
```

Com que l'encaixada no s'acaba, l'**aplicació web no registra res**; el tallafoc i l'IDS, sí. Un comptador de SYN per sobre de 20 per segon va recollir **970** dels 1 000 paquets d'un escaneig de mil ports. Conclusió per a l'equip blau: els registres de l'aplicació no serveixen per veure un escaneig, cal mirar la **xarxa**.

El camp `SERVICE` és només el nom habitual del port. La versió real demana preguntar al servei (`-sV`), i això **sí** que queda als seus registres.

### Puntuar amb CVSS

El vector descriu la vulnerabilitat i la nota en surt sola. Cinc casos calculats amb CVSS 3.1:

| Cas | Vector | Nota |
| --- | --- | --- |
| Injecció SQL sense autenticar | `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` | **9,8** crítica |
| Elevació de privilegis local | `AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` | **7,8** alta |
| Un client veu dades d'altres (IDOR) | `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` | **6,5** mitjana |
| XSS reflectit | `AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N` | **6,1** mitjana |
| SNMP amb comunitat pública, només lectura | `AV:A/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N` | **4,3** mitjana |

| Mètrica | Pregunta |
| --- | --- |
| **AV** | Des d'on? Xarxa (N), xarxa adjacent (A), local (L), físic (P) |
| **AC** | Calen condicions especials? |
| **PR** | Quins privilegis cal tenir abans? |
| **UI** | Cal que una persona hi faci alguna cosa? |
| **S** | L'efecte surt del component vulnerable? |
| **C / I / A** | Impacte en confidencialitat, integritat i disponibilitat |

Errades freqüents: posar `C:H/I:H/A:H` «per si de cas», oblidar `UI:R` a l'XSS i fer servir la nota base com si fos el **risc**. El mateix IDOR amb **CVSS 4.0** dona **7,1** (alta): sempre s'escriu **la versió i el vector**, no només el número.

### Del CVSS al risc

| | Impacte baix | Impacte mitjà | Impacte alt |
| --- | --- | --- | --- |
| **Probabilitat alta** | Mitjà | Alt | Crític |
| **Probabilitat mitjana** | Baix | Mitjà | Alt |
| **Probabilitat baixa** | Baix | Baix | Mitjà |

La probabilitat surt de l'exposició, de si hi ha exploit públic (EPSS, KEV) i dels controls existents. L'impacte, de **què hi ha** al sistema. Aquell IDOR amb dades de salut: probabilitat alta, impacte alt, **crític**, amb una nota base mitjana.

### Encadenar troballes

Tres troballes que per separat semblen poca cosa:

1. *Baixa*: la web mostra el format dels correus (`nom.cognom@`).
2. *Mitjana*: el portal no limita els intents.
3. *Mitjana*: no hi ha MFA a la VPN.

Juntes, són un camí: llista d'usuaris → ruixat amb una contrasenya comuna → accés a la xarxa interna. L'informe ha d'explicar la **cadena** i dir quina baula és més barata de trencar. Aquí, l'MFA inutilitza les altres dues.

### Falsos positius: com es comproven

L'escàner diu «OpenSSH 9.6 vulnerable a CVE-…». Abans d'escriure-ho:

```bash
ssh -V                                   # versió anunciada
apt changelog openssh-server | grep CVE  # Debian i Ubuntu: hi surt corregida?
rpm -q --changelog openssh | grep CVE    # AlmaLinux i RHEL
```

| Resultat | Què s'escriu |
| --- | --- |
| La distribució l'ha corregida | No és una troballa. S'anota com a fals positiu, amb la prova |
| No corregida i accessible | Troballa, amb versió exacta |
| No corregida, però la funció està desactivada | Observació: risc baix, actualitzar igualment |
| No es pot comprovar | «Possible, pendent de confirmar». **Mai** com a certa |

### Contrasenyes: el que pot fer cadascú

| Escenari | Ritme | Què el frena |
| --- | --- | --- |
| En línia, contra el servei | Pocs intents per minut | Límit, bloqueig, MFA |
| Ruixat, una contrasenya per a tothom | Un intent per compte cada estona | Llista de contrasenyes prohibides, MFA, alerta global i no per compte |
| Fora de línia, resum ràpid (NTLM, SHA-256) | Milers de milions per segon | **Longitud**; res més no hi arriba |
| Fora de línia, resum lent (Argon2id, bcrypt) | Pocs milers per segon | La mateixa funció |

Una contrasenya aleatòria de 8 lletres i xifres (62⁸ combinacions, uns 48 bits) dura com a molt **6 hores** a 10 000 milions d'intents per segon. Amb 12 caràcters, **10 000 anys**. Per això, a l'informe, la recomanació no és «posar símbols», sinó longitud, llista de prohibides, MFA i una funció lenta per desar-les.

Quan un test inclou contrasenyes, es lliuren **estadístiques** («el 34 % surten en un diccionari públic»), mai la llista d'usuaris amb la seva contrasenya.

### Atac i defensa, cara a cara

| Tècnica | Rastre que deixa | Detecció | Correcció de fons |
| --- | --- | --- | --- |
| Escaneig de ports | Molts SYN i pocs establerts | Llindar al tallafoc o IDS | Segmentació, menys serveis |
| ARP spoofing | Una MAC amb dues IP; ARP sense petició prèvia | DAI, arpwatch | DAI i xifratge |
| Ruixat de contrasenyes | Molts comptes, un origen, un error cadascun | Agrupar errors **per origen** | MFA |
| Injecció SQL | Cometes, `UNION`, molts errors 500 | WAF, registre de l'aplicació | Consultes parametritzades |
| Elevació de privilegis | Canvi de grup, `sudo` inusual | `auditd`, 4672, 4732 | Pedaços, mínim privilegi |
| Moviment lateral | Connexions entre estacions | Tallafoc local amb registre | Bloqueig entre estacions, comptes separats |
| Comandament i control | Connexions regulars al mateix destí | Regularitat i domini nou | Sortida filtrada per *proxy* |

En un exercici **porpra**, cada fila es converteix en tres preguntes: s'ha fet?, s'ha vist?, quant s'ha trigat? La resposta «s'ha fet i ningú ho ha vist» és una troballa per si mateixa, encara que l'atac fallés.

### El dret, amb casos

| Situació | Valoració orientativa |
| --- | --- |
| Entrar al Wi-Fi obert d'un bar i navegar | Permès per a clients |
| Capturar el trànsit dels altres clients | Interceptació de transmissions no públiques: **197 bis** |
| Provar `admin/admin` a l'encaminador del veí | Encara que funcioni i no es toqui res, accés sense autorització: **197 bis** |
| Baixar i provar una eina al propi laboratori | Legal: la finalitat no és delictiva |
| Vendre accessos a servidors compromesos | **197 ter** |
| Tombar el web de l'institut el dia de l'examen | **264 bis**, i responsabilitat civil |
| Un client autoritza provar una aplicació allotjada en un proveïdor de núvol | Cal mirar també la **política de proves del proveïdor** |
| El client autoritza, però el servidor és d'una altra empresa | L'autorització **no val**: l'ha de donar qui n'és titular |

### IA en les proves de seguretat

Els assistents ajuden a resumir registres, explicar codi i redactar. Tres límits:

- **Dades**: res del client a un servei extern sense permís escrit.
- **Veracitat**: s'inventen CVE, opcions i referències. Tot es comprova a la font.
- **Responsabilitat**: qui signa l'informe respon de cada línia, l'hagi escrit qui l'hagi escrit. Un agent que executa ordres sol ha de tenir l'**abast** imposat per la xarxa, no per una instrucció.

### Una troballa ben escrita

> **T-03. Un client pot veure les factures d'altres clients**
>
> **Gravetat:** mitjana, 6,5 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N). **Prioritat:** crítica, perquè afecta les dades fiscals de tots els clients.
>
> **Descripció.** L'aplicació mostra la factura indicada a l'adreça sense comprovar de qui és.
>
> **Evidència.** Amb el compte de prova `client-a`, canviant el número s'ha obtingut una factura de `client-b`, també de prova. Captura 7, 14/12/2026, 16:20.
>
> **Causa.** La consulta filtra per número de factura i no per client (CWE-639).
>
> **Recomanació.** Afegir a la consulta el client de la sessió i revisar les altres sis pantalles que reben un identificador. Mentrestant, desactivar la descàrrega.
>
> **Verificació.** Repetir la prova: ha de respondre 404.

Fixeu-vos que s'han fet servir **dos comptes de prova**: no ha calgut veure cap dada real.

## Exercicis resolts

??? example "1. És dins de l'abast?"
    Abast: `botiga.example` i 192.0.2.0/28. Exclusions: denegació de servei i el proveïdor de pagament. Classifica: a) 192.0.2.14; b) 192.0.2.20; c) `blog.botiga.example`, que apunta a 198.51.100.7; d) la pàgina de pagament que s'obre dins de la botiga.

    a) **Sí**: el /28 va de la .0 a la .15. b) **No**: és fora del /28. c) **Dubtós**: el nom és un subdomini, però l'adreça és d'un tercer. S'atura i es pregunta. d) **No**: està exclosa. En cas de dubte, sempre per escrit.

??? example "2. Calcular el vector"
    Una impressora permet, des de la mateixa xarxa i sense contrasenya, descarregar els documents escanejats. No es poden modificar ni aturar la impressora.

    `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` si s'hi arriba encaminant; si només és accessible des del mateix segment, `AV:A`. Amb `AV:N` dona **7,5** (alta) i amb `AV:A`, **6,5** (mitjana). La pregunta clau és si el protocol és encaminable, no on era l'auditor.

??? example "3. El ruixat que ningú va veure"
    240 comptes, un error a cadascun entre les 7:55 i les 8:10, tots des de la mateixa adreça. El bloqueig salta amb 5 errors. Per què no va avisar i què proposes?

    Cada compte només en té un: mai no s'arriba a 5. Cal una regla que compti **comptes diferents per origen**: per exemple, més de 10 en 10 minuts. L'hora d'entrada és triada per confondre's amb errors normals. Després: comprovar si algun dels 240 va **entrar** des d'aquella adreça.

??? example "4. Una mala evidència"
    L'informe porta una captura amb 50 clients reals per demostrar una injecció SQL. Què hi ha malament?

    Vulnera la **minimització**: n'hi havia prou amb el nombre de files (`COUNT(*)`), els noms de les columnes o una fila tapada. A més, l'informe passa a contenir dades personals i s'ha de protegir com a tal. Se substitueix la captura, s'esborra l'original i s'avisa el client.

??? example "5. Prioritzar la proposta de millora"
    Tens 10 dies i: MFA a la VPN (2 dies), segmentar la xarxa (30 dies), tancar Telnet en 8 commutadors (1 dia), canviar una contrasenya per defecte (10 minuts), formació (5 dies). Què proposes?

    Avui: la contrasenya. Aquesta setmana: Telnet i MFA (3 dies). Amb la resta, el **disseny** de la segmentació i una primera zona per als servidors de còpies. La formació, al mes següent. Es presenta amb el que queda pendent i el risc que s'accepta mentrestant, signat per direcció.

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
