# Argomenti

## Processi e TCP

- Modello client/server; "server" come processo vs calcolatore; importanza del tipo delle entità.
- Interfaccia vs implementazione; protocollo come regole note a priori (IETF, RFC).
- Layering applicazione / TCP-UDP / IP.
- Indirizzo TCP = `<IP, port>`: porta del server fissata dal protocollo, porta del client scelta dal s.o.
- Interfaccia socket: welcoming e communication socket; `bind/listen/accept` e `connect`.

*Sezioni*

- [Processi Comunicanti](../1 - Introduction/Approfondimenti.md#processi-comunicanti) (38)
- [Applicativi TCP](../1 - Introduction/Approfondimenti.md#applicativi-tcp) (63)

*Materiale didattico aggiuntivo*

- [101 - Introduction - VeroFalso.gform](https://docs.google.com/forms/d/e/1FAIpQLSeVMN1K-qsTNUJW_8iuH93_DnXmU_OJTJk31RwIGT-VbrP2gw/viewform)

## Protocolli e Proprieta

- Scale temporali: parallelismo indispensabile lato server e lato client.
- Rappresentazione dei numeri (basi 2, 10, 16) e codifica ASCII del testo.
- Protocolli di testo (HTTP, SMTP, POP) vs binari (DNS).
- Proprietà dei servizi di comunicazione: connection/connectionless, byte/message, reliable/unreliable.
- TCP (connessione, affidabile, flusso di byte) vs UDP; nessuna garanzia temporale.

*Sezioni*

- Scale temporali (10)
- Protocolli di testo e binari (18)
- Proprietà Servizi Comunicazione (19)

*Materiale didattico aggiuntivo*

- Colab: [121 - Intro - Binary vs Text protocols.ipynb](https://drive.google.com/file/d/1IVWra5A96jAGiwPSbKNXyF9DccLFHGRn/view)

- [121 - Introduction 2 - VeroFalso.gform](https://docs.google.com/forms/d/e/1FAIpQLScoZbIulv6M91YrdeU87hdT5qP1-B4QQBmwW9w2SWUnXOuhfg/viewform)

- [130 - Introduction - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSee-vwceegr-rg-kfGkUcYi39QiQHH2w_YTgb1NgTXwd2NZYA/viewform)

- [130 - Introduction - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSckszO1aZXIkxQQ5CBPiAySyvqz1kZiq-Kz-eQ4iTZq1EupDg/viewform)

- [130 - Introduction 2 - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSeyyGVo19PEKrWx701f5B6-yMTYSFnHN9rIfipWTZbGUGoQhA/viewform)

- [130 - Introduction 2 - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSfQrCmIuE_UfeZlN9rXI497GSSCK6ipj-mj31vbqq2dosOOUQ/viewform)

- [130 - Introduction 3 - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSd_6Zj9YxzbeHG8JDqtqrv6DgFCP0-pe2xGmKgln9MfCfGFdA/viewform)

- [130 - Introduction 3 - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSfoRSIsfCwleCYbaDBlHnztBUkr1qu2CPRhl7nLBpiqI5NBwQ/viewform)

- [130 - Introduction 4 - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSdJqsMwcTt6O07fysE7WfpPhnyVCVCQ9sgdnEjTnpXSTE-v2Q/viewform)

- [130 - Introduction 4 - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSe2rX9pjNeNVn2_GgjHWLfVh4LGjKtaQRriAsLRYWkFuwRmsw/viewform)

## DNS Uso e Architettura

- Nomi al posto degli indirizzi IP; default name server e local resolver con cache.
- Architetture: name server interno, dell'ISP, public resolver; recursive vs authoritative.
- Requisiti di progetto: scala, prestazioni, fault-tolerance, autonomia amministrativa.
- Resource Record `<nome, type, valore>`: A, MX, CNAME, NXDOMAIN, additional record, RRset; domain tree, TLD, SLD.
- Infrastruttura critica: hijacking, indisponibilità, censura, sorveglianza, profilazione. Il nome non dice nulla su chi gestisce l'host.

*Sezioni*

- DNS - Uso (24)
- [Architettura DNS](../2 - DNS/Approfondimenti.md#dns-architettura) (31)
- [DNS - Importanza strategica](../2 - DNS/Approfondimenti.md#importanza-strategica) (16)
- [Resource Records](../2 - DNS/Approfondimenti.md#resource-records) (30)
- Domini (21)

*Materiale didattico aggiuntivo*

- Colab: [201 - DNS - Playing with dig - Client.ipynb](https://drive.google.com/file/d/1J7p6Ka1ppjTyZR531x9Wx1UAglMjqy7W/view)

- Colab: [202 - DNS - Understanding traffic.ipynb](https://drive.google.com/file/d/1sYcFjsSq3wFKe4t4ekEaVQxPqqPIMgCz/view)

- [220 - DNS Uso Arch - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSflyPsuEf1xXfWvNJYpInH2ddnArOKx7_c-a4i1gbtK70ZFMw/viewform)

- [220 - DNS Uso Arch - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSew9JB8-e8KBFtQ20CgNBskMH8VPjBy3Ga1G4vPSqhJEpadyw/viewform)

- [220 - DNS Uso Arch 2 - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSeuViSmIrsvQVN5zz4_opXVuqFnf-Ic9xlkmydvBglz7Bh42w/viewform)

- [220 - DNS Uso Arch 2 - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSf3cIbzfy8RqqnxgkpbkEfnPfkITFGAFlemFqbZTz0-DTfWFA/viewform)

- [220 - DNS Uso Arch 3 - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSc6ENii7RzU-y5lUglfoQbkwPYTTY_0iV7T9GxJ2VIXMUbEAw/viewform)

- [220 - DNS Uso Arch 3 - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSd3L6DSXvc1tybRX4pOZU82y98floYwJ4exJ9bCHPgirdYUVA/viewform)

## DNS Gestione Domini

- Proprietario di un dominio: controllo completo sui RR e sui sottodomini; delega → zone.
- Acquisto di un SLD da un DNS Registrar; in pratica ogni nome è acquistabile da chiunque.
- Problema fondamentale: il nome suggerisce un proprietario, ma nulla garantisce l'associazione.
- Da dominio a proprietario: catena root → TLD → Registrar → Registrant, via whois.
- Enormi problemi pratici: procedure lente, Registrar non collaborativi, identità facilmente falsificabile.

*Sezioni*

- [Creazione Domini](../2 - DNS/Approfondimenti.md#creazione-di-domini) (38)
- [Identificare il proprietario di un dominio](../2 - DNS/Approfondimenti.md#identificare-il-proprietario-di-un-dominio) (24)

*Materiale didattico aggiuntivo*

- [260 - DNS Gestione Domini - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLScRSvCkWBPabepnQdcgbNsuZxx8Ii-aJMQY3VbpfyZKCO9nPA/viewform)

- [260 - DNS Gestione Domini - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSc39NyK-92CBX7vxA2OXp64tj01GtuuhaaPvmYTTYNu-SkLbg/viewform)

- [260 - DNS Gestione Domini - VeroFalso.gform](https://docs.google.com/forms/d/e/1FAIpQLSd6Fl45P4zcBEtZ9nzqX5u42szMSx9euB2ZIT8F8HWjBf8PJQ/viewform)

## Web - Contenuti 1

- WWW e URL (protocollo, server, risorsa); URL è localizzatore, non identificatore.
- Documenti statici vs dinamici; query string come parametri di input.
- HTML in breve: tag, elementi, attributi.
- `<IMG>` e `<IFRAME>`: prelievo automatico di altre risorse, anche da altri server.
- Una pagina web non è un documento: molti documenti da molti server → base del tracking.

*Sezioni*

- [WWW: URL e Risorse](../3 - Web/Approfondimenti.md#www-documenti-e-url) (34)
- [Contenuti web: HTML](../3 - Web/Approfondimenti.md#contenuti-web-html) (51)
- [Visualizzare una Pagina Web](../3 - Web/Approfondimenti.md#pagina-web-e-sito-web) (20)

## Web - Contenuti 2

- Come pubblicare un sito: PC proprio, calcolatore affittato, web hosting, website builder.
- Non-custom vs custom domain: nel secondo il proprietario configura A/CNAME nel proprio name server.
- CSS: separazione struttura/visualizzazione, stili per tag, class, div; media queries.
- JavaScript: dove stanno gli script e quando vengono eseguiti.
- Uno script controlla tutta la pagina e può inviarne i dati ovunque → attenzione alle librerie di terzi.

*Sezioni*

- [Come fare un sito web](../3 - Web/Approfondimenti.md#come-fare-un-sito-web) (37)
- [CSS e Javascript (cenni)](../3 - Web/Approfondimenti.md#contenuti-web-css-javascript) (38)

*Materiale didattico aggiuntivo*

- [315 - Web - Content - VeroFalso.gform](https://docs.google.com/forms/d/e/1FAIpQLSdxuE_VrGlLjfkRk0P4mE6m_JPdFwX34ddoLGYBL_H9bszkuQ/viewform)

- [315 - Web Content - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSe5tN1DN0H0YzY02eHd3-o9D8NUrNFPQbnZVZGxjecZSROT9A/viewform)

- [315 - Web Content - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSd3f47mdzYvc6z6hvwJECdEpQWQ3wvq_SFU1zFcFQ7RTAKkJA/viewform)

- [315 - Web Content 2 - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSc37Bs3YBSbvsV5uD1_GKsCQFD4vkKjoj2D6uAeV9JbFZHtIA/viewform)

- [315 - Web Content 2 - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLScsB68I9DeDDN94mYT7-7q_n0fmJlPyjoV2Yg32xJ6grnNaEA/viewform)

## Web - HTTP

- Formato di Request e Response; header principali; la Response non contiene nomi di file.
- Una o più coppie request/response per connessione TCP.
- `Host` (più siti su un server), `Referer` (impatto privacy), `Location` (redirection), `User-Agent` (meglio il sito responsive).
- Proxy HTTP: navigazione indiretta; il browser risolve solo il nome del proxy; URL completo nella request.
- Invio dati con FORM: form elements, query string, POST vs GET.

*Sezioni*

- [HTTP](../3 - Web/Approfondimenti.md#http) (43)
- Proxy HTTP (14)
- [Trasmettere dati ad un Web server](../3 - Web/Approfondimenti.md#trasmettere-dati-form) (26)

*Materiale didattico aggiuntivo*

- [325 - HTTP - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLScN2CPFs-upjrWQJeVZtZAe_aqA9qLuD5gm2e2l9dH7TkiMMg/viewform)

- [325 - HTTP - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLScegVqBCh67lVFUSgibrLGLgFQ6t804T9hPlvUCMqJAhzJsjg/viewform)

## Web - Sessioni Auth

- HTTP è stateless: né connessione TCP né indirizzo IP identificano il Browser@Device.
- Sessione con cookie: `Set-Cookie` / `Cookie`, cookie table del browser, tabella e stato delle sessioni.
- Autenticazione FORM e pattern di login; riservatezza del cookie identifier importante quanto quella della password.
- Authentication vs Authorization: ACL, Realm, controlli programmati; vulnerabilità IDOR reali.
- HTTP Basic: `WWW-Authenticate`/`Authorization`, Base64 (codifica, non protezione).

*Sezioni*

- [Sessioni HTTP](../3 - Web/Approfondimenti.md#sessioni-http) (43)
- Autenticazione HTTP (50)
- [Authentication vs Authorization](../3 - Web/Approfondimenti.md#authentication-vs-authorization) (22)
- BASIC Authentication (16)

*Materiale didattico aggiuntivo*

- [345 - Web Sessioni Auth - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSfHjlORn9NOIm1AL75VKlOFeppya7QLRt8lb9dXtGqhqM7IDQ/viewform)

- [345 - Web Sessioni Auth - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLScklGxTl2FMAI9rELUeCmjawEQXdj0NF07rChYU96_MSKUkXQ/viewform)

## Web - Tracking

- Incognito = cookie table separata e non persistente: cancella solo la history locale.
- Analytics: IFRAME/IMG/script invisibili verso un terzo + `Referer` → conteggio per pagina.
- Cookie del terzo di lunga durata → riconoscimento del singolo browser e della sua navigazione.
- Terzo presente su molti siti → profili su idee politiche, salute, situazione economica, religione.
- Web advertising: publisher/ad network/advertiser, contextual e targeted advertising, cookie syncing, device linking.

*Sezioni*

- Incognito Browsing (14)
- [Analytics e Tracking](../3 - Web/Approfondimenti.md#analytics-e-tracking) (38)

*Materiale didattico aggiuntivo*

- [355 - Web Tracking - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLScPZLCOQ1mtNPmtSzX3zoyJ40nLtjnJmRv2Yn9SwBbsnkSxig/viewform)

- [355 - Web Tracking - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSc4Oy017uHRb8lE8CMxEH2WA4MmpW-Klmvt47590mT0EfU64A/viewform)

## Email - Arch Proto

- Mailbox, indirizzo email, dominio email; RR MX: dominio email → host mail server (entità di tipo diverso).
- MUA: webmail, app, mail client. Il mail client contatta sempre e solo il proprio mail server.
- Domini diversi: il mail server mittente si comporta da client SMTP verso quello destinazione.
- Autenticazione: sempre in POP, in SMTP solo per mittenti locali → Sender Address Spoofing possibile.
- Protocolli SMTP e POP a linee ASCII; formato email RFC 822 (header, linea vuota, body).

*Sezioni*

- [E-mail: Architettura](../4 - Email/Approfondimenti.md#e-mail-architettura) (43)
- E-mail: Protocolli (17)

## Email - Practical issues

- Sender Address Spoofing banale (`swaks`); spam su scala enorme.
- Difese: molte euristiche su interazione SMTP, contenuti e indirizzo IP del client.
- Filtri molto accurati ma falsi positivi costosi; oggi conviene ingannare più che falsificare (SPF, DKIM).
- Interazione diretta con i server: `telnet`, `swaks`, `openssl s_client`; ostacoli pratici sulla frontiera.
- Forwarding, mailing list, "send as": cambiano il numero di mail server attraversati.

*Sezioni*

- Spam e Sender Address Spoofing (23)
- Forwarding, Mailing list, Send as (15)

*Materiale didattico aggiuntivo*

- Colab: [421 - Email - Playing with swaks.ipynb](https://drive.google.com/file/d/1Izh153vdUq5l3ScfgVrjC_LOAbhQGe4K/view)

- [430 - EMail - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSdy60YEtiTIaya2KMKyIAnQwW-U4vljDkccRvHQgM7DcXenDw/viewform)

- [430 - EMail - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSd6f8dmEW6EDvyFvrjOUIndofRXYZtctze6GlA-v_oDLaBX4g/viewform)

## Network

- Network vs internetwork.
- Funzionalità Ethernet: indirizzi 6 byte, broadcast, connectionless, unreliable, message-oriented, MTU 1500.
- Frame Ethernet; parametri generali di una network technology; LAN vs WAN.
- Switch e access point: instradamento con switch table costruita automaticamente; non sono nodi e non hanno indirizzo.
- Nessuna configurazione per collegare un nodo; al mittente basta l'indirizzo di destinazione.

*Sezioni*

- Network (9)
- Ethernet: Funzionalità (12)
- Ethernet: Implementazione (35)

*Materiale didattico aggiuntivo*

- [505 - Ethernet - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSeDRq0FuXwGsc43dkHggYInAOLdvNBP3CWJCQdU8MFINvySFg/viewform)

- [505 - Ethernet - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLScbEDuYsioqe02Rb61xfA_Si4Pq-e-87wX_aoa2vsTShZ05lw/viewform)

## IP - Internetwork

- Internetwork come network virtuale; funzionalità di Internet (connectionless, unreliable, 4 byte, MTU 64 KB).
- Due indirizzi per nodo, senza relazione tra loro; router con un indirizzo per ogni network.
- Azioni IP: test "IP-dst è sulla mia network?", consegna diretta o invio al default gateway; instradamento nei router.
- Il pacchetto non cambia mai, i frame sì; mai indirizzi IP nei campi di un frame.
- Internet unreliable per scelta (end-to-end principle); restano aperte configurazione, test, ARP, routing.

*Sezioni*

- [Internetwork](../5 - IP/Approfondimenti.md#internetwork) (25)
- Internetwork: step by step (39)

*Materiale didattico aggiuntivo*

- Colab: [511 - IP - Internetwork.ipynb](https://drive.google.com/file/d/18pG36fx0yioDxzgd5dSLxGr71rzqO1dk/view)

## IP - Netnum

- Network number: intervallo di lunghezza potenza di 2, con i K bit meno significativi a zero.
- Un solo network number per network, non sovrapposti; indirizzi non usati non riutilizzabili altrove.
- Allocazione coordinata e database whois; subnetting autonomo delle organizzazioni.
- Notazione `/n`; indirizzo IP = network number + host number; host number 0 e tutti 1 riservati (minimo /30).
- Subnet mask: network number = `IP AND SM`; test "stessa network": `myIP AND mySM == IP-dst AND mySM`.

*Sezioni*

- Network number (15)
- [Network Number: Definizione ed Allocazione](../5 - IP/Approfondimenti.md#network-number-definizione-ed-allocazione) (18)
- Host number (18)
- Subnet mask (10)
- Network di IP-dst (13)

*Materiale didattico aggiuntivo*

- [525 - IP - Netnum - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSeruC_Arda8qotmvgM8mlff9XNVx10CmwaikLtAaBc7xujMfQ/viewform)

- [525 - IP - Netnum - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSdal-UrmISezgOTlBkyyxynhZGZxEnu6qj19_A_JaiabqugbA/viewform)

## IP - How it works

- Configurazione statica vs dinamica; DHCP semplificato (DISCOVER broadcast, OFFER) sulla stessa network.
- ARP: da indirizzo IP a indirizzo Ethernet sulla propria network; ARP cache; campo `Type` per il demultiplexing.
- Gratuitous ARP ad ogni (ri)collegamento: rileva conflitti e aggiorna le switch table.
- Caso comune svolto: sequenza di frame di un nodo appena acceso, con gli errori tipici di ordinamento.
- Routing statico: tabella `network number → interfaccia + azione`, riga "altrimenti" indispensabile; cenni al dinamico.

*Sezioni*

- Collegare un host a Internet (22)
- ARP (36)
- Routing (45)

## IP - Subnetting

- L'organizzazione acquista dall'ISP un range interno al blocco dell'ISP.
- Resto di Internet: nulla da fare; ISP: modifica solo i propri router.
- OrgX: subnetting autonomo e routing statico con regole "altrimenti"; nessuno all'esterno ne è informato.
- Subnetting in binario: ogni bit fissato dimezza l'intervallo (/20 → quattro /22, otto /23, o combinazioni).
- Dimensionamento: arrotondare ogni network alla potenza di 2 superiore, poi sommare e arrotondare.

*Sezioni*

- Organizzazioni: Routing e indirizzi IP (10)
- Subnetting (27)

## IP - Privati Residenziali

- Range privati riservati; il router di frontiera scarta i pacchetti con IP privato → connettività solo interna.
- Perché si usano: pochi nodi esposti, gestione più semplice, pochi indirizzi pubblici necessari.
- Stesso indirizzo privato in moltissime organizzazioni (univoco solo nel proprio spazio di indirizzamento).
- NAT: un unico indirizzo verso l'esterno, nessuna configurazione per i client, configurazione per esporre un server.
- Network point-to-point e frame PPP; "router di casa" = router + switch + AP + NAT + DHCP + firewall.

*Sezioni*

- Indirizzi IP Privati (11)
- NAT: funzionalità (12)
- Network point-to-point (10)
- [Internet at home](../5 - IP/Approfondimenti.md#internet-at-home) (12)

*Materiale didattico aggiuntivo*

- [575 - IP - How it works - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSeuAUoxS4DU5FdO7XdtsgMbH2cVjBX7rOUkkPUQhXW-xclp9A/viewform)

- [575 - IP - How it works - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSdVmawA26w4AoF_vVx37l3UYe0FIrBI7yhzU7Z3WglYspz7XQ/viewform)

- [575 - IP - How it works - VeroFalso.gform](https://docs.google.com/forms/d/e/1FAIpQLSeFeQXtfck7wf3rPloNsAeq1zx1yqN5E1zfvYjaC96AFibtbQ/viewform)

## IP - Firewall

- Vulnerabilità RCE e worm (SQL Slammer, WannaCry) → non si può più permettere ogni tipologia di traffico.
- Firewall: filtra su IP address e port number, su frontiera o su endpoint, con default "tutto proibito".
- Le connessioni TCP sono bidirezionali → regole sempre in coppia (altrimenti bocciatura automatica).
- Esempi svolti: proxy, SMTP, DNS, POP, HTTP, entranti e uscenti; gergo "entrante/uscente" = connessioni.
- Realtà: regole più permissive del necessario; traffico interno libero → un nodo infetto blocca l'organizzazione.

*Sezioni*

- [Firewall - Necessità](../5 - IP/Approfondimenti.md#firewall-necessita) (11)
- Firewall (24)
- Firewall reali (6)

*Materiale didattico aggiuntivo*

- [585 - IP - Firewall - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSctlqXWxh8zDaD-K4DNrcVzU-CXh8TYBIdKWHKn3eby8eDwoQ/viewform)

- [585 - IP - Firewall - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSfl8d1Dln3ZT9PTVawU6AzYbJ3ZWJtsLRJ2FB84V4QVJFmVFg/viewform)

- [585 - IP - Firewall - VeroFalso.gform](https://docs.google.com/forms/d/e/1FAIpQLSfCMo4pMAF2ptWAL4FcfRYhYiwQsR2WAyEjDZZ-cLQIOSF06Q/viewform)

## Security - Defs Crypto

- Scenario: sequenza di byte associata a un Subject, su canale nello spazio e nel tempo; Network Attacker che osserva, modifica, fabbrica.
- Proprietà: Authentication, Secrecy, Integrity; nessun protocollo visto finora le garantisce.
- Crittografia a chiave privata: solo Secrecy; "sono troppe" e "devo provarle tutte" (Enigma).
- HMAC: Authentication e Integrity, non Secrecy. Chiave pubblica: coppia KPUB/KPRIV, molto più lenta.
- Filo conduttore: distribuzione delle chiavi; il canale sicuro aggiuntivo non è utilizzabile su Internet.

*Sezioni*

- [Security: Introduzione](../6 - Network Security/Approfondimenti.md#security-introduzione) (16)
- Garanzie di Sicurezza (19)
- [Crittografia a chiave privata](../6 - Network Security/Approfondimenti.md#crittografia-a-chiave-privata) (26)
- Distribuzione delle Chiavi (11)
- Crittografia a chiave pubblica (27)

*Materiale didattico aggiuntivo*

- Colab: [601 - OpenSSL.ipynb](https://drive.google.com/file/d/1CdsFdKXsmo2QimhwrWq15IOG8YV8FxQg/view)

- [605 - Security - Defs Crypto - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLScTO04ho67QH1KMEx4dsF827KVdAGl-oN5J6kt8NezR8iqoAg/viewform)

- [605 - Security - Defs Crypto - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSduzeApOQCj754TPOJ_jUziDTdVyrKzqFNhTt2vTDrwO_W3CQ/viewform)

## Certificati Uso

- Certificato: associazione `<Subject, KPUB>` garantita da una Certification Authority.
- Rilascio: la CA accerta una sola volta il diritto a usare quel Subject (RR TXT, documenti di identità).
- Due assunzioni: verifica infallibile di autenticità e integrità + "ogni CA dice sempre la verità".
- Valgono solo per le CA in KeySet e TrustSet → la validità non è intrinseca, dipende da chi verifica.
- Tecnica generale: certificati → chiave pubblica (lenta) per concordare la chiave di sessione → chiave privata (veloce) per i dati.

*Sezioni*

- Distribuzione delle chiavi: Soluzione moderna (39)
- Public Key Cryptography in pratica (28)

*Materiale didattico aggiuntivo*

- [625 - Security - Certificati - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSdMXeOLtGuPmdmVnqRj0HNeqP8MtyYTcNtQx-kZe52UmGI6ag/viewform)

- [625 - Security - Certificati - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSdnfFSUvq0kdGJXVxbiLleR5bZctKAirV06KwA2-0FaTSde2Q/viewform)

## HTTPS

- TLS su TCP: Secrecy, Integrity, Authentication del DNS name del server.
- Apertura: invio del nome (SNI), ricezione e verifica del certificato, controllo del Subject, invio di KS crittata.
- Funziona perché solo il legittimo proprietario conosce la KPRIV e sa decrittare KS.
- Non dà: availability, autenticazione del client, garanzia che l'utente usi il DNS name giusto (problema irrisolto).
- HTTPS: utile anche prima delle credenziali (FORM autentico e integro); cookie `Secure`; certificate chain.

*Sezioni*

- TLS: Funzionalità e Implementazione (67)
- [HTTPS](../6 - Network Security/Approfondimenti.md#https) (15)
- Capire le proprietà di HTTPS (16)

*Materiale didattico aggiuntivo*

- [635 - Security - HTTPS - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSf1Ru9W6VqGkli0CYYDIvX8AvSBARK457iZJyTTmZibHx2-fA/viewform)

- [635 - Security - HTTPS - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSdGgon5QxNST-mkbp0u4tch6rkm7q16AfZtuuSjDWdIN2C4bQ/viewform)

- [635 - Security - HTTPS - VeroFalso.gform](https://docs.google.com/forms/d/e/1FAIpQLSeMQWp3vzs1v920lfpwT1AJ3Nx4uvKwVdqpQ3_dgDdQ7pwy5A/viewform)

## Firma Digitale

- Limite di TLS: I+A valgono solo sulla connessione e solo mentre esiste.
- Obiettivo: I+A su qualunque canale, verificabili da chiunque e in qualunque momento.
- Firma con la KPRIV, verifica con la KPUB; nessuna ipotesi sul canale, su ritardi o ordine di arrivo.
- Con il certificato si passa dall'autenticazione della chiave a quella del Subject; formati PKCS7/PKCS12/p7m.
- Applicazione chiave: firma di eseguibili e aggiornamenti. "Autentico e integro" ≠ vero, ≠ sicuro.

*Sezioni*

- Firma digitale (27)
- Firma digitale in pratica (19)

*Materiale didattico aggiuntivo*

- [645 - Security - Firma - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSdyzITkqTmIBdeHHLTlLZUalqw0_MkQ0qDEcJrzRIAfc_-KtA/viewform)

- [645 - Security - Firma - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLSe19xK-cTAD0cv3s6_D8AMdry8pSdDIjkpTvUp5VTysTPq_ag/viewform)

## Certificati Impl

- Fidarsi di una CA le dà un potere enorme (casi Kazakhstan, Russia, regole europee).
- Non c'è modo di essere certi che una CA non certifichi associazioni false.
- Via la "bacchetta magica": ogni certificato è firmato dall'Issuer, la validazione ne verifica la firma con la KPUB del KeySet.
- Esempi: autenticazione server in HTTPS e verifica di un PDF firmato; dove stanno KeySet, TrustSet, PersonalSet.
- Inizializzazione: non da certificati self-signed su canale non sicuro, ma dal sistema operativo (fiducia nel fornitore).

*Sezioni*

- Trusted CA (12)
- Autenticità ed Integrità dei certificati (19)
- KeySet e TrustSet in pratica (10)
- Inizializzazione KeySet e TrustSet (10)

*Materiale didattico aggiuntivo*

- [665 - Security - Cert Implementation - Open questions.gform](https://docs.google.com/forms/d/e/1FAIpQLSd8ei1RJI7z2t2tLgJjn2n2HKg55UqjsYu5aSfEoqbSn0fSeA/viewform)

- [665 - Security - Cert Implementation - Quiz.gform](https://docs.google.com/forms/d/e/1FAIpQLScpZTrUjSEcTmmPST8c_ENQvauJ2tGoQ-fpA3CuZr5Rj98COg/viewform)

- [665 - Security - CertImplementation - VeroFalso.gform](https://docs.google.com/forms/d/e/1FAIpQLScWgDSI9-0__tebrM0vDJPp3s3uuoWIZZRnxhkvJI69sYk-CA/viewform)
