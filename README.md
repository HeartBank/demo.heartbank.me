# demo.heartbank.me

Drawings of the page that will greet people at heartbank.me: on a phone and on a computer, in English and Khmer, by day and by night. Nothing here is the real site, and nothing can be bought or used.

**Front door:** <https://demo.heartbank.me/> · **The wall** (every screen at once): <https://demo.heartbank.me/wall.html>

## Rebuild

```sh
npm install                       # the encoder the sample code is drawn with
python3 build-boards.py           # the boards, board.css and canvas.json; measures each board and prints layout faults
python3 build-icons.py && python3 build-og.py && sh stamp.sh    # icons, manifest, preview cards
python3 build-index.py && python3 build-wall.py                 # the front door and the wall, from canvas.json
node scripts/check-brand.mjs      # the vendored brand layer still matches brand.lock
node shot.mjs <folder>            # a picture of every board
```

Never hand-edit a generated file (the boards, `index.html`, `wall.html`, `board.css`, `canvas.json`). Words live in `words.py`, drawings in `art.py`, styles in `board.base.css`.

The people are made up. The code on the drawn sticker is a sample that opens nothing. The Khmer is our draft until a native reader approves it, and the Khmer page says so. Once the real page is live, the live page is the record and these drawings are dated.
