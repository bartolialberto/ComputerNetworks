# Risorse

## DNS - Architettura

- [Domain Name Industry Brief - Dashboards](https://dnib.com/dashboards/) Dati statistici sulla dimensione del DNS.
- [DNS Zone Stats](https://www.netmeister.org/tldstats/) On this page you can find links to graphs displaying the total domain count per TLD zone.
- [Nameserver Basics: What is an Authoritative Server? What is a Recursive Server?](https://kb.isc.org/docs/aa-00817) Nameserver functionality can be divided into two main categories: authoritative service and recursive service....An *authoritative* nameserver is one that is configured to answer queries for a specified set of zones and satisfies queries from its own data without needing to reference another source. A *recursive* nameserver is one that answers queries by asking other nameservers for the answer.  It will satisfy queries from cache if possible, but otherwise it traverses the Internet...until it finds one that provides the answer(s) that it can return to its client.
- [The Internet Domain Name System Explained for Non-Experts](https://www.internetsociety.org/resources/doc/2004/the-internet-domain-name-system-explained-for-non-experts-by-daniel-karrenberg/) Una descrizione di come è realizzato il DNS (come interagiscono i name server tra loro e molto altro).
- [Root Name Servers](https://root-servers.org/) The 13 root name servers are operated by 12 independent organisations. 
    - Each IP address used for root name servers actually corresponds to *many* different servers, thanks to a technology called *anycast* that we will not study in this course (thus the number of root name servers is much greater than 13). [This interaction](https://chat.openai.com/share/a587592b-9074-4d6d-bb0c-391b559a2a27) with ChatGPT provides an overview of how anycast works.  
- [Root Name Servers Traffic](https://rssac002.root-servers.org/) Count of queries made to root name servers (daily averages): They are in the order of hundreds of billions queries every day.

## Importanza strategica

- [Can I block the DNS in an entire nation?](https://www.sciencedirect.com/science/article/pii/S0140366421003546) *"Robustness analysis of DNS paths and web access paths in public administration websites - Computer Communications", Dec. 2021, Alberto Bartoli*. In this paper we examine the dependence of a large set of public administration websites on DNS entities for four different countries: Italy, Germany, UK and US. We collected the dependencies of those websites from DNS zones, nameservers, networks and assessed the potential *global* impact of *localized* *attacks* on those entities: How many websites could be affected, whether in name resolution or web server access, *by an attack on a single* zone, nameserver, network? How prevalent is the usage of groups of IP addresses, networks for providing redundancy? How many websites could be affected *by an attack to one* of those groups?

### Name server DNS4EU

- [DNS4EU](https://www.joindns4.eu/) as a secure-infrastructure project provides a protective, privacy-compliant, and resilient DNS service to strengthen digital sovereignty and security for EU citizens, governments, and critical infrastructure.

### Alcuni attacchi importanti

- [Global DNS Hijacking Campaign: DNS Record Manipulation at Scale](https://cloud.google.com/blog/topics/threat-intelligence/global-dns-hijacking-campaign-dns-record-manipulation-at-scale/) ... a wave of DNS hijacking that has affected dozens of domains belonging to government, telecommunications and internet infrastructure entities across the Middle East and North Africa, Europe and North America.
- [DNS Hijacking Abuses Trust In Core Internet Service](https://blog.talosintelligence.com/seaturtle/) ...a new cyber threat campaign that we are calling "Sea Turtle," which is targeting public and private entities, including national security organizations, located primarily in the Middle East and North Africa. The ongoing operation likely began as early as January 2017 and has continued through the first quarter of 2019. Our investigation revealed that at least 40 different organizations across 13 different countries were compromised. 
- [DNS hijacks at two cryptocurrency sites point the finger at GoDaddy, again](https://therecord.media/two-cryptocurrency-portals-are-experiencing-a-dns-hijack-at-the-same-time) Two cryptocurrency portals are currently dealing with DNS hijacking attacks that are redirecting visitors to fake versions of their websites where crooks are trying to collect seed phrases and private keys from visitors so they can access wallets and steal their funds.
- [Hackers breached Greece's top-level domain registrar](https://www.zdnet.com/article/hackers-breached-greeces-top-level-domain-registrar/) State-sponsored hackers have breached ICS-Forth, the organization that manages Greece's top-level domain country codes of .gr and .el.
- [UK domain registry Nominet confirms breach via Ivanti zero-day](https://www.bleepingcomputer.com/news/security/uk-domain-registry-nominet-confirms-breach-via-ivanti-zero-day-vulnerability/) Nominet, the official .UK domain registry and one of the largest country code registries, has confirmed that its network was breached two weeks ago using an Ivanti VPN zero-day vulnerability. The company manages and operates over 11 million .uk, .co.uk, and .gov .uk domain names and other top-level domains, including .cymru and .wales. It also ran the U.K.'s Protective Domain Name Service (PDNS) on behalf of the country's National Cyber Security Centre (NCSC) until September 2024, protecting over 1,200 organizations and over 7 million end users.

### Un guasto molto importante

- [AWS outage exposes Achilles heel: central control plane - Too many services depend not just on one cloud provider, but on one location](https://www.theregister.com/off-prem/2025/10/20/aws-outage-exposes-achilles-heel-central-control-plane/1236001) Il 20 ottobre 2025 molti servizi Internet usati da molti milioni di utenti in tutto il mondo si sono bloccati o sono diventati lentissimi. Tra questi Apple Music, Airbnb, Spotify, Reddit, Perplexity AI, Duolingo, Goodreads, Fortnite, Apple TV, Mc Donald's App, Signal e molti altri (compresi alcuni servizi della pubblica amministrazione UK). Tutti questi servizi dipendono in tutto o in parte da funzionalità software in Amazon Web Services (AWS), uno dei principali fornitori di servizi cloud al mondo. AWS è composto internamente da molti servizi software. Il motivo scatenante del blocco globale è stato un *problema nella risoluzione DNS* del nome di un particolare servizio usato internamente in AWS. (Avevo citato questo evento in uno dei miei blog post "[Cose che racconto nei corsi - e che poi si verificano](https://bartoli-alberto.blogspot.com/2025/10/cose-che-racconto-nei-corsi-e-che-poi.html)").

## Resource Records 

### Interrogare il DNS

- [dig Linux man page](https://linux.die.net/man/1/dig) Linux command for interacting with web servers, used in one of the Colab notebooks above.
- [Online DNS Lookup](https://www.digwebinterface.com/) Webapp for interacting with name servers (a sort of *dig on line*). Specify query (name and type) and name server IP address.
- The exact same operations of `dig` can be performed with `nslookup`, which is available in both Linux and Windows (with some differences between the two platforms). The syntax and output of `nslookup` is different from that of `dig`. [Search for a tutorial](https://www.google.com/search?q=nslookup+command) if you are interested.

## Creazione di domini

- [OVHcloud - domains](https://www.ovhcloud.com/en/domains/) Esempio di Registrant in cui acquistare un dominio, predisposto per "molti" TLD. E' anche un "DNS Provider" nel senso che i RR per il dominio saranno memorizzati nei suoi name server (non occorre cioè avere dei name server per gestire il dominio acquistato).
- *Internet Corporation for Assigned Names and Numbers (ICANN)* is the organization that "coordinates" the DNS globally. Its website contains all the technical and procedural definitions related to how domains must be managed. A few relevant pages:

    - [Registrant](https://www.icann.org/registrants) A domain name registrant is an individual or entity who registers a domain name. 
    - [Registrar ("DNS provider")](https://www.icann.org/resources/pages/registrars-0d-2012-02-25-en) An entity wishing to register a domain name under a generic top-level domain ("gTLD") may do so by using a registrar.
    - [Registry operator](https://www.icann.org/resources/pages/registries/registries-en) The owner of a TLD (a TLD is a "registry").
    - [Registro.it](https://www.nic.it/en/the-world-of-it/about-us) The owner of the `.it` domain (Consiglio Nazionale delle Ricerche, Pisa). [Come diventare](https://www.nic.it/it/registrar/diventa-registrar) un [Registrar](https://www.nic.it/it/registrar) (DNS provider) in grado di creare domini sotto `.it`.

- [Domain Name Stat](https://domainnamestat.com/statistics/registrar/others) Statistics by TLD, by country, by Registrar.

## Identificare il proprietario di un dominio 

Ci sono molti siti web gratuiti che offrono questo servizio (`whois`).

Nei domini di *secondo livello* (SLD) l'identità del proprietario (*Registrant*) può essere disponibile o meno, a seconda delle normative legali del paese in cui opera il DNS Provider (*Registrar*) e del Registrar stesso. L'Autorità Giudiziara può obbligare il Registrar a fornire l'identità del Registrant. In alcuni paesi, il Registrar può rifiutarsi di fornire l'identità del Registrant. Ovviamente, i criminali informatici che hanno necessità di acquistare domini li acquistano da Registrar "noti" per essere refrattari alle richieste dell'Autorità Giudiziaria (cosiddetti "*bulletproof*").

- Esempio in cui il Registrant è disponibile: [https://who.is/whois/generali.it](https://who.is/whois/generali.it).
- Esempio in cui il Registrant non è disponibile: [https://who.is/whois/morganlaure.com](https://who.is/whois/morganlaure.com).

Nei domini di *terzo livello* il Registrant *non* è mai disponibile via `whois`. E' disponibile solo il Registrant del dominio di secondo livello corrispondente, con le limitazioni di cui sopra. Esempio: cercando `bartoli.inginf.units.it` su [https://www.whois.com/whois/](https://www.whois.com/whois/) si ottiene [https://www.whois.com/whois/units.it](https://www.whois.com/whois/units.it) come risposta.

- [WHOIS: Fragile, unparseable, obsolete... and universally relied upon](https://www.netmeister.org/blog/whois.html) Detailed description of `whois`: how it works and some history.

### Sequestri di domini

- [DOJ, Microsoft seize dozens of domains ‘used by Russian intelligence agents’](https://therecord.media/doj-microsoft-seize-domains-russian-intelligence) Uno dei numerosissimi casi di cronaca relativi al "sequestro" (disattivazione) di domini associati ad attività fraudolenta. In questo caso una campagna di *spear* phishing (cioè phishing mirato verso persone specifiche) attribuita ad una organizzazione associata al governo russo.

- [Italy demands Google poison DNS under strict Piracy Shield law](https://arstechnica.com/gadgets/2025/03/italian-court-orders-google-to-block-iptv-pirate-sites-at-dns-level/) Italy is using its Piracy Shield law to go after Google, with a court ordering the Internet giant to immediately begin poisoning its public DNS servers. The goal is to prevent illegal football streams, but the effort has already caused collateral damage. 




