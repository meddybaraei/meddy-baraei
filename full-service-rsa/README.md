# Full Service RSA Training Book

The new-hire training book for the Full Service RSA pilot at the United showroom. One RSA handles each Guest from A to Z: sales, order entry, payment, delivery scheduling, pickups and after-sale care.

**The finished book is `Full-Service-RSA-Training-Book.pdf`.** Everything else in this folder is the source used to build it.

## How the book is organized

```
full-service-rsa/
├── book.json            ← table of contents: parts, chapters, order, version, revision log
├── chapters/            ← one HTML file per chapter (this is where you write)
├── images/              ← screenshots and photos, one folder per source guide
│   ├── england/         ← England Custom Order – Legacy Guide (Mini Invoice, custom orders)
│   ├── pos/             ← Scheduling at POS Training Guide
│   ├── opsman/          ← Retail Operations Manual (Scan Central, pickups, labels, safety)
│   ├── office/          ← Retail Office Standards & Compliance Guide
│   ├── protectall/      ← ProtectAll sales sheets, CoolTech pillows, sleep fact sheet
│   ├── terms/           ← United Sales Terms & Rules (back of invoice)
│   └── warehouse/       ← Retail Warehouse Standards Guide
├── styles/book.css      ← the look of the book (colors, cards, tables, figures)
├── templates/chapter-template.html   ← copy this to start a new chapter
├── build.js             ← assembles everything into book.html and the PDF
├── book.html            ← GENERATED, do not edit
└── Full-Service-RSA-Training-Book.pdf  ← GENERATED, the book
```

The build adds the chapter number, header and contents page (with page numbers), the part divider pages, the footer and the revision log automatically. A chapter file only holds its own content.

## Rebuild the book

```bash
node build.js
```

This takes a few seconds. It needs Node with Playwright, plus `pdftotext`/`pdfinfo` (poppler) to put page numbers in the contents. Run `node build.js --html` to write `book.html` only and preview it in a browser.

## Add a new chapter

1. Copy `templates/chapter-template.html` to `chapters/`, named by its number, e.g. `chapters/4-08-special-orders.html`.
2. Write the content. The template shows every component.
3. Add one line to the right part in `book.json`:
   ```json
   { "id": "4.8", "title": "Special orders (other vendors)", "label": "After the sale", "file": "chapters/4-08-special-orders.html" }
   ```
   Add `"status": "planned"` to show a **Coming soon** badge while it's still a draft.
4. Add a line at the top of `"revisions"` in `book.json` saying what changed, and bump `"version"`.
5. Run `node build.js`.

Chapter numbers come from `book.json`, so you can reorder or renumber chapters there without touching the chapter files.

## Add more detail to an existing chapter

Open its file in `chapters/` and add to it. Each chapter can run as many pages as it needs, and pages break on their own.

## Add a new part

Add another object to `"parts"` in `book.json` with `num`, `title`, `intro`, `bullets` and `chapters`. Its divider page and contents entries are created automatically.

## Add screenshots or photos

1. Save the image (JPG or PNG, about 1400 px wide is plenty) into a folder under `images/`. Create a new folder for a new source guide.
2. Put it in a chapter:
   ```html
   <figure class="shot md"><img src="images/pos/14-delivery-calendar.jpg" alt=""><figcaption>What it shows.</figcaption></figure>
   ```
   - Size: no class = full width, `md` = medium, `sm` = small, `xs` = extra small.
   - `ok` gives a green border ("do this"), `no` a red border ("don't do this").
   - Side by side: wrap figures in `<div class="shots"> … </div>` (2 across) or `<div class="shots three"> … </div>` (3 across).
   - Inside a step, put the `<figure>` inside the `<li>` right after the text.
3. Add a source line under the screenshots: `<p class="src">Screenshots: name of the guide.</p>`

## Components you can use

| What | HTML |
|---|---|
| Intro paragraph | `<p class="lede">…</p>` |
| Section heading | `<h2>…</h2>`, smaller `<h3>…</h3>` |
| Numbered steps (navy circles) | `<ol class="steps"><li>…</li></ol>` |
| Checkbox list | `<ul class="checks">` · tick list `<ul class="ticks">` · cross list `<ul class="xs">` |
| Policy box ("THE RULE") | `<div class="rule">…</div>` |
| Warning box ("WATCH OUT") | `<div class="rule warn">…</div>` |
| Open-question box | `<div class="confirm">…</div>` |
| Script / what to say | `<div class="script"><b>Label</b>"What you say."</div>` |
| Cards in a grid | `<div class="grid2">` / `grid3` / `grid4` containing `<div class="card">` (also `card sand`, `card sage`, `card navy`) |
| Big number tile | `<div class="card stat"><div class="big">10</div><div class="lbl">Label</div></div>` |
| Table | plain `<table><tr><th>…</th></tr><tr><td>…</td></tr></table>` |
| Activity with sign-off | see the bottom of `templates/chapter-template.html` |
| Writing lines | `<div class="lines"><div></div><div></div></div>` |
| Small tags | `<span class="tag clay">Activity</span>`, `tag navy`, `tag` |

## Open items being tracked in the book

Search the chapters for `class="confirm"` to find every detail still to be confirmed for the pilot, and add `"status": "planned"` in `book.json` to any chapter waiting on source material. Biggest gaps right now:

- A step-by-step Legacy guide for adding **regular stock SKUs and protection** on the draft invoice (3.2 is written from the screens in the custom-order and POS guides).
- Who processes cancellations and refunds at United (4.6), and how ProtectAll calls are logged on the invoice (4.7).

## Who to credit

The cover and every page footer read "Put together by …" using `"author"` in `book.json`.
