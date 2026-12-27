import html, math, urllib.parse as U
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
  [('H69439131', 'nero, bracciale'), ('H69439931', 'nero, NATO'), ('H69439910', 'bianco, tessuto'), ('H69439531', 'nero, pelle')],
  'È sottile, quindi sta basso sul polso. La carica manuale è un piccolo rito quotidiano.',
  'Le anse sono lunghe per un 38 mm: provalo se il tuo polso è sotto i 16,5 cm.', None, 'https://hiconsumption.com/watches/hamilton-khaki-field-mechanical-38mm-watch-review/', 'c'),
 ('murph', 'Hamilton Khaki Field Murph 38 mm', 'field', 3, 38, 44.7, 11.1, '100 m', 'Automatico H-10, 80 ore',
  [('H70405130', 'nero, bracciale'), ('H70405730', 'nero, pelle'), ('H70405710', 'bianco, pelle')],
  'È il modello legato a Interstellar, in misura da polso normale e con 80 ore di carica.',
  'A me non è scattata la scintilla: nel video spiego perché. Provalo prima di comprarlo.', CD + '2026/12/06/hamilton-murph-38mm-non-mi-piaciuto/', 'https://hiconsumption.com/watches/hamilton-khaki-field-murph-38mm-bracelet-review/', 'c'),
 ('cmk100', 'Casio CMK-100 38 mm', 'field', 2, 38, 44.7, 11.4, '100 m', 'Automatico giapponese a 21 rubini, circa 42 ore',
  [('CMK-100TD-1AER', 'nero, bracciale in titanio'), ('CMK-100TC-1A', 'nero, tessuto'), ('CMK-100TL-1A', 'nero, pelle')],
  'Cassa in titanio, vetro zaffiro e corona a vite. Con il bracciale, anche lui in titanio, pesa 98 grammi in tutto.',
  'Con 11,4 mm di spessore su 38 di diametro sembra un po’ alto. La precisione dichiarata va da −20 a +40 secondi al giorno.', None, 'https://www.casio.com/europe/watches/casio/product.CMK-100TD-1A/', 'c'),
 ('promaster37', 'Citizen Promaster Dive 37 mm', 'diver', 2, 36.5, 43, 11.6, '200 m', 'Eco-Drive solare, senza cambio batteria',
  [('EO2020-08E', 'nero'), ('EO2028-06L', 'blu'), ('EO2023-00A', 'oro rosa, quadrante argento')],
  'Un vero subacqueo da 200 metri in formato compatto. Lo prendi dal cassetto e segna l’ora giusta.',
  'Cinturino in poliuretano da 18 mm e vetro minerale: niente zaffiro.', None, 'https://timeandtidewatches.com/?p=151585', 'c'),
 ('skx38', 'Seiko 5 Sports SKX 38 mm', 'diver', 2, 38, 44.2, 12.1, '100 m', 'Automatico 4R36, circa 41 ore',
  [('SRPK29K1', 'nero'), ('SRPK31K1', 'crema, ghiera verde'), ('SRPK33K1', 'verde acqua'), ('SRPK35K1', 'arancio')],
  'L’aspetto dello storico SKX con le proporzioni giuste. Ansa da 20 mm: trovi cinturini ovunque.',
  'Sembra un diver ma non lo è: 100 metri e corona a pressione. Va bene per il mare, non per le immersioni.', CD + '2026/03/08/seiko-5-38mm-srpk29k1-il-piccolo-diver-dimenticato-da-molti/', 'https://fratellowatches.com/hands-on-the-new-38mm-seiko-5-sports-skx-sports-style-a-closer-look-at-the-srpk29-srpk31-srpk33-and-srpk35', 'c'),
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
  'Le fonti danno da 41,9 a 46,2 mm da ansa ad ansa, secondo come misurano il bracciale: provalo.', CD + '2025/04/27/citizen-tsuyosa-37mm-la-misura-perfetta-per-me-si/', 'https://teddybaldassarre.com/blogs/watches/citizen-tsuyosa-review', 'c'),
 ('prx', 'Tissot PRX 35 mm quarzo', 'giorno', 2, 35, 39, 10, '100 m', 'Quarzo svizzero',
  [('T137.210.11.041.00', 'blu scuro'), ('T137.210.11.351.00', 'azzurro')],
  'Linea anni Settanta, vetro zaffiro e bracciale a sgancio rapido. Tra i più comodi sotto i 16 cm.',
  'Sopra i 17 cm può sembrare piccolo. Il bracciale integrato limita la scelta dei cinturini.', None, 'https://fratellowatches.com/tissot-prx-35-hands-on', 'c'),
 ('prxauto', 'Tissot PRX 35 mm Powermatic 80', 'giorno', 3, 35, 39, 10.9, '100 m', 'Automatico, fino a 80 ore',
  [('T137.207.11.041.00', 'blu'), ('T137.207.11.051.00', 'nero'), ('T137.207.11.091.00', 'verde')],
  'Quadrante lavorato e carica che supera il fine settimana.',
  'Costa parecchio più del quarzo. Lunghezza riferita alla cassa della versione al quarzo.', None, 'https://watchesbysjx.com/2023/06/tissot-prx-powermatic-80-35-mm.html', 'c'),
 ('bambino', 'Orient Bambino 38 mm', 'elegante', 2, 38.4, 44, 12.5, '30 m', 'Automatico F6724, circa 40 ore',
  [('RA-AC0M04Y', 'beige, lancette blu'), ('RA-AC0M01S', 'bianco, dettagli oro'), ('RA-AC0M12L', 'blu, nabuk'), ('RA-AC0M11Y', 'rame, bracciale')],
  'Vetro bombato e aria d’altri tempi. È l’automatico elegante da cui partire.',
  'Per un elegante è spesso, e 30 metri significa tenerlo lontano dall’acqua.', None, 'https://orientwatch.co.uk/en_GB/brands/orient/orient-bambino-38mm/p/RA-AC0M11Y', 'c'),
 ('garrison', 'Citizen Garrison 37 mm', 'field', 2, 37, 42.5, 9.5, '100 m', 'Eco-Drive solare, giorno e data',
  [('BM8180-03E', 'nero, nylon verde')],
  'Corto da ansa ad ansa, sottile, leggibile e senza batteria da cambiare. È il più facile da consigliare a chi parte da zero.',
  'Vetro minerale, e il cinturino di serie è la parte più debole.', None, 'https://longislandwatch.com/products/citizen-eco-drive-garrison-watch-with-black-dial-and-green-strap-bm8180-03e', 'c'),
 ('laco39', 'Laco Basic 39 mm', 'field', 2, 39, 46.5, 11.6, '50 m', 'Automatico Laco su base Miyota',
  [('861988', 'Augsburg, nero, tipo A'), ('861990', 'Aachen, nero, tipo B'), ('862162', 'Aachen, grigio')],
  'Il classico orologio da pilota tedesco, con vetro zaffiro. Quasi tutto quadrante, quindi si legge al volo.',
  'Il quadrante così aperto lo fa sembrare più grande dei suoi 39 mm.', None, 'https://www.laco.de/en/watches/pilot-watches-basic/aachen-39/861990', 'c'),
 ('gmas2100', 'Casio G-Shock GMA-S2100', 'digitale', 2, 42.9, 46.2, 11.2, '200 m', 'Quarzo, circa 3 anni di batteria',
  [('GMA-S2100BA-2A1', 'blu navy'), ('GMA-S2100-1A', 'nero'), ('GMA-S2100-4A', 'altro colore'), ('GMA-S2100-7A', 'bianco')],
  'La versione ridotta del G-Shock ottagonale. Pesa 41 grammi e regge acqua e colpi.',
  'La cassa resta larga: sotto i 16 cm si nota.', None, 'https://www.g-central.com/specs/g-shock-gma-s2100/', 'c'),
 ('a168', 'Casio A168', 'digitale', 1, 36.3, 38.6, 9.6, 'solo schizzi', 'Quarzo, circa 7 anni di batteria',
  [('A168WA-1YES', 'argento'), ('A168WA-3AYES', 'verde')],
  'Più elegante dell’F-91W, con bracciale in acciaio regolabile senza attrezzi e quadrante che si illumina.',
  'La cassa è in resina cromata e il bracciale leggero può pizzicare i peli.', None, 'https://bdgastore.com/products/a168wa-1q', 'q'),
 ('mako40', 'Orient Mako 40', 'diver', 2, 39.9, 46.5, 12.8, '200 m', 'Automatico F6722, circa 40 ore',
  [('RA-AC0Q02L', 'blu'), ('RA-AC0Q01B', 'nero'), ('RA-AC0Q03S', 'altro colore'), ('RA-AC0Q05P', 'albicocca, pelle')],
  'Zaffiro, corona a vite e 200 metri veri: molta sostanza per la cifra.',
  'È il diver più spesso della lista, e su 16,5 cm è al limite.', None, 'https://orientwatch.co.uk/en_GB/brands/orient/orient-mako-40/p/RA-AC0Q02L', 'c'),
 ('wd1980', 'Watchdives WD1980 39 mm', 'diver', 2, 39, 45.5, 9.6, '100 m', 'Quarzo Seiko VH31, lancetta dei secondi quasi fluida',
  [('WD1980 V3', 'nero, senza data'), ('WD1980 Day-Date', 'nero, giorno e data')],
  'Stile militare da Royal Navy, vetro zaffiro e corona a vite. Con 9,6 mm è il diver più sottile della lista, e l’ansa da 20 mm accetta quasi ogni NATO.',
  'Riprende da vicino il CWC della marina britannica: non è un disegno originale. Controlla che sia la V3, perché le versioni precedenti hanno misure diverse.', None, 'https://watchdives.com/products/watchdives-wd1980-military-watch', 'c'),
 ('snxs', 'Seiko 5 Sports SNXS 37 mm', 'giorno', 2, 37.4, 44.7, 12.5, '100 m', 'Automatico 4R36, circa 41 ore',
  [('SRPK89K1', 'nero'), ('SRPK87K1', 'blu'), ('SRPK91K1', 'avorio')],
  'Il piccolo Seiko di tutti i giorni in versione aggiornata: giorno, data e corona nascosta a ore 4.',
  'Vetro Hardlex, non zaffiro, e 12,5 mm di spessore si sentono.', None, 'https://monochrome-watches.com/introducing-new-improved-seiko-5-sports-snxs-series-srpk87-srpk89-srpk91-specs-price', 'c'),
 ('maxbill', 'Junghans Max Bill 34 mm', 'elegante', 3, 34, 37.4, 10, '50 m', 'Automatico J800.1, circa 38 ore',
  [('027/4107.02', 'argento, data'), ('027/3700.02', 'carica manuale'), ('027/3701.02', 'manuale, numeri')],
  'Il più corto degli eleganti. Quadrante pulito e bordo sottilissimo: sembra più grande di 34 mm.',
  'Costa molto per un orologio così semplice. La lunghezza è quella della versione a carica manuale, sempre da 34 mm.', None, 'https://www.montredo.com/products/junghans-max-bill-automatic-silver-34mm-6-35127', 'c'),
 ('marlin', 'Timex Marlin 34 mm', 'elegante', 2, 34, 41, 10, '30 m', 'Carica manuale',
  [('TW2R47900', 'argento, pelle nera'), ('TW2W93300', 'marrone, pelle')],
  'Riedizione di un Timex degli anni Sessanta: il modo più accessibile per avere un elegante a carica manuale.',
  'Vetro acrilico, che si graffia. La lunghezza è quella dichiarata per la versione al quarzo da 34 mm.', None, 'https://the-gadgeteer.com/2026/10/11/timex-marlin-quartz-34mm-stainless-steel-bracelet-watch/', 'c'),
 ('cocktail', 'Seiko Presage Cocktail Time 38,5 mm', 'elegante', 2, 38.5, 45.4, 11.8, '50 m', 'Automatico 4R35, circa 41 ore',
  [('SRPE45J1', 'verde'), ('SRPE43J1', 'blu'), ('SRPE41J1', 'altro colore')],
  'Il quadrante è il motivo per comprarlo: cambia con la luce. In questa misura è più adatto a noi del 40,5 mm.',
  'Vetro Hardlex, e il quadrante lucido è meno leggibile al sole.', CD + '2025/06/29/seiko-srpe45j1-come-cambia-con-un-nuovo-cinturino-piu-versatile-e-ancora-piu-ico/', 'https://www.seikowatches.com/us-en/products/presage/srpe41j1', 'c'),
]
CAT = [('giorno', 'Tutti i giorni'), ('field', 'Field e pilota'), ('diver', 'Diver e sportivi'), ('elegante', 'Eleganti'), ('digitale', 'Digitali')]
BUD = {1: 'fino a 50 €', 2: 'circa 100-400 €', 3: 'oltre 400 €'}
f = lambda x: ('%g' % x).replace('.', ',')
e = html.escape

