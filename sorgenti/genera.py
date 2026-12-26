import html, urllib.parse as U
from pathlib import Path
QUI = Path(__file__).parent
TAG = 'inst080-21'
az = lambda q: 'https://www.amazon.it/s?' + U.urlencode({'k': q, 'tag': TAG})
dp = lambda a: f'https://www.amazon.it/dp/{a}?tag={TAG}'
CD = 'https://chronodaddy.it/'
# id, nome, categoria, budget, diametro, ansa-ansa, spessore, acqua, movimento, referenze, perché, difetto, video, fonte, forma
W = [
 ('f91w', 'Casio F-91W', 'digitale', 1, 35.2, 38.2, 8.5, 'solo schizzi', 'Quarzo, circa 7 anni di batteria',
  [('F-91W-1', 'nero')], 'Pesa 21 grammi e sparisce sotto la camicia. È il modo meno costoso per capire se ti piace un orologio piccolo.',
  'Non è adatto al nuoto e la luce è debole.', None, 'https://www.varusteleka.com/en/products/casio-f-91w-1yeg', 'q'),
 ('srpj81', 'Seiko 5 Sports Field 36 mm', 'field', 2, 36.4, 44.4, 12.5, '100 m', 'Automatico 4R36, circa 41 ore',
  [('SRPJ81K1', 'nero, bracciale'), ('SRPJ83', 'altro colore'), ('SRPJ85', 'altro colore')],
  'Quadrante leggibile, giorno e data, misura da orologio militare classico. Con un NATO cambia faccia.',
  'È spesso 12,5 mm: sotto un polsino stretto si nota.', CD + '2026/11/15/seiko-5-srpj81k1-il-field-compatto-che-merita-attenzione/', 'https://www.seikowatches.com/us-en/products/5sports/srpj81', 'c'),
 ('khaki', 'Hamilton Khaki Field Mechanical 38 mm', 'field', 3, 38, 47, 9.5, '50 m', 'Carica manuale, 80 ore',
  [('H69439931', 'nero, NATO'), ('H69439910', 'bianco, tessuto'), ('H69439531', 'nero, pelle')],
  'È sottile, quindi sta basso sul polso. La carica manuale è un piccolo rito quotidiano.',
  'Le anse sono lunghe per un 38 mm: provalo se il tuo polso è sotto i 16,5 cm.', None, 'https://hiconsumption.com/watches/hamilton-khaki-field-mechanical-38mm-watch-review/', 'c'),
 ('murph', 'Hamilton Khaki Field Murph 38 mm', 'field', 3, 38, 44.7, 11.1, '100 m', 'Automatico H-10, 80 ore',
  [('H70405730', 'nero, pelle'), ('H70405130', 'nero, bracciale'), ('H70405710', 'bianco, pelle')],
  'È il modello legato a Interstellar, in misura da polso normale e con 80 ore di carica.',
  'A me non è scattata la scintilla: nel video spiego perché. Provalo prima di comprarlo.', CD + '2026/12/06/hamilton-murph-38mm-non-mi-piaciuto/', 'https://hiconsumption.com/watches/hamilton-khaki-field-murph-38mm-bracelet-review/', 'c'),
 ('promaster37', 'Citizen Promaster Dive 37 mm', 'diver', 2, 36.5, 43, 11.6, '200 m', 'Eco-Drive solare, senza cambio batteria',
  [('EO2020-08E', 'nero'), ('EO2028-06L', 'blu'), ('EO2023-00A', 'oro rosa, quadrante argento')],
  'Un vero subacqueo da 200 metri in formato compatto. Lo prendi dal cassetto e segna l’ora giusta.',
  'Cinturino in poliuretano da 18 mm e vetro minerale: niente zaffiro.', None, 'https://timeandtidewatches.com/?p=151585', 'c'),
 ('skx38', 'Seiko 5 Sports SKX 38 mm', 'diver', 2, 38, 44.2, 12.1, '100 m', 'Automatico 4R36, circa 41 ore',
  [('SRPK29K1', 'nero'), ('SRPK31K1', 'crema, ghiera verde'), ('SRPK33K1', 'verde acqua'), ('SRPK35K1', 'arancio')],
  'L’aspetto dello storico SKX con le proporzioni giuste. Ansa da 20 mm: trovi cinturini ovunque.',
  'Sembra un diver ma non lo è: 100 metri e corona a pressione. Va bene per il mare, non per le immersioni.', None, 'https://fratellowatches.com/hands-on-the-new-38mm-seiko-5-sports-skx-sports-style-a-closer-look-at-the-srpk29-srpk31-srpk33-and-srpk35', 'c'),
 ('ny0040', 'Citizen Promaster NY0040', 'diver', 2, 41.9, 47.3, 12, '200 m', 'Automatico, giorno e data',
  [('NY0040-09EE', 'nero, gomma')],
  'Sulla carta è troppo grande, al polso no: la lunghezza è contenuta e la corona a sinistra non preme sulla mano. È nella mia collezione.',
  'È il più largo della lista. Sotto i 16 cm meglio il Promaster da 37 mm.', CD + '2026/06/14/citizen-ny0040-ho-comprato-finalmente-un-mito/', 'https://benswatchclub.squarespace.com/blog/citizen-promaster-ny0040-review', 'c'),
 ('efk200', 'Casio Edifice EFK-200D', 'giorno', 2, 38, 43.6, 11.9, '100 m', 'Automatico, circa 42 ore',
  [('EFK-200D-2AER', 'blu'), ('EFK-200D-4AER', 'altro colore')],
  'Vetro zaffiro, bracciale in acciaio e fondello a vista. Sul canale l’ho messo tra quelli da comprare.',
  'La precisione dichiarata va da −20 a +40 secondi al giorno.', CD + '2026/11/29/casio-edifice-efk-200d-da-comprare/', 'https://gioiellipaladini.it/products/orologio-automatico-casio-edifice-efk-200d-2aer-blu-acciaio', 'c'),
 ('tsuyosa', 'Citizen Tsuyosa 37 mm', 'giorno', 2, 37, 43, 11.5, '50 m', 'Automatico 8210, circa 42 ore',
  [('NJ0200-50X', 'verde'), ('NJ0200-50M', 'blu scuro'), ('NJ0200-50L', 'altro colore'), ('NJ0200-50Z', 'altro colore')],
  'Bracciale integrato, vetro zaffiro e colori allegri. È il protagonista del video più visto del canale.',
  'Le fonti danno da 41,9 a 46,2 mm da ansa ad ansa, secondo come misurano il bracciale: provalo.', None, 'https://teddybaldassarre.com/blogs/watches/citizen-tsuyosa-review', 'c'),
 ('prx', 'Tissot PRX 35 mm quarzo', 'giorno', 2, 35, 39, 10, '100 m', 'Quarzo svizzero',
  [('T137.210.11.041.00', 'blu scuro'), ('T137.210.11.351.00', 'azzurro')],
  'Linea anni Settanta, vetro zaffiro e bracciale a sgancio rapido. Tra i più comodi sotto i 16 cm.',
  'Sopra i 17 cm può sembrare piccolo. Il bracciale integrato limita la scelta dei cinturini.', None, 'https://fratellowatches.com/tissot-prx-35-hands-on', 'c'),
 ('prxauto', 'Tissot PRX 35 mm Powermatic 80', 'giorno', 3, 35, 39, 10.9, '100 m', 'Automatico, fino a 80 ore',
  [('T137.207.11.041.00', 'blu'), ('T137.207.11.051.00', 'nero'), ('T137.207.11.091.00', 'verde')],
  'Quadrante lavorato e carica che supera il fine settimana.',
  'Costa parecchio più del quarzo. Lunghezza riferita alla cassa della versione al quarzo.', None, 'https://watchesbysjx.com/2023/06/tissot-prx-powermatic-80-35-mm.html', 'c'),
 ('bambino', 'Orient Bambino 38 mm', 'elegante', 2, 38.4, 44, 12.5, '30 m', 'Automatico F6724, circa 40 ore',
  [('RA-AC0M01S', 'bianco, dettagli oro'), ('RA-AC0M04Y', 'beige, lancette blu'), ('RA-AC0M12L', 'blu, nabuk'), ('RA-AC0M11Y', 'rame, bracciale')],
  'Vetro bombato e aria d’altri tempi. È l’automatico elegante da cui partire.',
  'Per un elegante è spesso, e 30 metri significa tenerlo lontano dall’acqua.', None, 'https://orientwatch.co.uk/en_GB/brands/orient/orient-bambino-38mm/p/RA-AC0M11Y', 'c'),
]
CAT = [('giorno', 'Tutti i giorni'), ('field', 'Field e pilota'), ('diver', 'Diver e sportivi'), ('elegante', 'Eleganti'), ('digitale', 'Digitali')]
BUD = {1: 'fino a 50 €', 2: 'circa 150-400 €', 3: 'oltre 400 €'}
f = lambda x: ('%g' % x).replace('.', ',')
e = html.escape

