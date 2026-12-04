# Branded A4 Print Specification

All HTML output must be self-contained (no external requests) and print-ready.

## Brand tokens (from `config/defaults.json`)

| Token | Value | Use |
|---|---|---|
| `--sm-green` | `#90C641` | Masthead top rule, chapter pills, accents |
| `--sm-teal` | `#0AA5A5` | Headings, table headers, rules |
| `--ink` | `#16232E` | Body text |
| `--ink-soft` | `#4A5B68` | Secondary text |
| `--line` | `#D9E3E8` | Table borders |
| `--wash` | `#F4F8F9` | Alternating table rows, code background |
| `--warn-*` | amber family | `待确认` callouts |

## Page contract

```css
@page { size: A4; margin: 14mm 12mm 16mm; }
```

- `html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }` — required so brand colors survive print.
- `@media print`: zero sheet margins/shadow, smaller font sizes, keep the same color tokens.
- Masthead: 6px green top border, brandline (`SOUTHERN MACHINERY · SMART EMS FACTORY PARTNER`), kicker, H1, 72px green rule.
- Footer: teal top rule, copyright left, `info@smthelp.com` right.

## Pagination rules

| Element | Rule | Why |
|---|---|---|
| `thead` | `display: table-header-group` | Repeat header on each printed page |
| `tr` | `page-break-inside: avoid` | Keep a parameter row intact |
| `h2`, `h3` | `page-break-after: avoid` | Keep heading with following content |
| `blockquote` | `page-break-inside: avoid` | Keep risk callout together |
| `.chapter` | `page-break-before: always` | One language per new page in combined edition |
| `table` | `page-break-inside: auto` | Allow long tables to flow |

## Title de-duplication

The masthead renders the document title. The first `#` heading in the Markdown body must be hidden with:

```css
.content > h1:first-of-type { display: none; }
```

In the combined edition, each chapter renders its own title via `.doc-title`, and the raw H1 is stripped before conversion.

## Combined edition structure

```
Cover (masthead + language table + authority note)
→ Chapter 1: CN   (page break before)
→ Chapter 2: EN   (page break before)
→ Chapter 3: JP   (page break before)
→ Footer
```

One browser print → one PDF containing all three languages.

## Verification checklist

- [ ] `doctype` present, `</html>` closes
- [ ] brand colors present in CSS
- [ ] `@page` present
- [ ] table count matches Markdown table count
- [ ] H1 rule present
- [ ] no `http://` or `https://` resource fetches in HTML
- [ ] chapter count equals language count in combined edition