# disegno generico per categoria: quadrante, cinturino, tipo. Non riproduce marchi né dettagli del modello.
NERO, BLU, ARG, CREMA = '#1d2629', '#1f4468', '#dfe3e2', '#f2ead6'
ACC, PELLE, NATO, GOMMA = '#aab4b7', '#7a4a2b', '#59634a', '#2b3437'
LOOK = {'f91w': ('', GOMMA, 'q'), 'a168': ('', ACC, 'q'), 'gmas2100': ('#36425f', GOMMA, 'otto'),
 'srpj81': (NERO, ACC, 'field'), 'khaki': (NERO, ACC, 'field'), 'murph': (NERO, ACC, 'field'), 'cmk100': (NERO, ACC, 'field'), 'garrison': (NERO, NATO, 'field'), 'laco39': (NERO, PELLE, 'field'),
 'promaster37': (NERO, GOMMA, 'diver'), 'skx38': (NERO, ACC, 'diver'), 'ny0040': (NERO, GOMMA, 'diver'), 'mako40': (BLU, ACC, 'diver'), 'wd1980': (NERO, NERO, 'diver'),
 'efk200': (BLU, ACC, 'giorno'), 'tsuyosa': ('#2c6b4f', ACC, 'giorno'), 'prx': (BLU, ACC, 'giorno'), 'prxauto': (BLU, ACC, 'giorno'), 'snxs': (NERO, ACC, 'giorno'),
 'bambino': (CREMA, PELLE, 'elegante'), 'maxbill': (ARG, PELLE, 'elegante'), 'marlin': (ARG, GOMMA, 'elegante'), 'cocktail': ('#1f5a44', PELLE, 'elegante')}

