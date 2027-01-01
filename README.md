# C038 · Ciberseguretat i hacking ètic (ASIX2)

**🌐 Web dels apunts: <https://diegogonzalez48.github.io/C038-Ciberseguretat-hacking-etic/>**

Apunts de teoria del mòdul **C038 (MP22) Ciberseguretat i hacking ètic** del CFGS ASIX, perfil professional
en ciberseguretat, organitzats per activitats (A1–A8) i resultats d'aprenentatge (RA1 i RA2).

> ⚠️ **Avís.** Totes les tècniques d'aquests apunts es practiquen **només al laboratori aïllat i dins de
> l'abast autoritzat de cada enunciat**, després d'haver signat el compromís ètic. Fer-les servir contra
> sistemes sense autorització és delicte (Codi Penal, art. 197 bis i següents). Vegeu la pàgina «Laboratori i normes».

| Activitat | Tema | RA |
| --- | --- | --- |
| [A1](docs/a1-etica-legal.md) | Hacking ètic, marc legal i laboratori segur | RA2 |
| [A2](docs/a2-recollida-osint.md) | Recollida d'informació, OSINT i ciberintel·ligència | RA1, RA2 |
| [A3](docs/a3-vulnerabilitats.md) | Anàlisi de vulnerabilitats i auditoria de protocols | RA2 |
| [A4](docs/a4-xarxa-wifi.md) | Atacs a la xarxa local i sense fils | RA2 |
| [A5](docs/a5-web.md) | Auditoria d'aplicacions web | RA2 |
| [A6](docs/a6-explotacio.md) | Explotació, post-explotació i informe de pentest | RA2 |
| [A7](docs/a7-forense.md) | Anàlisi forense i resposta a incidents | RA1 |
| [A8](docs/a8-informe-contingencia.md) | Informe de ciberseguretat i pla de contingència | RA1, RA2 |

## Web

El web es genera amb [Zensical](https://zensical.org/) (successor de Material for MkDocs, que llegeix el mateix
`mkdocs.yml`) i es publica a GitHub Pages automàticament amb cada `push` a `main`.

Per activar-ho la primera vegada: **Settings → Pages → Build and deployment → Source: GitHub Actions**.

## Treballar en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes -r requirements.txt
zensical serve          # http://127.0.0.1:8000
```

Les pàgines són fitxers Markdown a `docs/`; el menú es defineix a `mkdocs.yml`.

## Manteniment

El web és estàtic: el risc és a la cadena de construcció (Python, Zensical i les actions), no al servidor.
Aquest repositori comparteix la plantilla de manteniment amb MP07, MP08 i MP14.

| Component | Versió fixada | Fi de suport |
| --- | --- | --- |
| Zensical (generador) | 0.1.8 (beta, MIT) | sense data; manté `mkdocs.yml` |
| Python (CI) | 3.14 | 31/10/2030 |
| Runner de GitHub Actions | `ubuntu-26.04` | 29/05/2031 |
| Actions (checkout, setup-python, pages) | fixades per SHA | Node 24: 30/04/2028 |

**Automàtic**

- Dependabot obre cada dilluns una PR agrupada si hi ha versions noves (amb 7 dies d'espera).
- El workflow *Auditoria de seguretat* passa `pip-audit` (PyPI i OSV) a cada *push*, PR i l'1 de cada mes, i revisa els enllaços externs.
- Cal tenir actives les alertes de Dependabot i el *secret scanning* amb *push protection* a *Settings → Advanced Security*.

**Revisions manuals**: cada setembre, fusionar les PR pendents i revisar aquesta taula; abans de l'octubre de
2030, passar a Python 3.15; abans del maig de 2031, canviar el runner a la següent LTS d'Ubuntu.

### Actualitzar les dependències a mà

```bash
pip install pip-tools
pip-compile --generate-hashes --strip-extras --allow-unsafe -o requirements.txt requirements.in
pip-compile --generate-hashes --strip-extras --allow-unsafe -o .github/audit/requirements.txt .github/audit/requirements.in
```

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Els textos oficials del currículum són de la Generalitat de Catalunya.
