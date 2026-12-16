# Risorse

## Internetwork

- [What's the max speed on Ethernet?](https://blog.erratasec.com/2013/10/whats-max-speed-on-ethernet.html#.XFRQq6rYoaY) A 1-gbps Ethernet link has the precise bit-rate of 1000000000.0 bits-per-second (bps). But for port scanning, the more important metric is "packets-per-second" (pps). We have to divided the bit rate by packet size in order to get the packet rate. In this post, I "show my work" showing the math to derive this.
- [Cloudflare Radar - Traffic (Italy)](https://radar.cloudflare.com/traffic/it#mobile-vs-desktop) Interesting statistics on the type of traffic observed by Cloudflare in Italy (as well as in every other country).
- [Cloudflare Radar - Performance (Italy)](https://radar.cloudflare.com/quality/it) this is about Internet performance (bandwidth, latency, DNS response time).
- [PROTOCOL EXPLORER - LEARN HOW THE INTERNET WORKS](https://protocol-explorer-alpha.vercel.app) Bellissimo sito con animazioni interattive e spiegazioni di traffico reale per molti protocolli. **Attenzione**. Può essere rischioso come strumento di studio e preparazione per due motivi: mostra il traffico reale, non quello semplificato perché diverso (DHCP, TLS) o semplificato perché omesso (apertura connessioni TCP) che facciamo nel corso; non fa riflettere su come si ottengono le informazioni per costruire frame/pacchetti, il che è fondamentale nel corso (esempio: nei frame indirizzati al router, come è ottenuto l'indirizzo Ethernet di destinazione). Fatte queste premesse, è bellissimo. 

## Network Number: Definizione ed Allocazione

### A chi appartiene un dato indirizzo IP?

Ci sono moltissimi siti web gratuiti che offrono questo servizio.

Le informazioni di "geolocalizzazione" sono sempre approssimate. Ad esempio, [questo indirizzo IP](https://ipgeolocation.io/what-is-my-ip/131.114.9.252) appartiene all'Università di Pisa ma è geolocalizzato a Roma. Quello qui sotto è un indirizzo IP di una utenza residenziale in una città della Spagna a più di 200 km da Madrid ma è geolocalizzato a Madrid:

![img_ip.png](img_ip.png)

Le informazioni sul proprietario sono visibili solo per le utenze non residenziali. L'indirizzo dell'Università di Pisa è attribuito al proprietario effettivo, mentre per l'indirizzo IP dell'utenza residenziale è visibile solo l'Internet Provider dell'utenza. Per risalire al proprietario effettivo di un dato indirizzo IP in un dato momento è necessaria una ispezione dei log dell'Internet Provider, il che è normalmente possibile solo all'Autorità Giudiziaria della rispettiva nazione.

### LIR - Local Internet Registries

- [Regional Internet Registries (RIR)](https://www.nro.net/about/rirs/)
There are five RIRs in the world. RIRs manage, distribute, and register Internet number resources (IPv4 and IPv6 address space and Autonomous System (AS) Numbers) within their respective regions.
- [RIPE NCC: Regional Internet Registry for Europe, Middle East and Central Asia](https://www.ripe.net/), we serve over 20,000 members in 76 countries.
- [RIPE IPs and ASNs management](https://www.ripe.net/manage-ips-and-asns/)
We distribute Internet number resources to our members and provide tools to help them manage their allocations and assignments.

### IXP - Internet Exchange Points

- [PeeringDB](https://www.peeringdb.com/) Physical locations where Internet Service Providers can connect to each other. Searchable by ISP and other criteria.
- [Internet Exchange Map](https://www.internetexchangemap.com/)
- [This interaction with ChatGPT](https://chat.openai.com/share/1af889eb-ec84-486c-b004-cec57051f1e6) provides more details about IXPs.

### Storia di Internet in Italia

- [25 anni di Internet
"Ricordo quel primo click"](https://firenze.repubblica.it/cronaca/2011/04/30/news/25_anni_di_internet_ricordo_quel_primo_click-15550074/) La persona che ha avuto il ruolo principale e fondamentale per portare Internet in Italia è *Luciano Lenzini* (ho avuto l'onore di assistere ai suoi seminari sulle reti di calcolatori, quando ero studente; il docente di cui parlo [in fondo a questo post sul modello OSI](https://bartoli-alberto.blogspot.com/2013/08/qualcuno-si-ricorda-del-modello-osi.html) era lui). 
- [UniBO si Apre al Mondo: 
Un Racconto Personale del Primo Collegamento a Internet](https://www.cs.unibo.it/~babaoglu/papers/pdf/Internet_UniBO.pdf) Il "capitolo italiano", a partire da pg. 5, racconta come l'Università di Bologna si collegò ad Internet nel 1988. Racconto scritto dalla persona che se ne è occupata, *Ozalp Babaoglu* (con il quale ho avuto il piacere ed il privilegio di lavorare [quando ero studente di dottorato](https://bartoli-alberto.blogspot.com/2024/03/la-phd-school-piu-importante-della-mia.html), molti anni fa).
- [Le origini di Internet in Italia](https://www.originiinternetitalia.it/it/).

## Internet at home

- [How to Tap Your Network and See Everything That Happens On It](https://lifehacker.com/how-to-tap-your-network-and-see-everything-that-happens-1649292940) We’ll show you how to map out your network, take a peek under the covers to see who’s talking to what, and how to uncover devices or processes may be sucking down bandwidth (or are unexpected guests on your network).

## Firewall - Necessità

- [Internet Exposure Dashboard, Italy (Shodan)](https://exposure.shodan.io/#/IT) Quantità e tipologia di dispositivi "vulnerabili" esposti su Internet in Italia. Per approfondire è necessario fare login e conoscere la sintassi per fare query specifiche per protocollo, locazione, etc.
- [Honeypot dashboard (Shadowserver)](https://dashboard.shadowserver.org/#honeypot) Statistiche aggiornate quotidianamente sui tentativi di attacco ricevuti da dispositivi intenzionalmente esposti su Internet ("honeypot"). Questo sito mantiene anche statistiche sui dispositivi vulnerabili esposti du Internet.
