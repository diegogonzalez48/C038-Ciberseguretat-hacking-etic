# A5 · Auditoria d'aplicacions web

> **RA2.** Analitza la seguretat aplicant les tècniques d'una possible amenaça.

!!! abstract "A5 · Auditoria d'aplicacions web (16 h, setmanes 18–23)"
    - **Pt5.1** Proxy d'intercepció (Burp Suite, ZAP) i mapa de l'aplicació.
    - **Pt5.2** Autenticació i autorització: sessions, IDOR i control d'accés.
    - **Pt5.3** Injecció SQL, XSS i càrrega de fitxers sobre aplicacions vulnerables.
    - **Pt5.4** Auditoria de configuració (capçaleres, TLS) dels llocs de 0375 i informe.
    - **D5** Informe web. **PP2 i Q2** a la setmana 23.

!!! danger "Només contra les aplicacions del laboratori"
    Les proves es fan contra DVWA, Juice Shop i les còpies dels llocs de 0375 al laboratori aïllat, amb
    l'*scope* del proxy limitat a aquestes adreces. No s'auditen llocs web de tercers.

## 1. Bases del web

Una petició **HTTP** té mètode (`GET`, `POST`…), capçaleres i, de vegades, cos; la resposta té un codi
(`200`, `302`, `403`, `500`), capçaleres i cos. L'estat de sessió es manté amb **galetes** (`Set-Cookie`).
Capçaleres de seguretat rellevants: `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options`,
`Set-Cookie` amb `HttpOnly`, `Secure` i `SameSite`.

## 2. Metodologia: OWASP WSTG i Top 10:2025

La **OWASP Web Security Testing Guide** descriu les proves per àrees (configuració, autenticació, autorització,
sessions, validació d'entrada…). L'**OWASP Top 10** és la llista de les deu categories de risc més rellevants;
l'edició de 2025 (publicada el novembre de 2025, versió final el gener de 2026) encapçala per **control d'accés
trencat** i incorpora dues categories noves: **fallades a la cadena de subministrament de programari** i
**gestió incorrecta de condicions excepcionals**.

| 2025 | Categoria |
| --- | --- |
| A01 | Broken Access Control (control d'accés trencat) |
| A02 | Security Misconfiguration (configuració insegura) |
| A03 | Software Supply Chain Failures (cadena de subministrament) |
| A04 | Cryptographic Failures (criptografia) |
| A05 | Injection (injecció, inclòs XSS) |
| A06 | Insecure Design (disseny insegur) |
| A07 | Authentication Failures (autenticació) |
| A08 | Software & Data Integrity Failures (integritat) |
| A09 | Logging & Alerting Failures (registre i alertes) |
| A10 | Mishandling of Exceptional Conditions (condicions excepcionals) |

## 3. El proxy d'intercepció

Un proxy com **Burp Suite** o **ZAP** es posa entre el navegador i l'aplicació: deixa veure, aturar i modificar
cada petició. Passos habituals: configurar el navegador cap al proxy, instal·lar-ne el certificat, limitar
l'*scope* a l'objectiu del laboratori, recórrer l'aplicació per omplir el mapa i fer servir el repetidor per
modificar peticions. El descobriment de continguts (directoris i fitxers no enllaçats) es fa amb `ffuf` o amb
l'escàner del proxy.

## 4. Vulnerabilitats principals (concepte i defensa)

| Vulnerabilitat | En què consisteix | Com es preveu |
| --- | --- | --- |
| **Control d'accés trencat / IDOR** | Accedir a recursos d'altres usuaris canviant un identificador, o a funcions sense permís | Comprovar l'autorització al servidor per a cada recurs |
| **Injecció SQL** | L'entrada de l'usuari altera una consulta a la base de dades | Consultes parametritzades, mínim privilegi |
| **XSS** (reflectit, emmagatzemat, DOM) | Injectar codi que s'executa al navegador d'altres usuaris | Codificació de sortida, `Content-Security-Policy` |
| **Càrrega de fitxers insegura** | Pujar un fitxer executable o sortir del directori previst | Validar tipus i contingut al servidor, desar fora de l'arrel web |
| **Autenticació feble** | Contrasenyes febles, enumeració d'usuaris, sessions mal gestionades | Polítiques de contrasenya, bloqueig, galetes segures |

A la pràctica, cada categoria es treballa contra DVWA i Juice Shop, que la contenen a propòsit, i s'observa
l'efecte amb el proxy. L'objectiu és **reconèixer-la i saber-la corregir**, no memoritzar càrregues concretes.

### Eines de suport

- **sqlmap**: automatitza la detecció i l'explotació d'injecció SQL (al laboratori, amb l'*scope* limitat).
- **Nikto** i **testssl.sh**: configuració del servidor i qualitat de la configuració TLS.

## 5. Auditoria dels llocs de 0375

Sobre les còpies dels llocs d'Apache, Nginx i IIS: capçaleres de seguretat, versió de TLS i xifratges,
mètodes HTTP permesos, pàgines d'error i informació que revelen. Les troballes es comuniquen a l'equip de C037,
que les corregeix com a bona pràctica de seguretat web.

## 6. L'informe web

Cada troballa: títol, categoria OWASP, gravetat (CVSS), descripció, passos de reproducció, evidència (petició i
resposta) i recomanació. El resum executiu tradueix el risc a llenguatge de negoci.

## Autoavaluació

??? question "Què és un IDOR i a quina categoria del Top 10 pertany?"
    Accedir a un recurs d'un altre usuari canviant-ne l'identificador perquè el servidor no comprova l'autorització; és control d'accés trencat (A01).

??? question "Per què les consultes parametritzades aturen la injecció SQL?"
    Perquè separen el codi de la consulta de les dades: l'entrada de l'usuari mai s'interpreta com a part de la instrucció SQL.

??? question "Quina diferència hi ha entre XSS reflectit i emmagatzemat?"
    El reflectit torna en la resposta d'una petició concreta; l'emmagatzemat es desa al servidor i afecta tothom qui vegi la pàgina.

??? question "Per què es limita l'scope al proxy abans de començar?"
    Perquè les eines no enviïn peticions a objectius fora de l'abast autoritzat.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 2e Analitza les vulnerabilitats (sistemes, serveis, infraestructures i altres). | 2, 3, 4 |
| 2f* Explota les vulnerabilitats, només a l'entorn aïllat i dins de l'abast. | 4 |
| 2g Realitza un informe i proposta de millora. | 5, 6 |
| 2h* Interpreta documentació professional en llengua anglesa. | 2 (OWASP WSTG i Top 10) |