def draw(d, l, look):
    q, s, k = look; r = d / 2; y = l / 2; lw = d * .5; B = '#26363b'; o = []
    P = lambda R, g: (R * math.sin(math.radians(g)), -R * math.cos(math.radians(g)))
    seg = lambda r1, r2, g, w, c: '<path d="M%.1f %.1fL%.1f %.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (*P(r1, g), *P(r2, g), c, w)
    o.append(f'<rect x="{-lw/2:.1f}" y="-40" width="{lw:.1f}" height="80" fill="{s}"/>')
    if s == ACC:
        o.append('<path d="' + ''.join(f'M{-lw/2:.1f} {t}h{lw:.1f}M{-lw/2:.1f} {-t}h{lw:.1f}' for t in range(int(y) + 1, 40, 4)) + f'M{-lw/6:.1f} -40V40M{lw/6:.1f} -40V40" stroke="#7d888b" stroke-width=".7"/>')
    elif s != GOMMA: o.append(f'<path d="M{-lw/2+1.4:.1f} -40V40M{lw/2-1.4:.1f} -40V40" stroke="#fff" stroke-opacity=".45" stroke-width=".5" stroke-dasharray="1.6 1.2"/>')
    cassa = B if s == GOMMA and k in ('q', 'otto') else '#c6ced0'
    if k == 'q':
        o.append(f'<rect x="{-r:.1f}" y="{-y:.1f}" width="{d}" height="{l}" rx="5" fill="{cassa}" stroke="{B}" stroke-width=".8"/><rect x="{-r*.76:.1f}" y="{-y*.62:.1f}" width="{d*.76:.1f}" height="{l*.62:.1f}" rx="2" fill="{B}"/><rect x="{-r*.64:.1f}" y="-6.5" width="{d*.64:.1f}" height="13" rx="1" fill="#b9c4ad"/><text y="3.6" text-anchor="middle" class="dg">10:08</text>')
        return '<g>' + ''.join(o) + '</g>'
    o.append(f'<path d="M{-lw/2-2.4:.1f} {-y:.1f}h2.6L{-lw/2+1:.1f} 0L{-lw/2+.2:.1f} {y:.1f}h-2.6zM{lw/2+2.4:.1f} {-y:.1f}h-2.6L{lw/2-1:.1f} 0L{lw/2-.2:.1f} {y:.1f}h2.6z" fill="{cassa}" stroke="{B}" stroke-width=".7"/>')
    o.append(f'<rect x="{r-.6:.1f}" y="-2" width="2.6" height="4" rx=".8" fill="{cassa}" stroke="{B}" stroke-width=".6"/>')
    chiaro = q in (ARG, CREMA); c = B if chiaro else '#f5f3ea'; R = r * .86
    if k == 'otto':
        o.append('<path d="M' + 'L'.join('%.1f %.1f' % P(r * 1.05, 22.5 + 45 * i) for i in range(8)) + f'Z" fill="{cassa}" stroke="#56656a" stroke-width=".8"/>'); R = r * .74
    else: o.append(f'<circle r="{r:.1f}" fill="{cassa}" stroke="{B}" stroke-width=".8"/>')
    if k == 'diver':
        o.append(f'<circle r="{r*.96:.1f}" fill="{q}"/>' + ''.join(seg(r * .84, r * .91, g, .8, '#f5f3ea') for g in range(30, 360, 30)) + '<circle cy="%.1f" r="1.3" fill="#f5f3ea"/>' % (-r * .87)); R = r * .76
        o.append(f'<circle r="{R:.1f}" fill="{q}" stroke="#c6ced0" stroke-width=".7"/>')
    else: o.append(f'<circle r="{R:.1f}" fill="{q}"/>')
    if k == 'field':
        o += [f'<text x="{P(R*.76, g)[0]:.1f}" y="{P(R*.76, g)[1]+1.7:.1f}" text-anchor="middle" font-size="4.6" font-weight="700" font-family="Barlow" fill="{c}">{g//30 or 12}</text>' for g in range(0, 360, 30)]
    elif k == 'diver': o += ['<circle cx="%.1f" cy="%.1f" r="1.15" fill="%s"/>' % (*P(R * .82, g), c) for g in range(0, 360, 30)]
    else: o += [seg(R * (.78 if k == 'elegante' else .74), R * .9, g, .55 if k == 'elegante' else 1.2, c) for g in range(0, 360, 30)]
    w = 1 if k == 'elegante' else 1.7
    o += [seg(0, R * .5, 304, w + .3, c), seg(0, R * .74, 48, w, c), seg(-R * .18, R * .78, 200, .4, '#e07a3a' if not chiaro else '#c74a06'), f'<circle r="1.1" fill="{c}"/>']
    return '<g>' + ''.join(o) + '</g>'

