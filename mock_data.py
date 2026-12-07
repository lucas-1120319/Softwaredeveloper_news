MOCK_ARTICLE_COUNT = 12
MOCK_MODEL_NAME = "mock-data (0 tokens)"

MOCK_BODY_HTML = """
<p style="margin:0 0 20px 0; font-size:15px; color:#374151;">
  Hier is je tech-update voor de afgelopen 24 uur, gefilterd en geselecteerd voor software developers (meest impactvolle items bovenaan per categorie).
</p>

<h2 style="margin:24px 0 12px 0; font-size:17px; color:#0f172a; border-bottom:2px solid #e2e8f0; padding-bottom:6px;">
  1. Software Development
</h2>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #2563eb; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      Android 17 running in a browser tab on Linux compiled to WebAssembly (unkernel)
    </div>
    <span style="flex-shrink:0; white-space:nowrap; font-size:12px; font-weight:600; color:#1e40af; background-color:#dbeafe; padding:2px 8px; border-radius:999px;">
      482 interacties
    </span>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Dit project laat zien hoe ver WebAssembly en browser-virtualisatie inmiddels zijn door een volledig Android 17-systeem binnen een webpagina te draaien. Het biedt developers fascinerende inzichten in de grenzen van client-side uitvoering en OS-emulatie in de browser.
  </div>
  <a href="https://wasmdroid.dev/" style="font-size:13px; color:#2563eb; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #2563eb; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      What are the filter / map / reduce of error handling?
    </div>
    <span style="flex-shrink:0; white-space:nowrap; font-size:12px; font-weight:600; color:#1e40af; background-color:#dbeafe; padding:2px 8px; border-radius:999px;">
      219 interacties
    </span>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Een verhelderend artikel dat functionele programmeerconcepten toepast op error handling, wat helpt bij het schrijven van robuustere code. Het biedt developers een structureel mental model om uitzonderingen en fouten elegant en voorspelbaar af te vangen.
  </div>
  <a href="https://ryelang.org/blog/posts/filter-map-reduce-of-error-handling/" style="font-size:13px; color:#2563eb; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #2563eb; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      Using 4016017 threads and asynchronous exceptions to solve AoC1.1
    </div>
    <span style="flex-shrink:0; white-space:nowrap; font-size:12px; font-weight:600; color:#1e40af; background-color:#dbeafe; padding:2px 8px; border-radius:999px;">
      134 interacties
    </span>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Een extreme en leerzame duik in concurrency door meer dan 4 miljoen threads en asynchrone exceptions in te zetten voor een Advent of Code-puzzel. Het biedt diepgaande technische lessen over thread-management en de limieten van moderne runtimeomgevingen.
  </div>
  <a href="https://alt-romes.github.io/posts/2026-12-03-using-4016017-threads-and-asynchronous-exceptions.html" style="font-size:13px; color:#2563eb; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #2563eb; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      Avent of TinyGo: //go:inline
    </div>
    <span style="flex-shrink:0; white-space:nowrap; font-size:12px; font-weight:600; color:#1e40af; background-color:#dbeafe; padding:2px 8px; border-radius:999px;">
      58 interacties
    </span>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Deze blogpost duikt in de details van de nieuwe <code>//go:inline</code> directive in TinyGo, waarmee je compiler-gedrag kunt beïnvloeden voor embedded systemen. Dit is met name waardevol voor developers die werken aan prestatie-optimalisatie in resource-gehandicapte omgevingen.
  </div>
  <a href="https://dave.cheney.net/2026/12/07/avent-of-tinygo-go-inline" style="font-size:13px; color:#2563eb; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<h2 style="margin:24px 0 12px 0; font-size:17px; color:#0f172a; border-bottom:2px solid #e2e8f0; padding-bottom:6px;">
  2. Cybersecurity
</h2>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #dc2626; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      Microsoft warns of Exchange Server zero-day exploited in attacks
    </div>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Microsoft heeft gewaarschuwd voor een actief misbruikte zero-day kwetsbaarheid in Exchange Server waarvoor momenteel nog geen patch beschikbaar is. Beheerders en developers van on-premise infrastructuren moeten direct mitigatiemaatregelen treffen om aanvallen te voorkomen.
  </div>
  <a href="https://www.bleepingcomputer.com/news/security/microsoft-warns-of-exchange-server-zero-day-exploited-in-attacks/" style="font-size:13px; color:#dc2626; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #dc2626; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      TeamViewer urges customers to patch max severity RCE chain
    </div>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    TeamViewer roept gebruikers dringend op om een kritieke RCE-kwetsbaarheid (maximale severity score) te patchen die via een aanvalsketen kon worden misbruikt. Developers en sysadmins die software-integraties beheren moeten deze update met hoge prioriteit doorvoeren.
  </div>
  <a href="https://www.bleepingcomputer.com/news/security/teamviewer-urges-customers-to-patch-max-severity-rce-chain/" style="font-size:13px; color:#dc2626; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #dc2626; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      Yes, P-256 is probably cooked
    </div>
    <span style="flex-shrink:0; white-space:nowrap; font-size:12px; font-weight:600; color:#991b1b; background-color:#fee2e2; padding:2px 8px; border-radius:999px;">
      364 interacties
    </span>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Een technische analyse die betoogt dat de veelgebruikte P-256 elliptische curve cryptografie mogelijk niet meer zo veilig is als gedacht. Dit is cruciale informatie voor developers en security-architecten die moderne encryptiestandaarden evalueren.
  </div>
  <a href="https://www.int08h.com/post/how-cooked-are-your-keys/" style="font-size:13px; color:#dc2626; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #dc2626; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      I Found an RCE on www.google.com
    </div>
    <span style="flex-shrink:0; white-space:nowrap; font-size:12px; font-weight:600; color:#991b1b; background-color:#fee2e2; padding:2px 8px; border-radius:999px;">
      195 interacties
    </span>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Een interessante write-up over het ontdekken van een Remote Code Execution (RCE) kwetsbaarheid in een Django-template van Google. Het benadrukt hoe belangrijk het is om template-injectie en inputvalidatie serieus te nemen, zelfs bij enterprise-applicaties.
  </div>
  <a href="https://simonkoeck.com/writeups/google-formbox-django-template-rce" style="font-size:13px; color:#dc2626; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<h2 style="margin:24px 0 12px 0; font-size:17px; color:#0f172a; border-bottom:2px solid #e2e8f0; padding-bottom:6px;">
  3. Tech Algemeen
</h2>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #059669; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      Intel Hyper-Threading bug in multiple Core CPU generations
    </div>
    <span style="flex-shrink:0; white-space:nowrap; font-size:12px; font-weight:600; color:#065f46; background-color:#d1fae5; padding:2px 8px; border-radius:999px;">
      248 interacties
    </span>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Er is een hardnekkige bug ontdekt in de Hyper-Threading implementatie van diverse Intel Core-generaties waarvoor geen directe fix komt. Dit heeft directe implicaties voor developers en datacenter-beheerders die vertrouwen op maximale thread-utilisatie en CPU-isolatie.
  </div>
  <a href="https://www.notebookcheck.net/Intel-finds-Hyper-Threading-bug-affecting-multiple-Core-CPU-generations-but-has-no-fix-for-it.1468434.0.html" style="font-size:13px; color:#059669; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #059669; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      Maxwell made DeepSeek-v4.1-Flash on B200s faster than comparable GB300s
    </div>
    <span style="flex-shrink:0; white-space:nowrap; font-size:12px; font-weight:600; color:#065f46; background-color:#d1fae5; padding:2px 8px; border-radius:999px;">
      176 interacties
    </span>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    Dit artikel belicht hoe software- en hardware-optimalisaties op Blackwell (B200) GPU's indrukwekkende snelheidswinsten opleveren voor grootschalige AI-modellen. Het onderstreept hoe cruciaal hardware-specifieke tuning blijft voor de toekomst van AI-inferentie.
  </div>
  <a href="https://www.doubleai.com/research/gb300-speed-on-b200-hardware" style="font-size:13px; color:#059669; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #059669; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      NSA weighing restrictions on AI-powered cryptography work
    </div>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    De Amerikaanse inlichtingendienst NSA overweegt beperkingen op het gebruik van AI bij cryptografisch onderzoek en ontwikkeling. Dit kan ingrijpende gevolgen hebben voor de snelheid en openheid van innovaties op het snijvlak van AI en cybersecurity.
  </div>
  <a href="https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/" style="font-size:13px; color:#059669; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>

<div style="margin-bottom:14px; padding:12px 14px; background-color:#f8fafc; border-left:3px solid #059669; border-radius:6px;">
  <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:4px;">
    <div style="font-weight:700; font-size:15px; color:#111827;">
      FBI urges automated defenses against AI-powered cyberattacks
    </div>
  </div>
  <div style="font-size:14px; color:#374151; margin-bottom:6px;">
    De FBI roept organisaties op om over te schakelen op geautomatiseerde, AI-gedreven verdedigingsmechanismen om gelijke tred te houden met geavanceerde cyberaanvallen. Dit signaleert een bredere industriële shift waarin handmatige security-operaties niet langer volstaan.
  </div>
  <a href="https://www.bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks/" style="font-size:13px; color:#059669; text-decoration:none; font-weight:600;">Lees artikel &rarr;</a>
</div>
"""