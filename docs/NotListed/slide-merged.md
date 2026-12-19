# Argomenti

## Introduzione

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Processi e TCP</b> <span class="badge">2 sezioni</span> <span class="badge">1 quiz/form</span></summary>

- Modello client/server; "server" come processo vs calcolatore; importanza del tipo delle entità.
- Interfaccia vs implementazione; protocollo come regole note a priori (IETF, RFC).
- Layering applicazione / TCP-UDP / IP.
- Indirizzo TCP = `<IP, port>`: porta del server fissata dal protocollo, porta del client scelta dal s.o.
- Interfaccia socket: welcoming e communication socket; `bind/listen/accept` e `connect`.

<p class="material-label">Sezioni</p>

- [Processi Comunicanti](../1%20-%20Introduction/Approfondimenti.md#processi-comunicanti) <span class="slides">38 slide</span>
- [Applicativi TCP](../1%20-%20Introduction/Approfondimenti.md#applicativi-tcp) <span class="slides">63 slide</span>

<p class="material-label">Approfondimenti</p>

Tutti gli approfondimenti del capitolo: [Introduzione](../1%20-%20Introduction/Approfondimenti.md)

<p class="material-label">Quiz e domande</p>

[Vero/Falso](https://docs.google.com/forms/d/e/1FAIpQLSeVMN1K-qsTNUJW_8iuH93_DnXmU_OJTJk31RwIGT-VbrP2gw/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Protocolli e Proprieta</b> <span class="badge">3 sezioni</span> <span class="badge badge-colab">1 Colab</span> <span class="badge">9 quiz/form</span></summary>

- Scale temporali: parallelismo indispensabile lato server e lato client.
- Rappresentazione dei numeri (basi 2, 10, 16) e codifica ASCII del testo.
- Protocolli di testo (HTTP, SMTP, POP) vs binari (DNS).
- Proprietà dei servizi di comunicazione: connection/connectionless, byte/message, reliable/unreliable.
- TCP (connessione, affidabile, flusso di byte) vs UDP; nessuna garanzia temporale.

<p class="material-label">Sezioni</p>

- Scale temporali <span class="slides">10 slide</span>
- Protocolli di testo e binari <span class="slides">18 slide</span>
- Proprietà Servizi Comunicazione <span class="slides">19 slide</span>

<p class="material-label">Colab Notebook</p>

[Intro - Binary vs Text protocols](https://drive.google.com/file/d/1IVWra5A96jAGiwPSbKNXyF9DccLFHGRn/view){ .chip .chip-colab }

<p class="material-label">Quiz e domande</p>

<span class="series">Serie 1</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLSckszO1aZXIkxQQ5CBPiAySyvqz1kZiq-Kz-eQ4iTZq1EupDg/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSee-vwceegr-rg-kfGkUcYi39QiQHH2w_YTgb1NgTXwd2NZYA/viewform){ .chip }

<span class="series">Serie 2</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLSfQrCmIuE_UfeZlN9rXI497GSSCK6ipj-mj31vbqq2dosOOUQ/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSeyyGVo19PEKrWx701f5B6-yMTYSFnHN9rIfipWTZbGUGoQhA/viewform){ .chip } [Vero/Falso](https://docs.google.com/forms/d/e/1FAIpQLScoZbIulv6M91YrdeU87hdT5qP1-B4QQBmwW9w2SWUnXOuhfg/viewform){ .chip }

<span class="series">Serie 3</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLSfoRSIsfCwleCYbaDBlHnztBUkr1qu2CPRhl7nLBpiqI5NBwQ/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSd_6Zj9YxzbeHG8JDqtqrv6DgFCP0-pe2xGmKgln9MfCfGFdA/viewform){ .chip }

<span class="series">Serie 4</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLSe2rX9pjNeNVn2_GgjHWLfVh4LGjKtaQRriAsLRYWkFuwRmsw/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSdJqsMwcTt6O07fysE7WfpPhnyVCVCQ9sgdnEjTnpXSTE-v2Q/viewform){ .chip }

</details>

</div>

## DNS

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>DNS Uso e Architettura</b> <span class="badge">5 sezioni</span> <span class="badge badge-colab">2 Colab</span> <span class="badge">6 quiz/form</span></summary>

- Nomi al posto degli indirizzi IP; default name server e local resolver con cache.
- Architetture: name server interno, dell'ISP, public resolver; recursive vs authoritative.
- Requisiti di progetto: scala, prestazioni, fault-tolerance, autonomia amministrativa.
- Resource Record `<nome, type, valore>`: A, MX, CNAME, NXDOMAIN, additional record, RRset; domain tree, TLD, SLD.
- Infrastruttura critica: hijacking, indisponibilità, censura, sorveglianza, profilazione. Il nome non dice nulla su chi gestisce l'host.

<p class="material-label">Sezioni</p>

- DNS - Uso <span class="slides">24 slide</span>
- [Architettura DNS](../2%20-%20DNS/Approfondimenti.md#dns-architettura) <span class="slides">31 slide</span>
- [DNS - Importanza strategica](../2%20-%20DNS/Approfondimenti.md#importanza-strategica) <span class="slides">16 slide</span>
- [Resource Records](../2%20-%20DNS/Approfondimenti.md#resource-records) <span class="slides">30 slide</span>
- Domini <span class="slides">21 slide</span>

<p class="material-label">Approfondimenti</p>

Tutti gli approfondimenti del capitolo: [DNS](../2%20-%20DNS/Approfondimenti.md)

<p class="material-label">Colab Notebook</p>

[DNS - Playing with dig - Client](https://drive.google.com/file/d/1J7p6Ka1ppjTyZR531x9Wx1UAglMjqy7W/view){ .chip .chip-colab } [DNS - Understanding traffic](https://drive.google.com/file/d/1sYcFjsSq3wFKe4t4ekEaVQxPqqPIMgCz/view){ .chip .chip-colab }

<p class="material-label">Quiz e domande</p>

<span class="series">Serie 1</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLSew9JB8-e8KBFtQ20CgNBskMH8VPjBy3Ga1G4vPSqhJEpadyw/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSflyPsuEf1xXfWvNJYpInH2ddnArOKx7_c-a4i1gbtK70ZFMw/viewform){ .chip }

<span class="series">Serie 2</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLSf3cIbzfy8RqqnxgkpbkEfnPfkITFGAFlemFqbZTz0-DTfWFA/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSeuViSmIrsvQVN5zz4_opXVuqFnf-Ic9xlkmydvBglz7Bh42w/viewform){ .chip }

<span class="series">Serie 3</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLSd3L6DSXvc1tybRX4pOZU82y98floYwJ4exJ9bCHPgirdYUVA/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSc6ENii7RzU-y5lUglfoQbkwPYTTY_0iV7T9GxJ2VIXMUbEAw/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>DNS Gestione Domini</b> <span class="badge">2 sezioni</span> <span class="badge">3 quiz/form</span></summary>

- Proprietario di un dominio: controllo completo sui RR e sui sottodomini; delega → zone.
- Acquisto di un SLD da un DNS Registrar; in pratica ogni nome è acquistabile da chiunque.
- Problema fondamentale: il nome suggerisce un proprietario, ma nulla garantisce l'associazione.
- Da dominio a proprietario: catena root → TLD → Registrar → Registrant, via whois.
- Enormi problemi pratici: procedure lente, Registrar non collaborativi, identità facilmente falsificabile.

<p class="material-label">Sezioni</p>

- [Creazione Domini](../2%20-%20DNS/Approfondimenti.md#creazione-di-domini) <span class="slides">38 slide</span>
- [Identificare il proprietario di un dominio](../2%20-%20DNS/Approfondimenti.md#identificare-il-proprietario-di-un-dominio) <span class="slides">24 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSc39NyK-92CBX7vxA2OXp64tj01GtuuhaaPvmYTTYNu-SkLbg/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLScRSvCkWBPabepnQdcgbNsuZxx8Ii-aJMQY3VbpfyZKCO9nPA/viewform){ .chip } [Vero/Falso](https://docs.google.com/forms/d/e/1FAIpQLSd6Fl45P4zcBEtZ9nzqX5u42szMSx9euB2ZIT8F8HWjBf8PJQ/viewform){ .chip }

</details>

</div>

## Web

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Web - Contenuti 1</b> <span class="badge">3 sezioni</span></summary>

- WWW e URL (protocollo, server, risorsa); URL è localizzatore, non identificatore.
- Documenti statici vs dinamici; query string come parametri di input.
- HTML in breve: tag, elementi, attributi.
- `<IMG>` e `<IFRAME>`: prelievo automatico di altre risorse, anche da altri server.
- Una pagina web non è un documento: molti documenti da molti server → base del tracking.

<p class="material-label">Sezioni</p>

- [WWW: URL e Risorse](../3%20-%20Web/Approfondimenti.md#www-documenti-e-url) <span class="slides">34 slide</span>
- [Contenuti web: HTML](../3%20-%20Web/Approfondimenti.md#contenuti-web-html) <span class="slides">51 slide</span>
- [Visualizzare una Pagina Web](../3%20-%20Web/Approfondimenti.md#pagina-web-e-sito-web) <span class="slides">20 slide</span>

<p class="material-label">Approfondimenti</p>

Tutti gli approfondimenti del capitolo: [Web](../3%20-%20Web/Approfondimenti.md)

</details>

<details class="topic" name="topics" markdown>
<summary><b>Web - Contenuti 2</b> <span class="badge">2 sezioni</span> <span class="badge">5 quiz/form</span></summary>

- Come pubblicare un sito: PC proprio, calcolatore affittato, web hosting, website builder.
- Non-custom vs custom domain: nel secondo il proprietario configura A/CNAME nel proprio name server.
- CSS: separazione struttura/visualizzazione, stili per tag, class, div; media queries.
- JavaScript: dove stanno gli script e quando vengono eseguiti.
- Uno script controlla tutta la pagina e può inviarne i dati ovunque → attenzione alle librerie di terzi.

<p class="material-label">Sezioni</p>

- [Come fare un sito web](../3%20-%20Web/Approfondimenti.md#come-fare-un-sito-web) <span class="slides">37 slide</span>
- [CSS e Javascript (cenni)](../3%20-%20Web/Approfondimenti.md#contenuti-web-css-javascript) <span class="slides">38 slide</span>

<p class="material-label">Quiz e domande</p>

<span class="series">Serie 1</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLSd3f47mdzYvc6z6hvwJECdEpQWQ3wvq_SFU1zFcFQ7RTAKkJA/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSe5tN1DN0H0YzY02eHd3-o9D8NUrNFPQbnZVZGxjecZSROT9A/viewform){ .chip } [Vero/Falso](https://docs.google.com/forms/d/e/1FAIpQLSdxuE_VrGlLjfkRk0P4mE6m_JPdFwX34ddoLGYBL_H9bszkuQ/viewform){ .chip }

<span class="series">Serie 2</span> [Quiz](https://docs.google.com/forms/d/e/1FAIpQLScsB68I9DeDDN94mYT7-7q_n0fmJlPyjoV2Yg32xJ6grnNaEA/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSc37Bs3YBSbvsV5uD1_GKsCQFD4vkKjoj2D6uAeV9JbFZHtIA/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Web - HTTP</b> <span class="badge">3 sezioni</span> <span class="badge">2 quiz/form</span></summary>

- Formato di Request e Response; header principali; la Response non contiene nomi di file.
- Una o più coppie request/response per connessione TCP.
- `Host` (più siti su un server), `Referer` (impatto privacy), `Location` (redirection), `User-Agent` (meglio il sito responsive).
- Proxy HTTP: navigazione indiretta; il browser risolve solo il nome del proxy; URL completo nella request.
- Invio dati con FORM: form elements, query string, POST vs GET.

<p class="material-label">Sezioni</p>

- [HTTP](../3%20-%20Web/Approfondimenti.md#http) <span class="slides">43 slide</span>
- Proxy HTTP <span class="slides">14 slide</span>
- [Trasmettere dati ad un Web server](../3%20-%20Web/Approfondimenti.md#trasmettere-dati-form) <span class="slides">26 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLScegVqBCh67lVFUSgibrLGLgFQ6t804T9hPlvUCMqJAhzJsjg/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLScN2CPFs-upjrWQJeVZtZAe_aqA9qLuD5gm2e2l9dH7TkiMMg/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Web - Sessioni Auth</b> <span class="badge">4 sezioni</span> <span class="badge">2 quiz/form</span></summary>

- HTTP è stateless: né connessione TCP né indirizzo IP identificano il Browser@Device.
- Sessione con cookie: `Set-Cookie` / `Cookie`, cookie table del browser, tabella e stato delle sessioni.
- Autenticazione FORM e pattern di login; riservatezza del cookie identifier importante quanto quella della password.
- Authentication vs Authorization: ACL, Realm, controlli programmati; vulnerabilità IDOR reali.
- HTTP Basic: `WWW-Authenticate`/`Authorization`, Base64 (codifica, non protezione).

<p class="material-label">Sezioni</p>

- [Sessioni HTTP](../3%20-%20Web/Approfondimenti.md#sessioni-http) <span class="slides">43 slide</span>
- Autenticazione HTTP <span class="slides">50 slide</span>
- [Authentication vs Authorization](../3%20-%20Web/Approfondimenti.md#authentication-vs-authorization) <span class="slides">22 slide</span>
- BASIC Authentication <span class="slides">16 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLScklGxTl2FMAI9rELUeCmjawEQXdj0NF07rChYU96_MSKUkXQ/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSfHjlORn9NOIm1AL75VKlOFeppya7QLRt8lb9dXtGqhqM7IDQ/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Web - Tracking</b> <span class="badge">2 sezioni</span> <span class="badge">2 quiz/form</span></summary>

- Incognito = cookie table separata e non persistente: cancella solo la history locale.
- Analytics: IFRAME/IMG/script invisibili verso un terzo + `Referer` → conteggio per pagina.
- Cookie del terzo di lunga durata → riconoscimento del singolo browser e della sua navigazione.
- Terzo presente su molti siti → profili su idee politiche, salute, situazione economica, religione.
- Web advertising: publisher/ad network/advertiser, contextual e targeted advertising, cookie syncing, device linking.

<p class="material-label">Sezioni</p>

- Incognito Browsing <span class="slides">14 slide</span>
- [Analytics e Tracking](../3%20-%20Web/Approfondimenti.md#analytics-e-tracking) <span class="slides">38 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSc4Oy017uHRb8lE8CMxEH2WA4MmpW-Klmvt47590mT0EfU64A/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLScPZLCOQ1mtNPmtSzX3zoyJ40nLtjnJmRv2Yn9SwBbsnkSxig/viewform){ .chip }

</details>

</div>

## Email

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Email - Arch Proto</b> <span class="badge">2 sezioni</span></summary>

- Mailbox, indirizzo email, dominio email; RR MX: dominio email → host mail server (entità di tipo diverso).
- MUA: webmail, app, mail client. Il mail client contatta sempre e solo il proprio mail server.
- Domini diversi: il mail server mittente si comporta da client SMTP verso quello destinazione.
- Autenticazione: sempre in POP, in SMTP solo per mittenti locali → Sender Address Spoofing possibile.
- Protocolli SMTP e POP a linee ASCII; formato email RFC 822 (header, linea vuota, body).

<p class="material-label">Sezioni</p>

- [E-mail: Architettura](../4%20-%20Email/Approfondimenti.md#e-mail-architettura) <span class="slides">43 slide</span>
- E-mail: Protocolli <span class="slides">17 slide</span>

<p class="material-label">Approfondimenti</p>

Tutti gli approfondimenti del capitolo: [Email](../4%20-%20Email/Approfondimenti.md)

</details>

<details class="topic" name="topics" markdown>
<summary><b>Email - Practical issues</b> <span class="badge">2 sezioni</span> <span class="badge badge-colab">1 Colab</span> <span class="badge">2 quiz/form</span></summary>

- Sender Address Spoofing banale (`swaks`); spam su scala enorme.
- Difese: molte euristiche su interazione SMTP, contenuti e indirizzo IP del client.
- Filtri molto accurati ma falsi positivi costosi; oggi conviene ingannare più che falsificare (SPF, DKIM).
- Interazione diretta con i server: `telnet`, `swaks`, `openssl s_client`; ostacoli pratici sulla frontiera.
- Forwarding, mailing list, "send as": cambiano il numero di mail server attraversati.

<p class="material-label">Sezioni</p>

- Spam e Sender Address Spoofing <span class="slides">23 slide</span>
- Forwarding, Mailing list, Send as <span class="slides">15 slide</span>

<p class="material-label">Colab Notebook</p>

[Email - Playing with swaks](https://drive.google.com/file/d/1Izh153vdUq5l3ScfgVrjC_LOAbhQGe4K/view){ .chip .chip-colab }

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSd6f8dmEW6EDvyFvrjOUIndofRXYZtctze6GlA-v_oDLaBX4g/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSdy60YEtiTIaya2KMKyIAnQwW-U4vljDkccRvHQgM7DcXenDw/viewform){ .chip }

</details>

</div>

## Network e IP

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Network</b> <span class="badge">3 sezioni</span> <span class="badge">2 quiz/form</span></summary>

- Network vs internetwork.
- Funzionalità Ethernet: indirizzi 6 byte, broadcast, connectionless, unreliable, message-oriented, MTU 1500.
- Frame Ethernet; parametri generali di una network technology; LAN vs WAN.
- Switch e access point: instradamento con switch table costruita automaticamente; non sono nodi e non hanno indirizzo.
- Nessuna configurazione per collegare un nodo; al mittente basta l'indirizzo di destinazione.

<p class="material-label">Sezioni</p>

- Network <span class="slides">9 slide</span>
- Ethernet: Funzionalità <span class="slides">12 slide</span>
- Ethernet: Implementazione <span class="slides">35 slide</span>

<p class="material-label">Approfondimenti</p>

Tutti gli approfondimenti del capitolo: [Network e IP](../5%20-%20IP/Approfondimenti.md)

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLScbEDuYsioqe02Rb61xfA_Si4Pq-e-87wX_aoa2vsTShZ05lw/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSeDRq0FuXwGsc43dkHggYInAOLdvNBP3CWJCQdU8MFINvySFg/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>IP - Internetwork</b> <span class="badge">2 sezioni</span> <span class="badge badge-colab">1 Colab</span></summary>

- Internetwork come network virtuale; funzionalità di Internet (connectionless, unreliable, 4 byte, MTU 64 KB).
- Due indirizzi per nodo, senza relazione tra loro; router con un indirizzo per ogni network.
- Azioni IP: test "IP-dst è sulla mia network?", consegna diretta o invio al default gateway; instradamento nei router.
- Il pacchetto non cambia mai, i frame sì; mai indirizzi IP nei campi di un frame.
- Internet unreliable per scelta (end-to-end principle); restano aperte configurazione, test, ARP, routing.

<p class="material-label">Sezioni</p>

- [Internetwork](../5%20-%20IP/Approfondimenti.md#internetwork) <span class="slides">25 slide</span>
- Internetwork: step by step <span class="slides">39 slide</span>

<p class="material-label">Colab Notebook</p>

[IP - Internetwork](https://drive.google.com/file/d/18pG36fx0yioDxzgd5dSLxGr71rzqO1dk/view){ .chip .chip-colab }

</details>

<details class="topic" name="topics" markdown>
<summary><b>IP - Netnum</b> <span class="badge">5 sezioni</span> <span class="badge">2 quiz/form</span></summary>

- Network number: intervallo di lunghezza potenza di 2, con i K bit meno significativi a zero.
- Un solo network number per network, non sovrapposti; indirizzi non usati non riutilizzabili altrove.
- Allocazione coordinata e database whois; subnetting autonomo delle organizzazioni.
- Notazione `/n`; indirizzo IP = network number + host number; host number 0 e tutti 1 riservati (minimo /30).
- Subnet mask: network number = `IP AND SM`; test "stessa network": `myIP AND mySM == IP-dst AND mySM`.

<p class="material-label">Sezioni</p>

- Network number <span class="slides">15 slide</span>
- [Network Number: Definizione ed Allocazione](../5%20-%20IP/Approfondimenti.md#network-number-definizione-ed-allocazione) <span class="slides">18 slide</span>
- Host number <span class="slides">18 slide</span>
- Subnet mask <span class="slides">10 slide</span>
- Network di IP-dst <span class="slides">13 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSdal-UrmISezgOTlBkyyxynhZGZxEnu6qj19_A_JaiabqugbA/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSeruC_Arda8qotmvgM8mlff9XNVx10CmwaikLtAaBc7xujMfQ/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>IP - How it works</b> <span class="badge">3 sezioni</span></summary>

- Configurazione statica vs dinamica; DHCP semplificato (DISCOVER broadcast, OFFER) sulla stessa network.
- ARP: da indirizzo IP a indirizzo Ethernet sulla propria network; ARP cache; campo `Type` per il demultiplexing.
- Gratuitous ARP ad ogni (ri)collegamento: rileva conflitti e aggiorna le switch table.
- Caso comune svolto: sequenza di frame di un nodo appena acceso, con gli errori tipici di ordinamento.
- Routing statico: tabella `network number → interfaccia + azione`, riga "altrimenti" indispensabile; cenni al dinamico.

<p class="material-label">Sezioni</p>

- Collegare un host a Internet <span class="slides">22 slide</span>
- ARP <span class="slides">36 slide</span>
- Routing <span class="slides">45 slide</span>

</details>

<details class="topic" name="topics" markdown>
<summary><b>IP - Subnetting</b> <span class="badge">2 sezioni</span></summary>

- L'organizzazione acquista dall'ISP un range interno al blocco dell'ISP.
- Resto di Internet: nulla da fare; ISP: modifica solo i propri router.
- OrgX: subnetting autonomo e routing statico con regole "altrimenti"; nessuno all'esterno ne è informato.
- Subnetting in binario: ogni bit fissato dimezza l'intervallo (/20 → quattro /22, otto /23, o combinazioni).
- Dimensionamento: arrotondare ogni network alla potenza di 2 superiore, poi sommare e arrotondare.

<p class="material-label">Sezioni</p>

- Organizzazioni: Routing e indirizzi IP <span class="slides">10 slide</span>
- Subnetting <span class="slides">27 slide</span>

</details>

<details class="topic" name="topics" markdown>
<summary><b>IP - Privati Residenziali</b> <span class="badge">4 sezioni</span> <span class="badge">3 quiz/form</span></summary>

- Range privati riservati; il router di frontiera scarta i pacchetti con IP privato → connettività solo interna.
- Perché si usano: pochi nodi esposti, gestione più semplice, pochi indirizzi pubblici necessari.
- Stesso indirizzo privato in moltissime organizzazioni (univoco solo nel proprio spazio di indirizzamento).
- NAT: un unico indirizzo verso l'esterno, nessuna configurazione per i client, configurazione per esporre un server.
- Network point-to-point e frame PPP; "router di casa" = router + switch + AP + NAT + DHCP + firewall.

<p class="material-label">Sezioni</p>

- Indirizzi IP Privati <span class="slides">11 slide</span>
- NAT: funzionalità <span class="slides">12 slide</span>
- Network point-to-point <span class="slides">10 slide</span>
- [Internet at home](../5%20-%20IP/Approfondimenti.md#internet-at-home) <span class="slides">12 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSdVmawA26w4AoF_vVx37l3UYe0FIrBI7yhzU7Z3WglYspz7XQ/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSeuAUoxS4DU5FdO7XdtsgMbH2cVjBX7rOUkkPUQhXW-xclp9A/viewform){ .chip } [Vero/Falso](https://docs.google.com/forms/d/e/1FAIpQLSeFeQXtfck7wf3rPloNsAeq1zx1yqN5E1zfvYjaC96AFibtbQ/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>IP - Firewall</b> <span class="badge">3 sezioni</span> <span class="badge">3 quiz/form</span></summary>

- Vulnerabilità RCE e worm (SQL Slammer, WannaCry) → non si può più permettere ogni tipologia di traffico.
- Firewall: filtra su IP address e port number, su frontiera o su endpoint, con default "tutto proibito".
- Le connessioni TCP sono bidirezionali → regole sempre in coppia (altrimenti bocciatura automatica).
- Esempi svolti: proxy, SMTP, DNS, POP, HTTP, entranti e uscenti; gergo "entrante/uscente" = connessioni.
- Realtà: regole più permissive del necessario; traffico interno libero → un nodo infetto blocca l'organizzazione.

<p class="material-label">Sezioni</p>

- [Firewall - Necessità](../5%20-%20IP/Approfondimenti.md#firewall-necessita) <span class="slides">11 slide</span>
- Firewall <span class="slides">24 slide</span>
- Firewall reali <span class="slides">6 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSfl8d1Dln3ZT9PTVawU6AzYbJ3ZWJtsLRJ2FB84V4QVJFmVFg/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSctlqXWxh8zDaD-K4DNrcVzU-CXh8TYBIdKWHKn3eby8eDwoQ/viewform){ .chip } [Vero/Falso](https://docs.google.com/forms/d/e/1FAIpQLSfCMo4pMAF2ptWAL4FcfRYhYiwQsR2WAyEjDZZ-cLQIOSF06Q/viewform){ .chip }

</details>

</div>

## Network Security

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Security - Defs Crypto</b> <span class="badge">5 sezioni</span> <span class="badge badge-colab">1 Colab</span> <span class="badge">2 quiz/form</span></summary>

- Scenario: sequenza di byte associata a un Subject, su canale nello spazio e nel tempo; Network Attacker che osserva, modifica, fabbrica.
- Proprietà: Authentication, Secrecy, Integrity; nessun protocollo visto finora le garantisce.
- Crittografia a chiave privata: solo Secrecy; "sono troppe" e "devo provarle tutte" (Enigma).
- HMAC: Authentication e Integrity, non Secrecy. Chiave pubblica: coppia KPUB/KPRIV, molto più lenta.
- Filo conduttore: distribuzione delle chiavi; il canale sicuro aggiuntivo non è utilizzabile su Internet.

<p class="material-label">Sezioni</p>

- [Security: Introduzione](../6%20-%20Network%20Security/Approfondimenti.md#security-introduzione) <span class="slides">16 slide</span>
- Garanzie di Sicurezza <span class="slides">19 slide</span>
- [Crittografia a chiave privata](../6%20-%20Network%20Security/Approfondimenti.md#crittografia-a-chiave-privata) <span class="slides">26 slide</span>
- Distribuzione delle Chiavi <span class="slides">11 slide</span>
- Crittografia a chiave pubblica <span class="slides">27 slide</span>

<p class="material-label">Approfondimenti</p>

Tutti gli approfondimenti del capitolo: [Network Security](../6%20-%20Network%20Security/Approfondimenti.md)

<p class="material-label">Colab Notebook</p>

[OpenSSL](https://drive.google.com/file/d/1CdsFdKXsmo2QimhwrWq15IOG8YV8FxQg/view){ .chip .chip-colab }

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSduzeApOQCj754TPOJ_jUziDTdVyrKzqFNhTt2vTDrwO_W3CQ/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLScTO04ho67QH1KMEx4dsF827KVdAGl-oN5J6kt8NezR8iqoAg/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Certificati Uso</b> <span class="badge">2 sezioni</span> <span class="badge">2 quiz/form</span></summary>

- Certificato: associazione `<Subject, KPUB>` garantita da una Certification Authority.
- Rilascio: la CA accerta una sola volta il diritto a usare quel Subject (RR TXT, documenti di identità).
- Due assunzioni: verifica infallibile di autenticità e integrità + "ogni CA dice sempre la verità".
- Valgono solo per le CA in KeySet e TrustSet → la validità non è intrinseca, dipende da chi verifica.
- Tecnica generale: certificati → chiave pubblica (lenta) per concordare la chiave di sessione → chiave privata (veloce) per i dati.

<p class="material-label">Sezioni</p>

- Distribuzione delle chiavi: Soluzione moderna <span class="slides">39 slide</span>
- Public Key Cryptography in pratica <span class="slides">28 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSdnfFSUvq0kdGJXVxbiLleR5bZctKAirV06KwA2-0FaTSde2Q/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSdMXeOLtGuPmdmVnqRj0HNeqP8MtyYTcNtQx-kZe52UmGI6ag/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>HTTPS</b> <span class="badge">3 sezioni</span> <span class="badge">3 quiz/form</span></summary>

- TLS su TCP: Secrecy, Integrity, Authentication del DNS name del server.
- Apertura: invio del nome (SNI), ricezione e verifica del certificato, controllo del Subject, invio di KS crittata.
- Funziona perché solo il legittimo proprietario conosce la KPRIV e sa decrittare KS.
- Non dà: availability, autenticazione del client, garanzia che l'utente usi il DNS name giusto (problema irrisolto).
- HTTPS: utile anche prima delle credenziali (FORM autentico e integro); cookie `Secure`; certificate chain.

<p class="material-label">Sezioni</p>

- TLS: Funzionalità e Implementazione <span class="slides">67 slide</span>
- [HTTPS](../6%20-%20Network%20Security/Approfondimenti.md#https) <span class="slides">15 slide</span>
- Capire le proprietà di HTTPS <span class="slides">16 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSdGgon5QxNST-mkbp0u4tch6rkm7q16AfZtuuSjDWdIN2C4bQ/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSf1Ru9W6VqGkli0CYYDIvX8AvSBARK457iZJyTTmZibHx2-fA/viewform){ .chip } [Vero/Falso](https://docs.google.com/forms/d/e/1FAIpQLSeMQWp3vzs1v920lfpwT1AJ3Nx4uvKwVdqpQ3_dgDdQ7pwy5A/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Firma Digitale</b> <span class="badge">2 sezioni</span> <span class="badge">2 quiz/form</span></summary>

- Limite di TLS: I+A valgono solo sulla connessione e solo mentre esiste.
- Obiettivo: I+A su qualunque canale, verificabili da chiunque e in qualunque momento.
- Firma con la KPRIV, verifica con la KPUB; nessuna ipotesi sul canale, su ritardi o ordine di arrivo.
- Con il certificato si passa dall'autenticazione della chiave a quella del Subject; formati PKCS7/PKCS12/p7m.
- Applicazione chiave: firma di eseguibili e aggiornamenti. "Autentico e integro" ≠ vero, ≠ sicuro.

<p class="material-label">Sezioni</p>

- Firma digitale <span class="slides">27 slide</span>
- Firma digitale in pratica <span class="slides">19 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSe19xK-cTAD0cv3s6_D8AMdry8pSdDIjkpTvUp5VTysTPq_ag/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSdyzITkqTmIBdeHHLTlLZUalqw0_MkQ0qDEcJrzRIAfc_-KtA/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Certificati Impl</b> <span class="badge">4 sezioni</span> <span class="badge">3 quiz/form</span></summary>

- Fidarsi di una CA le dà un potere enorme (casi Kazakhstan, Russia, regole europee).
- Non c'è modo di essere certi che una CA non certifichi associazioni false.
- Via la "bacchetta magica": ogni certificato è firmato dall'Issuer, la validazione ne verifica la firma con la KPUB del KeySet.
- Esempi: autenticazione server in HTTPS e verifica di un PDF firmato; dove stanno KeySet, TrustSet, PersonalSet.
- Inizializzazione: non da certificati self-signed su canale non sicuro, ma dal sistema operativo (fiducia nel fornitore).

<p class="material-label">Sezioni</p>

- Trusted CA <span class="slides">12 slide</span>
- Autenticità ed Integrità dei certificati <span class="slides">19 slide</span>
- KeySet e TrustSet in pratica <span class="slides">10 slide</span>
- Inizializzazione KeySet e TrustSet <span class="slides">10 slide</span>

<p class="material-label">Quiz e domande</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLScpZTrUjSEcTmmPST8c_ENQvauJ2tGoQ-fpA3CuZr5Rj98COg/viewform){ .chip } [Domande aperte](https://docs.google.com/forms/d/e/1FAIpQLSd8ei1RJI7z2t2tLgJjn2n2HKg55UqjsYu5aSfEoqbSn0fSeA/viewform){ .chip } [Vero/Falso](https://docs.google.com/forms/d/e/1FAIpQLScWgDSI9-0__tebrM0vDJPp3s3uuoWIZZRnxhkvJI69sYk-CA/viewform){ .chip }

</details>

</div>