# Foto usabili: fotogrammi dei video del canale (video, fotogramma, centro x, centro y, larghezza del ritaglio)
VIDEO = {'efk200': ('H7iKItlIQ10', 2, .607, .403, .30), 'murph': ('5HBz2CdSRS4', 2, .4375, .557, .41), 'srpj81': ('NVi0ttrIBRU', 2, .733, .566, .28),
 'tsuyosa': ('trhWdbosSKc', 2, .457, .489, .32), 'skx38': ('o4CxQjrjbLg', 2, .556, .455, .28), 'cocktail': ('ZnR7tZ-oEwU', 2, .483, .472, .28)}
# e immagini con licenza libera da Wikimedia Commons (cartella, nome del file, autore, licenza)
BYSA = ('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/deed.it')
COMMONS = {'f91w': ('9/93', 'Casio_F-91W_watch_(2023)_(front_closeup_-_time)_(minor_retouch).jpg', 'Multicherry', BYSA),
 'ny0040': ('c/ce', 'Citizen_Promaster_Automatic_NY0040-09EE_Diver_200_m.jpg', 'Pittigrilli', BYSA),
 'khaki': ('4/4a', 'Hamilton_Khaki_Field_Mechanical_39.jpg', 'Giordano Tonelli', BYSA),
 'prxauto': ('3/39', 'Tissot_PRX_35mm.jpg', 'Soulreaper', BYSA),
 'gmas2100': ('9/99', 'Casio_G-Shock_s-2100-5611.jpg', 'StealthREL', BYSA),
 'maxbill': ('a/a9', 'Junghans_Max_Bill_Uhr.jpg', 'Uhrenfabrik Junghans', ('CC0', 'https://creativecommons.org/publicdomain/zero/1.0/deed.it'))}