def draw(d, l, shape, wrist=165, big=''):
    a = wrist * .33; r = d / 2; y = l / 2; lw = d * .5
    case = f'<rect x="{-r}" y="{-r}" width="{d}" height="{d}" rx="4" class="k"/>' if shape == 'q' else f'<circle r="{r}" class="k"/><circle r="{r*.8:.1f}" class="q"/><path d="M0 0V{-r*.55:.1f}M0 0H{r*.4:.1f}" class="h"/>'
    if shape == 'q': case += f'<rect x="{-r*.62:.1f}" y="-7" width="{d*.62:.1f}" height="14" rx="1.5" class="q"/><text y="3.6" text-anchor="middle" class="dg">10:08</text>'
    return f'<g><rect x="{-lw/2:.1f}" y="-40" width="{lw:.1f}" height="80" class="s"/><rect x="{-lw/2-2:.1f}" y="{-y}" width="{lw+4:.1f}" height="{l}" rx="3" class="k"/>{case}</g>'

def card(w):
    i, n, c, b, d, l, t, wr, mv, refs, si, no, vid, src, sh = w
    rr = ''.join(f'<li><a href="{e(dp("B0006FL72E") if i == "ny0040" else az(n.split(" ")[0] + " " + r))}" rel="sponsored nofollow noopener" target="_blank"><b>{e(r)}</b> <span>{e(col)}</span></a></li>' for r, col in refs)
    v = f'<a href="{vid}">Guarda il mio video</a> · ' if vid else ''
    badge = '<span class="tag">Provato sul canale</span>' if vid or i in ('tsuyosa', 'skx38') else ''
    return f'''<article class="card" id="{i}" data-c="{c}" data-b="{b}" data-l="{l}">
<svg viewBox="-50 -32 100 64" role="img" aria-label="{e(n)} in scala su un polso"><rect class="arm" x="-50" width="100" y="-27.2" height="54.5"/>{draw(d, l, sh)}</svg>
<div class="in"><h3>{e(n)}</h3><p class="fit" aria-live="polite">Adatto a 16,5 cm</p>{badge}
<dl><div><dt>Diametro</dt><dd>{f(d)} mm</dd></div><div><dt>Ansa-ansa</dt><dd>{f(l)} mm</dd></div><div><dt>Spessore</dt><dd>{f(t)} mm</dd></div><div><dt>Acqua</dt><dd>{wr}</dd></div></dl>
<p class="mv">{e(mv)}. Budget: {BUD[b]}.</p>
<p>{e(si)}</p><p class="no"><b>Il difetto:</b> {e(no)}</p>
<h4>Referenze su Amazon</h4><ul class="refs">{rr}</ul>
<p class="src">{v}<a href="{src}">Fonte delle misure</a></p></div></article>'''

