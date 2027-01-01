"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def laboratori():
    d = Dibuix("laboratori-c038", 470, "El laboratori no té sortida, i s'ha de demostrar",
        "La VLAN 700 té Kali i els objectius: Metasploitable, DVWA i Juice Shop, dc01 i srv-web. La VLAN 701 té els equips de xarxa físics. Cap de les dues no té camí cap a la xarxa del centre.")
    d.caixa(28, 62, 744, 44, GRIS_C, SUAU, 9, 1.8); d.text(400, 90, "Xarxa del centre i internet", 15, SUAU, pes=700); d.linia([(400, 108), (400, 152)], VERMELL, 3, "6 4"); d.creu(400, 130); d.text(424, 135, "sense encaminament", 14, VERMELL, "start", 600)
    d.zona(28, 156, 480, 226, "VLAN 700 · 10.70.0.0/24 · Proxmox", "v"); d.zona(526, 156, 246, 226, "VLAN 701 · equips físics", "l")
    d.pc(92, 276, TINTA); d.text(92, 320, "kali", 15, pes=700); d.text(92, 339, ".5", 14, SUAU, mono=True)
    for i, (n, ip, s) in enumerate((("meta2", ".10", "Metasploitable 2"), ("docker", ".20", "DVWA i Juice Shop"), ("dc01", ".30", "Windows Server 2025"), ("srv-web", ".40", "còpia dels serveis"))): y = 190 + i * 47; d.caixa(222, y, 270, 40, FONS, VERMELL, 7, 1.5); d.text(236, y + 25, n, 15, VERMELL, "start", 700); d.text(302, y + 25, ip, 14, SUAU, "start", mono=True); d.text(346, y + 25, s, 13, anc="start"); d.linia([(122, 276), (218, y + 20)], SUAU, 2, fletxa=True)
    for i, (t, s) in enumerate((("Commutadors Catalyst", "port mirall"), ("Aironet 1200", "Wi-Fi antic"), ("DIR-882", "OpenWrt"), ("IPFire, OPNsense", "tallafocs"))): d.text(542, 212 + i * 42, t, 14, anc="start", pes=700); d.text(542, 230 + i * 42, s, 13, SUAU, "start")
    d.nota(398, "Primera tasca de l'A1: comprovar, des de kali, que no s'arriba a fora. Si s'hi arriba, s'atura tot i s'avisa.", "Les adreces són d'exemple. Només es toquen els objectius que surten al teu abast signat.")
    return d


def fases():
    d = Dibuix("fases-test", 420, "Un test d'intrusió comença i acaba amb papers",
        "Preacord, reconeixement, escaneig, anàlisi, explotació, postexplotació i informe. Sense autorització signada no es pot començar. Després de l'informe es corregeix i es torna a provar.")
    f = (("v", "1 · Preacord", "abast, dates, permís"), ("b", "2 · Reconeixement", "què és públic"), ("b", "3 · Escaneig", "què respon"), ("l", "4 · Anàlisi", "què és vulnerable"))
    d.cadena(104, f, 72, 28, 772, 24); g = (("t", "7 · Informe", "risc i solució"), ("o", "6 · Postexplotació", "fins on s'arriba"), ("o", "5 · Explotació", "només si aporta"))
    w = (744 - 72) / 4; xs = [28 + w / 2 + i * (w + 24) for i in range(4)]
    for x, (c, t, s) in zip(xs[1:], g): d.bloc(x, 230, w, 72, t, s, c=c)
    d.linia([(xs[3], 142), (xs[3], 191)], TINTA, 2.6, fletxa=True)
    for a, b in ((3, 2), (2, 1)): d.linia([(xs[a] - w / 2 - 2, 230), (xs[b] + w / 2 + 2, 230)], TINTA, 2.6, fletxa=True)
    d.bloc(xs[0], 230, w, 72, "Segona prova", "s'ha corregit?", c="t", ple=True); d.linia([(xs[1] - w / 2 - 2, 230), (xs[0] + w / 2 + 2, 230)], TEAL, 2.6, fletxa=True)
    d.caixa(28, 156, 560, 24, VERMELL_C, VERMELL, 6, 1.5); d.text(308, 173, "Sense autorització escrita, a partir d'aquí pot ser delicte", 13.5, VERMELL, pes=700)
    d.nota(286, "L'abast diu què es pot tocar, quan i amb qui es parla si alguna cosa cau.", "Una prova que pot aturar un servei s'acorda abans. Si no aporta res a l'informe, no es fa.", "El que es troba es protegeix: les dades del client s'esborren quan s'acaba.")
    d.text(400, 400, "El producte de la feina és l'informe, no haver entrat.", 15, TEAL, pes=700)
    return d