INTERE = ('gmas2100', 'maxbill')  # file piccoli: niente miniatura da 960 px

def foto(i, n):
    """Restituisce (immagine, credito). Una foto propria in foto/<id>.jpg ha la precedenza."""
    base = f'alt="{e(n)}" loading="lazy" decoding="async" referrerpolicy="no-referrer"'
    if (QUI.parent / 'foto' / f'{i}.jpg').exists(): return f'<img src="foto/{i}.jpg" {base}>', 'Foto mia'
    if (QUI.parent / 'prodotto' / f'{i}.jpg').exists(): return f'<img src="prodotto/{i}.jpg" {base}>', f'Immagine di prodotto: {e(n.split(" ")[0])}'
    if i in VIDEO:
        v, k, x, y, f_ = VIDEO[i]; z = 100 / f_
        return f'<img class="rit" src="https://i.ytimg.com/vi/{v}/maxres{k}.jpg" {base} style="width:{z:.1f}%;left:{50 - x * z:.1f}%;top:{50 - y * z * .5625:.1f}%">', f'Foto dal <a href="https://www.youtube.com/watch?v={v}">mio video</a>'
    if i in COMMONS:
        d, nome, chi, (lic, url) = COMMONS[i]; q = U.quote(nome, safe='')
        src = f'https://upload.wikimedia.org/wikipedia/commons/{d}/{q}' if i in INTERE else f'https://upload.wikimedia.org/wikipedia/commons/thumb/{d}/{q}/960px-{q}'
        return f'<img src="{src}" {base}>', f'<a href="https://commons.wikimedia.org/wiki/File:{q}">Foto</a> di {e(chi)}, <a href="{url}">{lic}</a>, ritagliata'
    return '', ''