secs = ''.join(f'<section class="grp" data-g="{k}"><h2>{t}</h2><div class="cards">' + ''.join(card(w) for w in W if w[2] == k) + '</div></section>' for k, t in CAT)
rows = ''.join(f'<tr data-l="{w[5]}"><td class="name"><a href="#{w[0]}">{e(w[1])}</a></td><td>{f(w[4])}</td><td>{f(w[5])}</td><td>{f(w[6])}</td></tr>' for w in sorted(W, key=lambda w: w[5]))
chips = '<button type="button" id="c-tutti" data-f="tutti" aria-pressed="true">Tutti</button>' + ''.join(f'<button type="button" id="c-{k}" data-f="{k}" aria-pressed="false">{t}</button>' for k, t in CAT)

page = (QUI / 'modello.html').read_text(encoding='utf-8')
for k, v in dict(SECS=secs, ROWS=rows, CHIPS=chips, H1=draw(36.4, 44.4, 'c'), H2=draw(41.9, 47.3, 'c'), H3=draw(41, 50, 'c'),
                 TROPIC='https://amzn.to/3GAelB9', CAL=e(az('calibro digitale 150 mm')), METRO=e(az('metro da sarta')), BARRE=e(az('kit barrette molla cinturino orologio'))).items():
    page = page.replace('{{' + k + '}}', v)
assert '{{' not in page
(QUI.parent / 'index.html').write_text(page, encoding='utf-8')
print(len(page), len(W), sum(len(w[9]) for w in W))
