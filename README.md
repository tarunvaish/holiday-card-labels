# Holiday card labels

Print address labels for your holiday cards at home, without giving your family's addresses to a card company.

It's one HTML file. Open it in your browser, load a CSV of addresses, and print on a sheet of labels. There is no server, no account and no install. The page makes no network requests, so the addresses you load stay on your computer.

![Sample labels](screenshot.png)

## What you need

- A printer.
- Label sheets. I used these: [Avery 1" x 2-5/8" address labels (18260)](https://www.amazon.com/dp/B00SWPS8UY). They work in laser and inkjet printers. Not an affiliate link.
- A Mac, if you want the script fonts. They come with macOS. On Windows or Linux the page still works but falls back to other fonts.

## 1. Collect addresses

Make a Google Form with these short-answer questions and send it to friends and family:

| Question | Required |
|---|---|
| Name on the envelope | Yes |
| Street address (including apt) | Yes |
| City | Yes |
| State (2-letter code for US and Canada) | Yes |
| ZIP / Postal code | Yes |
| Country (leave blank if USA) | No |

Columns are matched by keyword, so keep the words name, street, city, state, zip or postal, and country in your titles. Form answers are stored by Google. If you don't want that, type the list into a CSV yourself.

Link the form to a Google Sheet, then use **File > Download > Comma Separated Values**. Don't open and re-save the CSV in Excel or Numbers, which can drop the leading zero from ZIP codes like 01810.

## 2. Make the labels

1. Download [`address-labels.html`](address-labels.html) and open it in Chrome.
2. Load your CSV. Try [`sample-addresses.csv`](sample-addresses.csv) first.
3. Pick a label size and a font style.

Long names shrink to fit. "USA" is left off. Other countries print in capitals. If the same address appears twice, the later one is kept and the page tells you which.

## 3. Print

1. Click **Test print** and print one page on plain paper: Letter size, scale 100, headers and footers off, two-sided off.
2. Hold it against a label sheet in front of a window. The outlines should match the labels.
3. Load a label sheet and click **Print** with the same settings.

Printed half a sheet? Set **Skip first N labels** to start where you left off.

I've printed the 30-per-sheet layout. The 10-per-sheet (5163) and 80-per-sheet return-address (5167) layouts use Avery's dimensions, but I haven't printed them, so do the plain-paper test.

## Optional: use Apple Contacts

Export contacts from the Contacts app (**File > Export > Export vCard**), put the names you want in `names.txt`, one per line, then run:

```bash
python3 vcard_to_csv.py ~/Downloads/contacts.vcf names.txt
```

This writes `contacts.csv`, which you can load alongside your form export. To leave someone out, put `N` in the Include column.

## Before you fork or push

Don't commit your address list. The `.gitignore` blocks CSV and vCard files, apart from the made-up sample.

---

Made by [Tarun Vaish](https://tarunvaish.com) with Claude Code.