# referenze con la pagina prodotto Amazon nota: le altre aprono una ricerca
ASIN = {'NY0040-09EE': 'B0006FL72E', 'CMK-100TD-1AER': 'B0HR5SDWFM'}

def link(i, n, r):
    return e(dp(ASIN[r]) if r in ASIN else az(n.split(' ')[0] + ' ' + r))

def card(w):
    i, n, c, b, d, l, t, wr, mv, refs, si, no, vid, src, sh = w
    rr = ''.join(f'<li><a href="{link(i, n, r)}" rel="sponsored nofollow noopener" target="_blank"><b>{e(r)}</b> <span>{e(col)}</span></a></li>' for r, col in refs)
    v = f'<a href="{vid}">Guarda il mio video</a> · ' if vid else ''
    img, credito = foto(i, n)
    svg = f'<svg viewBox="{"-24 -32 48 64" if img else "-50 -32 100 64"}" {"preserveAspectRatio=\'xMidYMid slice\' " if img else ""}role="img" aria-label="Disegno in scala di un orologio con le misure del {e(n)}, su un polso"><rect class="arm" x="-50" width="100" y="-27.2" height="54.5"/>{draw(d, l, LOOK[i])}</svg>'
    testa = f'<div class="testa"><div class="ft">{img}</div>{svg}</div>' if img else svg
    credito = f'<br>{credito}' if credito else ''
    badge = '<span class="tag">Provato sul canale</span>' if vid or i in ('tsuyosa', 'skx38') else ''
    return f'''<article class="card" id="{i}" data-c="{c}" data-b="{b}" data-l="{l}">
{testa}
<div class="in"><h3>{e(n)}</h3><p class="fit" aria-live="polite">Adatto a 16,5 cm</p>{badge}
<dl><div><dt>Diametro</dt><dd>{f(d)} mm</dd></div><div><dt>Ansa-ansa</dt><dd>{f(l)} mm</dd></div><div><dt>Spessore</dt><dd>{f(t)} mm</dd></div><div><dt>Acqua</dt><dd>{wr}</dd></div></dl>
<p class="mv">{e(mv)}. Budget: {BUD[b]}.</p>
<p>{e(si)}</p><p class="no"><b>Il difetto:</b> {e(no)}</p>
<a class="vedi" href="{link(i, n, refs[0][0])}" rel="sponsored nofollow noopener" target="_blank">Foto e prezzo su Amazon</a>
<h4>Referenze</h4><ul class="refs">{rr}</ul>
<p class="src">{v}<a href="{src}">Fonte delle misure</a>{credito}</p></div></article>'''

