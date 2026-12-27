# Guida per polsi piccoli

Una sola pagina: ventidue orologi per polsi piccoli, con referenze, misure, difetti e link affiliati Amazon. Non è un blog.

Dominio: `guidaperpolsipiccoli.it` (registrato su Regery)

## Modificare la guida

- **Modelli e referenze:** la lista `W` in `sorgenti/genera.py`.
- **Testi e grafica:** `sorgenti/modello.html`.
- Poi esegui `python3 sorgenti/genera.py`, che riscrive `index.html`. Non modificare `index.html` a mano.

## Prima di andare online

- [x] Acquistare il dominio
- [ ] Impostare i DNS su Regery e attivare GitHub Pages con HTTPS
- [ ] Aggiungere il dominio ai siti dell'account Affiliazione Amazon
- [ ] Provare i link: quasi tutti aprono una ricerca per referenza

## Foto

Metti una foto tua in `foto/<id>.jpg` (gli id sono in `sorgenti/genera.py`, per esempio `ny0040`) e rilancia `python3 sorgenti/genera.py`: compare da sola nella scheda e sostituisce quella attuale. Le immagini di prodotto fornite da Claudio sono in `prodotto/<id>.jpg`: se ne togli una e rilanci, la scheda torna alla foto precedente o al disegno. Le altre foto sono fotogrammi dei video del canale o immagini libere di Wikimedia Commons, con autore e licenza nella scheda. Per le immagini di prodotto serve il permesso di chi ne ha i diritti; quelle di Amazon non sono ammesse dal programma di affiliazione.