def volatil():
    d = Dibuix("ordre-volatilitat", 432, "Primer, el que desapareix abans",
        "L'ordre de volatilitat de l'RFC 3227: registres del processador, memòria i connexions, fitxers temporals, disc, registres remots, configuració i còpies de seguretat.")
    for i, (t, s, v, c) in enumerate((("Registres de la CPU", "gairebé mai es poden agafar", "mil·lisegons", "v"), ("Memòria, processos i connexions", "claus, programes, qui hi ha connectat", "fins que s'apaga", "v"), ("Fitxers temporals", "poden desaparèixer en reiniciar", "fins al reinici", "o"), ("Disc", "còpia exacta i resum abans de tocar-lo", "fins que s'hi escriu", "b"), ("Registres remots", "si són a part, no els ha tocat", "dies o mesos", "l"), ("Còpies de seguretat", "com era abans", "anys", "t"))):
        y = 62 + i * 44; d.caixa(28 + i * 14, y, 744 - i * 14, 37, C[c][1], C[c][0], 7, 1.6); d.numero(48 + i * 14, y + 18, i + 1, C[c][0]); d.text(70 + i * 14, y + 24, t, 14.5, C[c][0], "start", 700); d.text(372, y + 24, s, 13, anc="start"); d.text(760, y + 24, v, 13, SUAU, "end")
    d.nota(334, "No apaguis l'equip per costum: s'esborraria el punt 2. Aïlla'l de la xarxa i captura la memòria.", "Apunta qui, què, quan i el resum SHA-256 de cada evidència: és la cadena de custòdia.", "Segons l'RFC 3227, que també hi inclou la configuració física i la topologia.")
    return d


def tor():
    d = Dibuix("tor-nodes", 420, "Ningú no ho sap tot, i això és el que protegeix",
        "El client xifra tres capes. El node d'entrada sap qui ets però no on vas. L'intermedi no sap cap de les dues coses. El de sortida sap on vas però no qui ets, i veu el contingut si no és HTTPS.")
    d.pc(70, 130, BLAU); d.text(70, 174, "Tu", 15, pes=700); d.nuvol(734, 132); d.text(732, 138, "web", 14, pes=600)
    for x, t, a, b, c in ((224, "Entrada", "sap qui ets", "no sap on vas", "b"), (400, "Intermedi", "no sap qui ets", "no sap on vas", "l"), (576, "Sortida", "no sap qui ets", "sap on vas", "o")): d.servidor(x, 130, C[c][0]); d.text(x, 176, t, 15, C[c][0], pes=700); d.caixa(x - 78, 188, 156, 54, C[c][1], C[c][0], 8, 1.5); d.text(x, 210, a, 14); d.text(x, 230, b, 14)
    for a, b, n in ((100, 196, 3), (252, 372, 2), (428, 548, 1)):
        for k in range(n): d.caixa(a + k * 4, 118 - k * 5, b - a - k * 8, 24 + k * 10, "none", (TARONJA, LILA, BLAU)[k], 12 + k * 5, 2)
        d.linia([(a + 14, 130), (b - 14, 130)], TINTA, 2.4, fletxa=True); d.text((a + b) / 2, 100 if n > 2 else 102, f"{n} cap{'es' if n > 1 else 'a'}", 13, SUAU, pes=600)
    d.linia([(604, 130), (694, 130)], VERMELL, 3, fletxa=True); d.text(650, 98, "sense Tor", 13, VERMELL, pes=700)
    d.nota(262, "Cada node treu una capa i només coneix l'anterior i el següent.", "El tram final ja no el xifra Tor: sense HTTPS, el node de sortida veu i pot canviar el contingut.", "Els serveis .onion no surten de la xarxa: no hi ha node de sortida.", "L'anonimat el trenca sobretot la persona: iniciar sessió, baixar i obrir fitxers, o explicar qui és.")
    d.text(400, 396, "Fer servir Tor és legal a Espanya. El que es fa amb Tor pot no ser-ho.", 14, pes=600)
    return d


def contingencia():
    d = Dibuix("temps-incident", 440, "L'incident, en una línia de temps",
        "L'última còpia bona marca l'RPO. Des de l'incident fins a tornar a donar servei hi ha l'RTO, que ha de ser més petit que l'MTD, el màxim que l'organització suporta. A sota, les fases de la resposta.")
    d.linia([(40, 150), (768, 150)], TINTA, 3, fletxa=True)
    for x, t, s, c in ((110, "Última còpia bona", "02:00", TEAL), (330, "Incident", "10:00", VERMELL), (590, "Servei recuperat", "16:00", BLAU), (710, "Límit", "22:00", TARONJA)): d._(f'<circle cx="{x}" cy="150" r="8" fill="{c}"/>'); d.text(x, 178, t, 14, c, pes=700); d.text(x, 197, s, 13, SUAU, mono=True)
    for x1, x2, y, t, c in ((110, 330, 104, "RPO · 8 h de dades perdudes", "v"), (330, 590, 104, "RTO · 6 h aturats", "b"), (330, 710, 70, "MTD · el màxim que aguantem, 12 h", "o")): d.caixa(x1, y, x2 - x1 - 3, 27, C[c][1], C[c][0], 5, 1.7); d.text((x1 + x2) / 2, y + 19, t, 14, C[c][0], pes=700)
    d.cadena(250, (("v", "Contenir", "aïllar, no apagar"), ("o", "Eradicar", "forat i comptes"), ("b", "Recuperar", "còpia neta, vigilant"), ("t", "Aprendre", "què canviem?")), 64, 28, 772, 30)
    d.nota(302, "Restaurar abans d'eradicar vol dir tornar-se a infectar: l'atacant encara té la porta oberta.", "La còpia de la nit no compleix un RPO d'una hora. L'RTO s'ha de mesurar amb un simulacre.", "Si hi ha dades personals amb risc, 72 hores per notificar-ho a l'autoritat de control (RGPD, article 33).", "I la còpia bona pot no ser l'última: l'atacant potser ja hi era a dins.")
    return d


desa(laboratori, fases, volatil, tor, contingencia)
