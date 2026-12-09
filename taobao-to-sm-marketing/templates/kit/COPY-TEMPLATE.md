# Copy pack template -> out/copy/{SLUG}-Marketing-Copy-EN.txt
Plain text, English. Line 1 = title, lines 2-3 = subtitle; sections framed by "=====" lines (render_copy_pdf.py reads this).
Every number comes from facts.md / models.py; conflicts say "[to be confirmed]". No prices, lead times, warranty, stock,
certifications or saving percentages. The PPT, landing page, videos and posters reuse these exact sentences
(make_posters.py fails on poster text that is not in this file).

1. PRODUCT TITLES - main title; short titles per model; variant titles per SKU; SEO title <= 70 chars
2. SHORT PITCH - Tagline (<= 8 words) / Headline (with the key number) / Subhead / One-paragraph answer (60-80 words, quotable)
3. FAB BULLETS - 6-8 x Feature -> Advantage -> Benefit
4. WHICH ONE? - comparison table when there are several models
5. SPECIFICATION TABLES - one per model, values with "[to be confirmed]" where sources disagree
6. CUSTOM VERSIONS - other shops' different products = made to order, no price, code proposals "[code to be confirmed]"
7. APPLICATIONS
8. FAQ - 8-12 Q/A; price / delivery -> "quoted per order"
9. LINKEDIN POST - 120-200 words, 3-6 hashtags
10. EDM PARAGRAPH - subject, preheader, 80-120 words
11. WHATSAPP BLURB - <= 60 words, one number + one question
12. SEO KEYWORDS - primary / secondary / long tail / meta description (<= 155 chars)
13. CONTACT - www.smthelp.com · info@smthelp.com · WhatsApp +86 136 0256 2576 + not-affiliated line
(optional) OPEN POINTS - internal list of what is to be confirmed; left out of the PDF unless render_copy_pdf.py --internal