secs = ''.join(f'<section class="grp" data-g="{k}"><h2>{t}</h2><div class="cards">' + ''.join(card(w) for w in W if w[2] == k) + '</div></section>' for k, t in CAT)
rows = ''.join(f'<tr data-l="{w[5]}"><td class="name"><a href="#{w[0]}">{e(w[1])}</a></td><td>{f(w[4])}</td><td>{f(w[5])}</td><td>{f(w[6])}</td></tr>' for w in sorted(W, key=lambda w: w[5]))
chips = '<button type="button" id="c-tutti" data-f="tutti" aria-pressed="true">Tutti</button>' + ''.join(f'<button type="button" id="c-{k}" data-f="{k}" aria-pressed="false">{t}</button>' for k, t in CAT)

page = (QUI / 'modello.html').read_text(encoding='utf-8')
for k, v in dict(SECS=secs, ROWS=rows, CHIPS=chips, H1=draw(36.4, 44.4, LOOK['srpj81']), H2=draw(41.9, 47.3, LOOK['ny0040']), H3=draw(41, 50, (NERO, ACC, 'diver')),
                 TROPIC='https://amzn.to/3GAelB9', CAL=e(az('calibro digitale 150 mm')), METRO=e(az('metro da sarta')), BARRE=e(az('kit barrette molla cinturino orologio'))).items():
    page = page.replace('{{' + k + '}}', v)
assert len(W) == 23, 'aggiorna il numero dei modelli nei testi'
assert '{{' not in page
(QUI.parent / 'index.html').write_text(page, encoding='utf-8')
print(len(page), len(W), sum(len(w[9]) for w in W))
