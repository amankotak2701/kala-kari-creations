# SEO changes — 31 Oct 2026

Applied directly to the live store (kalakaricreations.com) through the Shopify connection.

## 1. Collection SEO titles & meta descriptions (15 collections)

All 15 collections previously had no SEO title or meta description. Each now has a
keyword-focused title and a ~150-character description:

| Collection (handle) | SEO title |
|---|---|
| new-arrivals | New Arrivals – Handcrafted Ethnic Wear \| Kala Kari Creations |
| chikankari | Lucknowi Chikankari Kurtis & Suits \| Kala Kari Creations |
| jaipuri-prints | Jaipuri Hand Block Print Suits & Kurtis \| Kala Kari Creations |
| kutchi-work | Kutchi Work & Ajrakh Kurtis, Shrugs \| Kala Kari Creations |
| kurtis | Handcrafted Long Kurtis for Women \| Kala Kari Creations |
| 2-piece-sets | 2-Piece Kurta Pant Sets for Women \| Kala Kari Creations |
| 3-piece-dresses | 3-Piece Suit Sets with Dupatta \| Kala Kari Creations |
| tunics-shirts-shrugs | Tunics, Block Print Shirts & Shrugs \| Kala Kari Creations |
| featured | Featured Handcrafted Ethnic Wear \| Kala Kari Creations |
| pants | Mul Cotton Pants for Women – Wide Leg \| Kala Kari Creations |
| chanderi | Chanderi Shirts & Suit Sets \| Kala Kari Creations |
| mul-cotton | Mul Cotton Suits, Kurtis & Co-Ords \| Kala Kari Creations |
| co-ord-sets | Ethnic Co-Ord Sets for Women \| Kala Kari Creations |
| pair-with | Pants, Shirts & Tunics Under ₹1,000 \| Kala Kari Creations |
| diwali-sale | Diwali Sale – 20% Off Ethnic Wear \| Kala Kari Creations |

**After 9 Nov:** don't delete the Diwali Sale collection. Change its SEO title to something
like "Festive Sale – Handcrafted Ethnic Wear" so the URL keeps its search value.

## 2. Image alt text (51 media items)

Added descriptive alt text to 46 product images and 5 product videos that had none
(pattern: `<colour> <craft> <fabric> <garment> - Kala Kari Creations - view N`).
Every product image in the store now has alt text.

## 3. "3-Piece Dress" → "3-Piece Suit Set" (23 products + 1 collection)

People in India search "3 piece suit set", not "3 piece dress". Renamed the title and SEO
title of all 23 products that said "3-Piece Dress" / "3 Piece Dress", and renamed the
`3-piece-dresses` collection to **3-Piece Suit Sets**.

Product URLs (handles) were **not** changed, so no links, ads or Google results break.
Meta descriptions still mention "dress", so both search terms are covered.

If your header menu has a typed-in label "3-Piece Dresses", update it in
Online Store → Navigation.

## 4. TO DO BY HAND — homepage title & description

Shopify doesn't allow apps to change these. Go to
**Online Store → Preferences → Title and meta description** and paste:

**Homepage title**

```
Kala Kari Creations – Handcrafted Chikankari, Jaipuri & Ajrakh Ethnic Wear
```

**Homepage meta description**

```
Shop handcrafted kurtis, 2 & 3-piece suit sets and co-ords in Lucknowi Chikankari, Jaipuri hand-block print, Ajrakh and Kutchi work. Made in small batches in Ahmedabad, shipped across India.
```

---

# Round 2 — collection content & blog posts (31 Oct 2026)

## 5. Collection page content + FAQs (9 collections)

Chikankari, Jaipuri Prints, Kutchi Work, Kurtis, 2-Piece Sets, 3-Piece Suit Sets,
Co-Ord Sets, Mul Cotton and Chanderi now have, under their original intro line, a
collapsible **"Read more about …"** section (HTML `<details>`, so the product grid stays
near the top) with:

- 2 paragraphs of craft and fabric explanation, using the words people search for
- links to related collections, blog posts, Size Guide and policies
- 3–4 FAQs whose answers match the existing FAQ, shipping and exchange pages

To edit: Products → Collections → (collection) → Description.

## 6. New blog posts (The Kala Kari Journal)

| Post | URL | Target searches |
|---|---|---|
| Real vs Machine Chikankari: How to Spot Hand Embroidery | /blogs/journal/real-vs-machine-chikankari | real chikankari, hand vs machine chikankari |
| Leheriya and Bandhani: Rajasthan's Tie-Dye Traditions Explained | /blogs/journal/leheriya-and-bandhani-explained | what is leheriya, leheriya vs bandhani |
| Mul Cotton, Chanderi or Silk? Choosing the Right Fabric | /blogs/journal/mul-cotton-chanderi-silk-fabric-guide | mul cotton vs chanderi, best fabric for summer |
| How to Style a Co-Ord Set: 5 Easy Looks | /blogs/journal/how-to-style-a-co-ord-set | how to style co-ord set |

Each has an SEO title, meta description, featured image and links to specific products
and collections. The 3 older posts also got SEO titles and meta descriptions.

## Please check

- The Chikankari post says "Every Chikankari piece at Kala Kari Creations is hand
  embroidered." If any piece (e.g. the Wine short kurti) is not, edit that sentence.
- The Chanderi collection text mentions the red Chanderi shirt and the off-white Chanderi
  suit set. Update it if you add or remove Chanderi pieces.

---

# Round 3 — fixes from the homepage SEO check (31 Oct 2026)

| Checker warning | Fix | Where |
|---|---|---|
| Title too short ("Kala Kari Creations") / meta description missing | Set the homepage SEO title and meta description (shop metafields `global.title_tag` / `global.description_tag`, the same fields Online Store → Preferences edits) | Live now |
| Images without alt text | Added alt text to 17 library images (homepage craft tile, collection banner images, logo, maroon tunic copies) and to the 4 collection images (New Arrivals, Chikankari, Jaipuri Prints, Kutchi Work) | Live now |
| Duplicate heading texts | Product cards showed each product name as an `<h3>`. The homepage shows the same product in several tabs and in the new-arrivals grid, so the same heading repeated many times. Changed the name to a `<p>` with the same class, so it looks the same | Theme **"Kala Kari - SEO Fixes"** (unpublished) — `snippets/kk-card.liquid` |
| No Apple touch icon | Added `<link rel="apple-touch-icon">` using the favicon at 180×180 | Theme **"Kala Kari - SEO Fixes"** (unpublished) — `snippets/meta-tags.liquid` |

"Kala Kari - SEO Fixes" is a copy of the live theme "Kala Kari - ₹99 Shipping Note" with only
those two files changed. Preview it, then publish it from Online Store → Themes.
If you edit the live theme before publishing, make the same edits in the copy too.

Left alone: 14 library images without alt text that have AI-generated file names and do not
appear on the homepage or collection pages (they could not be viewed from this session, so no
alt text was guessed). The second "hover" image on product cards keeps `alt=""` on purpose;
it is decorative and the product name is already on the main image.

---

# Round 4 — second homepage SEO check (31 Oct 2026)

"Kala Kari - SEO Fixes" was published. New unpublished copy **"Kala Kari - SEO Fixes 2"**
adds the following (files saved in `theme-seo-fixes/`):

| Checker warning | Fix |
|---|---|
| 42 images have no alt attribute | The second "hover" photo on product cards and in the new-arrival reels had `alt=""`. Now `<product title> - alternate view` (`snippets/kk-card.liquid`, `sections/kk-new-in.liquid`). "Shop by style" tiles now fall back to the tile name as alt text (`sections/kk-styles.liquid`) |
| Internal links with dynamic parameters | The 3 "Shop by price" links (`?filter.v.price…`) now have `rel="nofollow"` (`sections/kk-styles.liquid`) |
| Duplicate headings / 60 headings | Mostly fixed by round 3 (product names no longer headings); rescan after publishing |

## TO DO BY HAND — H1 too short

The homepage H1 is a hidden heading in `sections/header.liquid` that prints only the shop name.
In **Online Store → Themes → (theme) → ⋯ → Edit code → sections/header.liquid**, find:

```
<h1 class="visually-hidden">{{ shop.name }}</h1>
```

and replace it with:

```
<h1 class="visually-hidden">{{ shop.name }} – Handcrafted Chikankari, Jaipuri & Kutchi Ethnic Wear</h1>
```

(Do it in "SEO Fixes 2" before publishing, or in the live theme after.)

## Not changed (and why)

- **Anchor texts used more than once / too long**: every product links from its photo and its
  name, and the same product appears in several homepage tabs. That is normal for a shop
  homepage and harmless.
- **2 trivial anchor texts**: likely the "Shop all" links under the new-arrival reels. Change
  them in the theme editor (Kala Kari new arrivals → each reel → Link text), e.g.
  "Shop all 3-piece suit sets".
- **Response time 0.77 s**: Shopify server time. The homepage builds 7 product tabs (up to
  12 products each) plus the new-arrivals reels and grid on every visit; cutting the tabs to
  3–4 would make it lighter.
- **Backlinks**: only fixable off-site (see chat notes).

## Round 4b — homepage speed and link text (also in "SEO Fixes 2")

`templates/index.json`:

- **Product tabs cut from 7 to 4**: Featured, Kurtis, 2-Piece Sets, 3-Piece Suit Sets.
  Removed Tunics & Shirts, Pants and Chanderi tabs (still reachable from the "Shop by style"
  tiles and the menu). The homepage now builds at most 48 tab products instead of 84.
- **Reel link texts** (were all "Shop all"): "Shop all 3-piece suit sets",
  "Shop all new arrivals", "Shop all tunics & tops".
- **"3-Piece Dresses" → "3-Piece Suit Sets"** in visible homepage text: slideshow slides 1 and 4
  (text and buttons), new-arrival reel title, Shop-by-style tile, product tab.
  Collection links (`/collections/3-piece-dresses`) and the reel's product-type filter
  (`3-Piece Dresses`) are unchanged on purpose, so nothing breaks.

---

# Round 5 — full-site audit (31 Oct 2026)

## Fixed directly in the store (live now)

- **Restored 23 product meta descriptions.** The round-1 rename of "3-Piece Dress" products
  sent only a new SEO title, which cleared their meta descriptions. All 23 now have one again.
- **8 more products tidied**: SEO titles over 70 characters shortened, descriptions over
  160 characters shortened, brand added where missing.
- **Pages**: SEO titles + meta descriptions for Contact, Return & Exchange, Shipping, Terms,
  Our Story, Size Guide and FAQs. The Size Exchange form page is now hidden from Google
  (`seo.hidden`) because it is a utility form, not a landing page.
- **Blog**: SEO title + description for The Kala Kari Journal.
- **Image file names**: 147 product images renamed from `Gemini_Generated_Image_….png` /
  `Code_Generated_Image….png` to descriptive names (e.g.
  `indigo-dabu-block-print-cotton-3-piece-dress-with-patchwork-1-kala-kari.png`). Full list:
  `image-renames.csv`. Skipped: the 6 images the homepage theme points to by file name, and
  14 images with no alt text.

## Theme copy "Kala Kari - SEO Fixes 3" (unpublished — preview, then publish)

Files saved in `theme-seo-fixes/`:

- `sections/kk-collection.liquid` — **bug fix**: the italic intro under each collection title
  was built from the whole description, so on the 9 collections with a "Read more" section it
  ran into that text. It now shows only the intro, and the box under the products shows only
  the "Read more" section (no repeated paragraph).
- `snippets/meta-tags.liquid` —
  - Default share image (og:image, 1200 px) for pages without their own image, e.g. the
    homepage, so WhatsApp / Facebook / Pinterest previews show a photo.
  - `og:image:alt`.
  - Structured data: **OnlineStore** (business name, logo, email, phone, Ahmedabad,
    Instagram), **WebSite** (helps Google show "Kala Kari Creations" as the site name) and
    **BreadcrumbList** on product, collection, blog, article and page URLs.
- `sections/header.liquid` (prepared but **not uploaded** — too large to send safely through
  the connection): longer hidden H1 and removal of the old Organization block whose `url`
  pointed at the wrong page. See "TO DO BY HAND" below.

## TO DO BY HAND in "SEO Fixes 3" → Edit code → `sections/header.liquid`

1. Find `<h1 class="visually-hidden">{{ shop.name }}</h1>` and replace with
   `<h1 class="visually-hidden">{{ shop.name }} – Handcrafted Chikankari, Jaipuri &amp; Kutchi Ethnic Wear</h1>`
2. Delete the block that starts `<script type="application/ld+json">` and contains
   `"@type": "Organization"` (about 11 lines, just above `<header-component`).
   The new, complete version is in `snippets/meta-tags.liquid`.

---

# Round 6 — product openings, unused images, Diwali Sale (1 Nov 2026)

## Unique product description openings (44 products, live now)

44 product descriptions opened with the same template ("Crafted from ultra-soft, breathable
mul cotton, this gorgeous ensemble…", "Step into effortless elegance with our signature…").
Each opening paragraph is now unique and plain, built only from facts already in that
product's description (fabric, craft, colour, details, what's included). Size charts and
everything else are unchanged. All 44 were read back from Shopify and match exactly.
New openings: `product-openings.csv`.

The 11 newest products (denim, tunics, Jamdani, Mul Chanderi, Dabu…) already had unique text
and were not touched. The Handblock Ajrakh Kali kurti was also left as it was.

## The 14 images without alt text

None of them is used anywhere: not on any product, collection, page, blog post or the
homepage. They are unused uploads in Content → Files (file names
`Gemini_Generated_Image_e9aeij…`, `x83pb2…`, `nfph8e…`, `7lmqci…` ×2, `j1o1tm…`, `mn9gl4…`,
`1ztz8g…`, `13ykut…`, `92f6zl…`, `gzjc9a…`, `pjm6f8…`, `vbbyco…`, `79jq6i…`).
Google never sees them, so they have no SEO effect. They were left in place; delete them in
Content → Files if they are not needed.

## Diwali Sale collection

A one-time scheduled task fires at **12:35 AM IST on 10 Nov 2026** (just after the sale ends)
to change the collection's Google title/description to:

- Title: Festive Sale – Handcrafted Ethnic Wear | Kala Kari Creations
- Description: Shop handcrafted kurtis, suit sets and co-ords from our festive sales:
  Lucknowi Chikankari, Jaipuri hand-block print and Ajrakh, shipped across India.

It checks first and changes nothing if the owner has already edited it. The visible collection
text, the automatic 20% discount and the homepage banner are left for the owner.

## Round 6b — fuller product descriptions (44 products, live now)

The same 44 products now also have, between the opening paragraph and the size chart:
**Key Features** (bullets), **Fabric & Care** (fabric, colour, care), **Includes** (what's
in the set) and **Occasions**, plus the standard colour-variation note. This matches the
layout of the 11 newest products.

- Every feature, fabric and colour comes from that product's existing description; nothing
  new was claimed.
- Care text follows the FAQ/care guide by fabric: Chikankari, printed cotton/mul, embroidered
  cotton, rayon, silk, Chanderi, plain pants. Mentions of mirror work, tassels, beads or
  appliqué only appear where the product has them.
- Read back from Shopify: all 44 match (Shopify only adds line breaks inside list items).
- Full text: `product-sections.md`.

---

# Round 7 — re-check after publishing "SEO Fixes 3" (1 Nov 2026)

Verified live:
- "Kala Kari - SEO Fixes 3" is the published theme; collection-intro fix, schema,
  breadcrumbs and share image are in it (files unchanged since upload).
- Owner's header edit is correct: longer hidden H1, old Organization block removed (no duplicate).
- All 61 products: SEO title ≤70, meta description ≤160, no duplicates, every image has alt text.
- All collections, pages (except the hidden size-exchange form) and blog posts have SEO titles
  and descriptions.

Fixed now:
- Homepage meta description shortened from 186 to 156 characters so Google doesn't cut it off.
- Handblock Ajrakh Cotton Kali Flair Long Kurti rewritten to the same format as the other
  products (unique opening + Key Features, Fabric & Care, Includes, Occasions). Wording keeps
  "Ajrakh-inspired" as in the original.
- "Read more" text + FAQs added to the Tunics, Shirts & Shrugs and Pants collections.

Needs the owner (cannot be done from here):
- 11 products have only one photo: Ajrakh Kali kurti, Pink Jaipuri, Brown Bandhani, Royal Blue
  Leheriya, Yellow, Baby Pink and Parrot Green Jaipuri, Maroon Striped, and the three cotton
  tunics. Add 2–4 more photos each (back, close-up of the craft, styled).

## Round 8 — two more blog posts (1 Nov 2026)

| Post | URL | Target searches |
|---|---|---|
| What to Wear to an Indian Wedding as a Guest: Haldi, Mehendi, Wedding Day and Reception | /blogs/journal/what-to-wear-indian-wedding-guest | wedding guest outfit, what to wear for haldi / mehendi |
| Ethnic Office Wear for Women: 7 Easy Kurti and Suit Set Looks for Work | /blogs/journal/ethnic-office-wear-for-women | ethnic office wear for women, office kurti, office suit set |

Both have an SEO title, meta description, cover image (from a product photo) and links to
specific products, collections, the Size Guide and earlier posts. Delivery times and the size
exchange mentioned in the wedding post match the shipping and exchange policies.

## Round 9 — kurti size guide post (1 Nov 2026)

- New post: **How to Choose Your Kurti Size: Measure at Home in 5 Minutes**
  (`/blogs/journal/how-to-choose-your-kurti-size`) — how to measure bust, waist, hip and
  shoulder, a bust/waist/shoulder table (M–3XL), choosing by bust first, between-sizes advice,
  lengths (long kurti ~46 in, set kurtas 44–46 in, pants ~38 in), ±0.5 in handmade variation,
  WhatsApp help and the one-time size exchange. No festival references.
- Size Guide page now links to the post.

**To fix (owner):** the Size Guide page lists hip as 38/40/42/44/46 in for M–3XL, but the
size charts on product pages say 40/42/44/46/48 in. Bust, waist and shoulder match. Decide which
is right and update the other. The new post leaves hip out of its table and points readers to
each product's own chart, so it is correct either way.

## Round 10 — Navratri references removed (1 Nov 2026)

- Chanderi collection FAQ: "Diwali, Navratri, weddings and pujas" → "Diwali, weddings and pujas".
- Fabric guide post quick-guide table: "Diwali, Navratri, weddings" → "Diwali and weddings".
- Verified: no collection or blog post mentions Navratri now. Still mentioned (owner's choice):
  homepage "Festive Edit" banner text and the Our Story page photo caption.

## Round 10b — remaining Navratri mentions (1 Nov 2026)

Navratri is over; Diwali is still on, so every Diwali mention stays.

- **Our Story page**: the second founders photo's alt text changed from "Sonal Kotak and Aman
  Kotak celebrating Navratri in Ahmedabad" to "Sonal Kotak and Aman Kotak in festive wear in
  Ahmedabad", both in the page and in Files. The file name still contains "navratri";
  renaming it would change the image URL, and shoppers never see it.
- **Checked clean**: all 61 products (text, tags, SEO, image alt), collections, blog posts,
  pages and menus.
- **Done by owner, verified 1 Nov**: Online Store → Themes → Customize →
  Home page → "Kala Kari festive" (The Festive Edit) → Text. Change
  "From Navratri evenings to Diwali mornings — hand-block prints and hand-embroidered
  Chikankari, made for celebrating." to
  "From Diwali mornings to wedding evenings — hand-block prints and hand-embroidered
  Chikankari, made for celebrating."
- Optional and not visible: the header offer bar (Diwali Dhamaka Sale) still has an old
  "Celebrate Navratri," banner heading and the "Dandiya sticks" ornament saved. The slim-bar
  style doesn't show either of them. Change them only if you ever switch it to "Large banner".

---

# Round 11 — re-check (1 Nov 2026)

## Checked, no problems found
- All 61 products: SEO title and description present and within length, alt text on every
  image, product category set (Google taxonomy), brand "Kala Kari Creations".
- 16 collections, 10 published blog posts and all pages have SEO titles and descriptions.
- Every internal link in published posts, collections, pages, products and menus points to a
  page that exists.
- Product and blog post structured data come from the theme (product-information,
  main-blog-post); OnlineStore, WebSite and BreadcrumbList come from meta-tags.

## Fixed (live now)
- **Collection images added** to 6 collections that had none: Kurtis, 2-Piece Sets,
  3-Piece Suit Sets, Tunics Shirts & Shrugs, Featured, Pair With. Each uses a product photo
  with descriptive alt text. Shared links and Google now show these photos instead of the
  default image. The homepage "Shop by style" tiles keep their own chosen images. Diwali Sale
  was left without one because it ends on 9 Nov.

## Flagged
- **Draft post "What is Ajrakh Printing?"** (unpublished, created 1 Nov) links to
  `/blogs/journal/how-to-care-for-hand-block-printed-cotton`, and that post doesn't exist.
  Fix or remove the link before publishing.

## Round 11b — cleaner product URLs + Mashru (1 Nov 2026)

16 product web addresses changed. Each old address has a permanent (301) redirect to the
new one (Online Store → Navigation → URL redirects), so old links, shares and Google
results still work.

| Old address (/products/…) | New address (/products/…) |
|---|---|
| ivory-coral-silk-embroidered-3-piece-suit-set-with-pink-yoke-pants-sheer-dupatta | cream-coral-silk-embroidered-3-piece-suit-set |
| blush-pink-pure-mul-cotton-floral-print-anarkali-suit-set | baby-pink-mul-cotton-anarkali-3-piece-suit-set |
| beige-jamdani-silk-paisley-woven-3-piece-suit-set-with-zari-dupatta | cream-jamdani-silk-paisley-3-piece-suit-set-with-zari-dupatta |
| beige-jamdani-silk-deer-motif-3-piece-dress | cream-jamdani-silk-deer-motif-3-piece-suit-set |
| light-grey-cotton-smocked-back-midi-dress | light-grey-chambray-smocked-back-midi-dress |
| pink-jaipuri-cotton-floral-print-short-top-with-gathered-flare-side-tie-up | pink-jaipuri-cotton-floral-print-short-top |
| maroon-jaipuri-handblock-print-3-piece-dress | maroon-olive-green-jaipuri-handblock-print-3-piece-suit-set |
| navy-blue-jaipuri-3-piece-dress | navy-blue-jaipuri-3-piece-suit-set |
| ocean-green-jaipuri-3-piece-dress | ocean-green-jaipuri-3-piece-suit-set |
| mustard-jaipuri-3-piece-dress | mustard-jaipuri-3-piece-suit-set |
| off-white-3-piece-chanderi-dress | off-white-chanderi-3-piece-suit-set |
| mustard-mul-chanderi-embroidered-3-piece-dress | mustard-mul-chanderi-embroidered-3-piece-suit-set |
| mustard-pure-mul-cotton-paisley-embroidered-3-piece-dress | mustard-mul-cotton-paisley-embroidered-3-piece-suit-set |
| indigo-dabu-block-print-cotton-3-piece-dress | indigo-dabu-block-print-cotton-3-piece-suit-set |
| dusty-pink-mul-chanderi-embroidered-3-piece-dress | dusty-pink-mul-chanderi-embroidered-3-piece-suit-set |
| beige-mul-chanderi-zari-embroidered-3-piece-dress | beige-mul-chanderi-zari-embroidered-3-piece-suit-set |

- SEO titles and descriptions of these products did not change (checked).
- Links in 3 blog posts updated to the new addresses directly: the fabric guide, the wedding
  guest guide and the office wear post (11 links). No theme setting, menu, page or
  collection used the old addresses.
- **Mashru:** the grey silk kurti's SEO title is now "Mashru Silk Mirror Work Grey Kurti |
  Kala Kari Creations". Its meta description now says "Mashru (Mushroo)" so both
  spellings are covered. The product name and its web address stay the same.
- If you shared any of the old product links on Instagram or WhatsApp, they still work
  through the redirects.

## Round 11c — Ajrakh draft link + newer posts (1 Nov 2026)

- **Ajrakh draft** ("What is Ajrakh Printing?", scheduled for 15 Nov): the broken link was
  already gone. The "Our full guide" sentence was removed at 07:51 today. The
  care guide it pointed to now exists as a scheduled post ("How to Wash and Care for
  Hand-Block Printed Cotton", 22 Nov). Once that post is live, the link can go back into the
  Ajrakh post's care paragraph. **Scheduled:** a task on 22 Nov at 11:00 IST checks
  that the care guide is live, then puts the link back (it waits a day if the guide isn't live yet).
- Two newer posts were written before the product address change, so their links went
  through redirects. They now point straight at the new addresses:
  - "Which Kurti Style Suits Your Body Shape?" (live): the Baby Pink Anarkali link.
  - "How to Wash and Care for Hand-Block Printed Cotton" (scheduled 22 Nov): the Indigo
    Dabu link.
- Checked: all 14 posts (11 live, 3 scheduled for 8, 15 and 22 Nov) now have no broken or
  old-address links. Their publish dates are unchanged.

---

# Round 12 — Google & YouTube check (1 Nov 2026)

## What the owner has done (checked from the store)
- **Google & YouTube sales channel installed**, with all 61 active products published to it.
- **Judge.me** installed. 1 review so far, on the Ajrakh silk kurti.

## Fixed (live now): product details Google Shopping uses for clothing
- **Age group = Adults** on all 61 products. It was empty everywhere. I enabled Shopify's standard
  "Age group" category field and created the "Adults" value.
- **Gender = Female** added to 4 products that had none: Handcrafted Rayon 2-Piece Suit,
  Chocolate Grid Co-Ord Set, Cream Jamdani Paisley set, Mustard Mul Chanderi set.
- **Colour** added to 2 products that had none: Cream Jamdani Paisley set (Cream), Mustard
  Mul Chanderi set (Mustard).
- Every product already had a Google product category and a Size option, and every variant has a SKU.

## Can't be checked from Shopify (owner to confirm)
- **Google Search Console** verification and sitemap submission. There's no verification tag in the
  theme, so if it was verified through DNS or the Google app, it can't be seen from here.
- **Google Merchant Center** product approvals and warnings. Check them in the Google & YouTube app
  → Overview / Products.
- **Google Business Profile.**

## Noticed
- The 10 newest products (added 28–29 Oct) are **not** in the Facebook & Instagram channel.
  The other 51 are.

---

# Round 13 — SEO checker "Site Compliance" warnings (1 Nov 2026)

New unpublished theme **"Kala Kari - SEO Fixes 4"** (copy of the live "SEO Fixes 3"). It changes 3 files,
and each upload was checked against its checksum:

| Warning | Fix |
|---|---|
| Encoding: charset not in the first 1024 bytes | `<meta charset="utf-8">` is now the first tag inside `<head>` (`layout/theme.liquid`). The old one was removed from `snippets/meta-tags.liquid`, so there's no duplicate. |
| Colour contrast too low | `snippets/kk-base.liquid`: the small gold text (section labels like "THE COLLECTION", card labels, filter labels) changed from #A9833A to #82632A. Contrast on ivory went from 3.1:1 to 5.0:1. Grey crossed-out prices and small notes changed from #8d8279 to #716760 (3.4:1 → 4.9:1). Gold text on the maroon offer banner changed from #CDA85C to #D9B871 (4.3:1 → 5.1:1). Decorative gold lines use the same colour, so they're slightly darker too. |

Not changed:
- **robots.txt / sitemap "missing"**: Shopify creates both automatically: `/robots.txt` (with a Sitemap line) and `/sitemap.xml`. The theme has no custom robots file overriding them. The checker most likely couldn't fetch them; it may have been blocked by Shopify's bot protection, or it checked a different address. Open both URLs in a browser to confirm.
- **Skip link "missing"**: the theme already has one ("Skip to content", jumping to `#MainContent`). It's hidden until you press Tab, which is standard. The checker probably doesn't detect off-screen links.
- **Map & geo signals**: optional, and aimed at shops with a walk-in location. The address is a home, so no map was added. A Google Business Profile covers local search.

## Round 14 — re-check after publishing "SEO Fixes 4" (1 Nov 2026)

- "SEO Fixes 4" is live. All 3 changed files match what was uploaded: charset first in
  `<head>`, contrast fixes, and meta tags without a duplicate charset.
- All 61 products: SEO titles and descriptions are present, within length and not repeated. Every image has alt text.
- All 15 collections, all pages (except the hidden size-exchange form) and the homepage have SEO titles and descriptions.
- All 14 blog posts have SEO titles, descriptions and cover alt text, and no broken internal links.
- **Fixed:** "Which Kurti Style Suits Your Body Shape?" meta description was 162 characters. It's now 156,
  so Google won't cut it off.

---

# Round 15 — re-check (4 Nov 2026)

## Fixed (live now)
- **Alt text and file names for 24 new product photos.** The owner replaced the single photo on 8 products
  with 3 new ones (2–3 Nov). None had alt text, and all were named `Gemini_Generated_Image_….png`.
  Each now has alt text ("<product> - Kala Kari Creations - view N") and a descriptive file name.
  The 8 products are: Ajrakh Kali flair kurti; Pink Jaipuri, Rich Brown Bandhani, Royal Blue Leheriya,
  Yellow, Baby Pink, Parrot Green and Maroon Striped 3-piece suit sets.

## Theme: "Kala Kari - SEO Fixes 7 (one H1 + alt text)" (unpublished — preview, then publish)
- The live theme, "SEO Fixes 6 (speed + H1)", added a second hidden H1 in the homepage slideshow.
  The header already prints the homepage H1, so the homepage had **two H1s**.
- Fixes 7 is a copy of Fixes 6. The only change is `sections/kk-slideshow.liquid`, which no longer has its
  H1 or the "Homepage H1" setting. The header's H1 ("Kala Kari Creations – Handcrafted Chikankari,
  Jaipuri & Kutchi Ethnic Wear") is now the only one. Fixes 6's speed changes are kept, and the upload
  was checked against its checksum.

## Checked, no problems found
- Fixes 6 still has every earlier fix: charset first in `<head>`, contrast colours, meta tags,
  structured data, a single charset tag, and the Festive Edit text without Navratri.
- All 61 products: SEO titles and descriptions are unique and within length. Every image has alt text.
- All 15 collections and 14 blog posts have SEO text. 16 product redirects are in place.

## Round 15b — homepage H1 again + 5 new collections (4 Nov 2026)

### Homepage H1 (again)
A new live theme, "Kala Kari - No Compare & Save", was made from "SEO Fixes 6", so it still had the
second (slideshow) H1. I made a new copy, **"Kala Kari - No Compare & Save + one H1"**, with the
same one-file fix (`sections/kk-slideshow.liquid`, checksum 8f36a71c…). Publish this copy. "SEO Fixes 7"
is now out of date: it doesn't include the "No Compare & Save" change.
**Tip:** before you duplicate a theme to make another change, publish the latest SEO copy first, or
tell me and I'll apply the fix to the new copy.

### New collections (live, published to the Online Store)
These are automatic collections: new products join on their own when they have the right tag or type.

| Collection | URL | Rule | Products now |
|---|---|---|---|
| Dresses | /collections/dresses | tag "Dresses" (added to the 2 midi dresses) | 2 |
| Tunics | /collections/tunics | product type = Tunics | 7 |
| Cotton Kurtis | /collections/cotton-kurtis | tag "Cotton Kurti" | 6 |
| Long Kurtis | /collections/long-kurtis | tag "Long Kurti" | 7 |
| Short Kurtis | /collections/short-kurtis | tag "Short Kurti" | 4 |

Each collection has an SEO title and description, a collection image with alt text, an intro line, a
"Read more" section with links to products, related collections and blog posts, and 3–4 FAQs. The FAQ
answers match the exchange, sizing and care policies.
The Kurtis and Tunics, Shirts & Shrugs collections now link to the new ones ("Shop by style").

**Owner to-do:** add the new collections to the top menu (Online Store → Navigation → Main menu) so
shoppers and Google find them easily. When you add a product, give it the right tag ("Long Kurti",
"Short Kurti", "Cotton Kurti", "Dresses") or the type "Tunics", and it joins automatically.

## Round 16 — re-check (4 Nov 2026)

- Live theme is **"Kala Kari - No Compare & Save + one H1"**. It has a single homepage H1, and the charset,
  contrast, meta tags and structured data all match the checked files.
- **Menus updated (live):** the new collections weren't in any menu.
  - Main menu → More: added Cotton Kurtis, Long Kurtis and Short Kurtis (after Kurtis), and Tunics and
    Dresses (after Tunics, Shirts & Shrugs).
  - Footer menu: added the same 5 collections.
  - In both menus, the "3-Piece Dresses" label is now "3-Piece Suit Sets". The link (/collections/3-piece-dresses) is unchanged.
- Products, collections and blog posts: no new problems. Every image has alt text, and SEO text is unique and within length.
- Still open (owner): the 3 cotton tunics have only 1 photo each. 6 images keep their
  `Gemini_Generated_Image_…` names because the homepage theme points to them by file name. They all have alt
  text, so the effect is small.

---

# Diwali Dhamaka Sale extended to 14 Nov 2026, 11:59 PM IST (changed 8 Nov)

- **Discount (live):** the automatic discount "Diwali Dhamaka Sale – Flat 20% off" now ends 14 Nov 23:59:59 IST
  (`endsAt` 2026-11-14T18:29:59Z, was 9 Nov). Nothing else about the discount changed.
- **Diwali Sale collection (live):** the page text and Google description now say "till 14th November".
- **Scheduled task (trig_01TpCgvJ4WKdGTzWqQdHuBMU):** the switch to "Festive Sale" SEO moved from 10 Nov to
  **15 Nov, 00:35 IST**. It first checks that the discount really has ended, and waits if the sale was extended again.
- **Theme copy "Kala Kari - Diwali Sale till 14 Nov" (unpublished, to publish):** a copy of the live theme
  "No Compare & Save + one H1". The only differences are the offer dates:
  - header offer bar: hide after 2026-11-14 23:59:59 +0530, "Till 14 Nov"
  - homepage banner: hide after 2026-11-14 23:59:59 +0530, "Till 14th November", fine print
    "Offer valid till 14th November, 11:59 PM. Not valid on new arrivals."
  Without this, the banner and bar would hide themselves after 9 Nov even though the discount keeps running.

## Diwali Sale collection after the sale (15 Nov 2026, 00:36 IST, scheduled task)

- The discount "Diwali Dhamaka Sale – Flat 20% off" shows as EXPIRED (ended 14 Nov 23:59:59 IST).
- `diwali-sale` collection SEO changed to:
  - Title: "Festive Sale – Handcrafted Ethnic Wear | Kala Kari Creations"
  - Description: "Shop handcrafted kurtis, suit sets and co-ords from our festive sales: Lucknowi Chikankari,
    Jaipuri hand-block print and Ajrakh, shipped across India."
  Read back and confirmed. Nothing else changed.
- Owner to-do: the collection's visible text still says "flat 20% off these pieces till 14th November". The
  homepage banner and header offer bar have hidden themselves; remove or update them in the theme editor.

---

# Diwali removed, WELCOME10 highlighted (15 Nov 2026)

Current offer: discount code **WELCOME10**, 10% off the order, minimum ₹999, one use per customer, no end date,
doesn't combine with other discounts.

## Theme copy "Kala Kari - Welcome Offer (no Diwali)" (unpublished, to publish)
A copy of the live theme "Diwali Sale till 14 Nov". Two files changed and read back:
- `sections/header-group.json`
  - Top offer bar (was "Diwali Dhamaka Sale", hidden after 14 Nov) is now "Welcome Offer · 10% off your first
    order · Use code WELCOME10 [copy button] · Min. order ₹999 · Shop now". There's no end date, so it always shows.
    "Shop now" goes to /discount/WELCOME10?redirect=/collections/all, which applies the code automatically.
  - Announcement message 1 ("The Festive Edit is here") is now "New here? Get 10% off your first order above ₹999
    with code WELCOME10".
- `templates/index.json`
  - Homepage banner (was "Diwali Dhamaka Sale – Flat 20% off" with diyas and toran) is now the Welcome Offer
    banner: "Welcome to Kala Kari. 10% off your first order.", text, a large WELCOME10 copy-code button, a
    "Shop & apply code" button and fine print. Festive diya and toran effects are switched off.
  - The banner moved up to sit directly under the slideshow, to highlight it.
  - "The Festive Edit – the season of light – From Diwali mornings…" is now **"The Welcome Edit – Handpicked
    for your first order"**, with the text "New to Kala Kari? Start with our favourite hand-block prints and
    hand-embroidered Chikankari, and take 10% off your first order of ₹999 or more with code WELCOME10." Its
    button is "Shop the Welcome Edit", which goes to all products. (Owner asked for Welcome, not Wedding.)

## Store (live now)
- The Diwali Sale collection (handle `diwali-sale`) is renamed "Handpicked Favourites", with new text and SEO
  (no Diwali, no sale). Unpublishing collections is blocked from this tool, so the **owner must unpublish it**:
  Products → Collections → Handpicked Favourites → Sales channels → remove Online Store.
- Redirect `/collections/diwali-sale` → `/collections/all` created. It takes effect once the collection is unpublished.

## Not changed (owner to decide)
Diwali is still listed as an occasion (not a sale) in 9 product descriptions and their "Diwali outfit" tags,
1 product SEO description, the Chanderi collection FAQ and 2 blog posts.
- 15 Nov, verified: the owner published "Kala Kari - Welcome Offer (no Diwali)" and removed the old sale
  collection from Online Store and Google & YouTube. The `/collections/diwali-sale` → `/collections/all`
  redirect is now in effect. The live header and homepage show only the WELCOME10 offer: offer bar, announcement,
  banner and Welcome Edit. No Diwali, Navratri, festive or sale text remains in them.

## Diwali occasion mentions changed to festive wording (15 Nov 2026, owner asked)
- **9 products, descriptions:** "Diwali" in the opening line and the Occasions list is now festive wording, for example
  "perfect for Diwali, pujas…" → "perfect for festivals, pujas…", "Occasions: Diwali, festive wear, …" → "Occasions:
  Festive wear, …", and "Diwali gatherings" → "family gatherings". Nothing else in the descriptions changed.
  Products: maroon mirror work tunic, cream coral silk, baby pink Anarkali, cream Jamdani paisley, mustard
  Mul Chanderi, cream Jamdani deer, mustard mul cotton paisley, dusty pink Mul Chanderi, beige Mul Chanderi.
- **Tag "Diwali outfit" → "Festive outfit"** on the same 9 products.
- **Cream Coral Silk SEO description:** "Made for Diwali, pujas and weddings." → "Made for festivals, pujas and weddings."
- **Chanderi collection FAQ:** "a favourite for festivals, weddings and pujas".
- **Fabric guide post:** table row "Festivals and weddings"; summary "…or festive puja?".
- **Co-ord styling post:** "…a festive dinner or family get-together."
- **Re-scan of products (text, tags, SEO), collections, pages, blog posts (text, SEO), homepage SEO and menus:**
  no Diwali mention left. The only trace is the internal web address `diwali-sale` of the unpublished
  "Handpicked Favourites" collection, which shoppers never see because it redirects to /collections/all.

## Round 17 — re-check (15 Nov 2026)
- Live theme "Kala Kari - Welcome Offer (no Diwali)": the charset, contrast, meta tags, single H1 and slideshow files all
  match the checked versions.
- 61 products: SEO titles and descriptions unique and within length, and every image has alt text.
- 20 collections: all have SEO text and an image. Only "Handpicked Favourites" (old diwali-sale) is unpublished, on purpose.
- Blog: 13 posts live, including the Chikankari (8 Nov) and Ajrakh (15 Nov) posts, with no broken links. The care
  guide goes live 22 Nov, and the Ajrakh link task follows at 11:00 IST.
- Menus: no broken links. 17 redirects in place.
- Nothing new to fix. Still open (owner): the 3 cotton tunics have one photo each.

---

# Store health fixes (16 Nov 2026)

## Done (live)
- **SKUs and weights added** to the 7 products that had neither. Weights were copied from similar product types
  (single piece 0.4 kg, 2-piece 0.6 kg, 3-piece 0.8 kg):
  | Product | SKU prefix | Weight |
  |---|---|---|
  | White / Maroon / Black Pure Mul Cotton Relaxed Pants | KK-ML-PNT-001 / 002 / 003-{size} | 0.4 kg |
  | Chocolate Hand-Embroidered Grid Co-Ord Set | KK-HC-2PC-007-{size} | 0.6 kg |
  | Folk-Art Embroidered Mustard Cotton Co-Ord Set | KK-HC-2PC-008-{size} | 0.6 kg |
  | Rich Red Hand-Embroidered Chanderi Shirt | KK-CH-SHT-001-{size} | 0.4 kg |
  | Off White Chanderi 3-Piece Suit Set | KK-CH-3PC-001-{size} | 0.8 kg |
  25 variants in total. Read back and confirmed. Every product now has a SKU and a weight.
- **Our Story:** "Two months ago, we stopped saying…" → "In 2026, we stopped saying…".

## Owner to do: checkout policies (blocked from this tool: needs `write_legal_policies`)
Shopify's own Refund and Shipping policies (Settings → Policies) are still Shopify's generic templates. They
appear at checkout and contradict the store's real policy (no returns, one-time size exchange). Replace them
with the text in `shopify/policies/refund-policy.txt` and `shopify/policies/shipping-policy.txt`, which match
the website's Return & Exchange and Shipping pages, with links made absolute so they work on the checkout domain.
- 16 Nov, verified: the owner pasted the real Refund and Shipping policies into Settings → Policies (updated 16 Nov,
  generic Shopify wording gone), and the store weight unit is now kilograms.
- Still open: 19 of 20 themes (18 unpublished copies), and the Size Guide hip measurements (38–46 vs 40–48 in).

## Standard size chart (16 Nov 2026)
Researched Indian ethnic-wear brands (Libas: XS 34/30/36 … XXL 44/40/46; Biba M 36/30/38). Common pattern: waist = bust − 6, hip = bust + 2, shoulder +0.5 in per size.
- **Size Guide page** (live): S–6XL chart with bust, waist, hip and shoulder in inches (cm); how to measure, including shoulder; fit tips.
- **Theme copy "Kala Kari - Standard Size Chart"** (unpublished, gid 139220222160): new `snippets/kk-size-chart.liquid` (saved in theme-seo-fixes). Each product page shows this standard chart, limited to the product's own sizes. Pants show waist and hip only. Product length notes still come from each description. Products without a chart now get one too.
- **Blog posts** updated to match: "How to choose your kurti size" (S–6XL table with hip) and "Kurti styles for body shapes" (sizes S to 6XL, 34–50 in bust).
- **Facebook link:** the footer social links have Instagram only; the Facebook URL is empty. It's waiting for the page URL from the owner.
- **Facebook link added (16 Nov):** the footer social links in the "Kala Kari - Standard Size Chart" theme copy now have the owner's Facebook page (https://www.facebook.com/share/1Fck2ZjiNZ/, with the tracking part removed) next to Instagram. It goes live when that theme is published. It's not added to the schema `sameAs` yet: that needs the page's permanent facebook.com/<name> address.

## Weekly blog posts scheduled (16 Nov 2026)
One post a week, Sundays 10:00 IST (04:30Z), each with an SEO title, meta description, featured image and links to products, collections and other posts:
| Date | Post | Handle | Target searches |
|---|---|---|---|
| 22 Nov | How to Wash and Care for Hand-Block Printed Cotton (already scheduled) | how-to-care-for-hand-block-printed-cotton | block print care |
| 29 Nov | Kurti vs Kurta vs Tunic: What's the Difference? | kurti-vs-kurta-vs-tunic | kurti, kurta, tunic |
| 6 Dec | Handcrafted Ethnic Wear Gifts for Her Under ₹2,000 | ethnic-wear-gifts-for-her-under-2000 | ethnic wear gifts for women |
| 13 Dec | How to Wear Cotton Kurtis in Winter: Easy Layering Ideas | cotton-kurtis-in-winter-layering-ideas | cotton kurti winter, shrugs |
| 20 Dec | How to Wear a Short Kurti with Jeans: 6 Everyday Looks | short-kurti-with-jeans | short kurti with jeans |
The gift guide is moved up to 6 Dec so it's live in time for wedding season and New Year gifting. Its prices are as of 16 Nov; check them before 6 Dec if any change.

## Mobile speed (PageSpeed, 16 Nov 2026)
PageSpeed (mobile): LCP 4.9 s, Speed Index 5.0 s, TBT 20 ms, CLS 0. Accessibility 97, Best Practices 96, SEO 92. Desktop LCP is 1.0 s.
- **Cause of the slow LCP:** the homepage slideshow moves to slide 2 after 6 s, while PageSpeed is still measuring. The new full-screen photo then counts as the "largest paint", which makes LCP late. The filmstrip confirms this: the last frame switches slides.
- **Fix:** in theme copy "Kala Kari - Faster Mobile" (gid 139222286544, unpublished, duplicated from the live "Standard Size Chart" theme), `sections/kk-slideshow.liquid` now starts rotating only after the visitor scrolls, touches, moves the mouse or presses a key. A mouse resting on the slideshow keeps it paused. md5 8efc30f9295622fe479341bf70b34697.
- **SEO "Links do not have descriptive text":** renamed the main menu item "More" to "Shop All" (live now).
- **Not fixable from the theme:** unused JS, CSS and forced reflow come mostly from Shopify's own scripts and apps; document latency is Shopify's server.

## Shopping upgrades (16 Nov 2026)
**Theme copy "Kala Kari - Shopping Upgrades"** (gid 139222483152, unpublished, duplicated from the live "Faster Mobile" theme). All checksums were verified after upload.
1. **Trust strip under Add to Cart:** the existing icon row was moved from below the description to directly under Add to Cart. Icons and text: Handcrafted by artisans (heart), Ships in 1–3 days (truck), Easy size exchange (return), Secure payment (lock); smaller, 13 px text. File: `templates/product.json`, shrunk to 19.5 KB by leaving out settings equal to their defaults, so it fits the API limit.
2. **"Only X left" labels:**
   - New `snippets/kk-low-stock.liquid`, rendered from `blocks/variant-picker.liquid`, shows "Only 1 left in size M" under the size buttons when the chosen size has 1–2 in stock. It uses real Shopify inventory and updates when the shopper picks another size.
   - `snippets/kk-card.liquid` adds an "Only 1 left" badge on product cards when the whole product has exactly one piece left. Priority: Sold out > % off > Sale > Only 1 left > New.
3. **Complete the look:** already on product pages (kk-pair-with block: pants, shirts and Pair With add-ons under ₹1,000). No change.
4. **Mobile sticky Add to Cart:** already live (kk-sticky-cart section). No change.
5. **Delivery estimate:** `blocks/kk-pincode.liquid` now shows "Order today, delivered by <date> – <date>" (dispatch plus fastest or slowest region, Mon–Sat working days) before a pincode is entered. Entering a pincode still gives the exact range.

**Shop by Occasion (live now):** tags added to all 61 products (Office Wear 33, Festive Wear 19, Everyday Cotton 43), and four smart collections created with SEO title, description, FAQ text and image, published to the Online Store:
- /collections/office-wear (33)
- /collections/festive-wedding-wear (19)
- /collections/everyday-cotton (43)
- /collections/under-1000 (14, variant price below ₹1,001, sorted by price)

The main menu has a new "Occasion" dropdown linking to these four collections.

## Homepage polish (17 Nov 2026)
**Theme copy "Kala Kari - Homepage Polish"** (gid 139232346320, unpublished, duplicated from the live "Shopping Upgrades" theme). All checksums verified.
1. **Shop by style tiles:** Pants, Chanderi and Mul Cotton had no tile image, so they fell back to the collection image; Pants and Mul Cotton both showed near-identical pants close-ups. Each now has its own photo: white mul pants styled full length, the dusty pink mul Chanderi suit set, and the baby pink mul cotton Anarkali.
2. **New "Shop by occasion" row** (kk-styles section `kk_occasion`) after New Arrivals. Four photo tiles: Office Wear, Festive & Wedding, Everyday Cotton, ₹1,000 & Under.
3. **Welcome offer shown less often:** the WELCOME10 banner under the slideshow (`kk_offer_banner`) is disabled. The offer still appears in the top bar and in the Welcome Edit section.
4. **Shorter homepage:** "How a Kala Kari piece is made" (`kk_process`) is disabled, because its message overlaps with the craft regions and Our Story. Both disabled sections stay in the template and can be switched back on in the theme editor.
5. **Collection page photo strip:** new `sections/kk-col-cover.liquid`, added above the title in `templates/collection.json`. It shows the collection cover plus 3 product photos (2 on phones), and product photos only on /collections/all.
6. **Brand colour in the browser bar:** the `theme-color` meta tag (snippets/meta-tags.liquid) was empty and is now maroon #752C39, so mobile browsers tint their bar in the brand colour.
7. **Logo and favicon:** already complete (horizontal, light, mobile, gold and maroon logos, 512 px KK monogram favicon, Apple touch icon). No change needed.

## Check after publishing Homepage Polish (17 Nov 2026)
- The live theme is "Updated copy of Kala Kari - Homepage Polish" (gid 139232379088). Shopify re-saved the theme during an update.
- Homepage, product page, header and footer: same content as uploaded (keys re-ordered only). The Facebook and Instagram links, size chart, low-stock label, delivery estimate and slideshow are all intact.
- **Problem found:** the update added Horizon's default `main` (main-collection) section to `templates/collection.json`, between the photo strip and the Kala Kari shop section. Every collection page therefore showed its products twice.
- **Fix:** new theme copy "Kala Kari - Fix Collection Page" (gid 139232477392) with `templates/collection.json` restored to photo strip + Kala Kari shop section only (md5 e0627cf48fa2bcfde66d7a8043b8e5a5). Waiting for the owner to publish.

- **17 Nov:** the owner published "Kala Kari - Fix Collection Page" (now MAIN). Verified: collection template is photo strip + Kala Kari shop section only; homepage and product templates are unchanged; the 4 occasion collections are published (33/19/43/14); 5 blog posts are scheduled from 22 Nov to 20 Dec. Old themes deleted, 6 left.

## Shop by style fix (17 Nov 2026)
**Theme copy "Kala Kari - Shop by Style Fix"** (gid 139232510160, unpublished, duplicated from the live "Fix Collection Page" theme). Checksums verified.
- **Pants tile:** the photo is a very tall strip (533×2000 px), so the tile, which shows the top of the photo, showed only the kurta. `sections/kk-styles.liquid` now has an "Image focus" setting per tile; the Pants tile uses "center 72%" to show the pants.
- **Removed** the Chanderi and Mul Cotton tiles, as the owner asked. Shop by style now has 6 tiles: Kurtis, 2-Piece Sets, 3-Piece Suit Sets, Tunics & Short Tops, Co-Ord Sets, Pants.
- **Layout:** kk-styles uses 3 columns when a section has 3, 5 or 6 tiles (two even rows of 3 here) and 4 columns otherwise (Shop by occasion stays at 4). Phones show 2 per row.
- The collection page fix is kept (collection.json without the duplicate grid).
- **17 Nov:** "Kala Kari - Shop by Style Fix" published (MAIN). Verified: the live index.json, kk-styles.liquid and collection.json match the uploads exactly; product.json is unchanged.

## Care-guide link added (22 Nov 2026)
- The care guide "How to Wash and Care for Hand-Block Printed Cotton" published on schedule (22 Nov, 10:00 IST).
- In "What is Ajrakh Printing?", under "Wearing and caring for Ajrakh", added after the washing tips: "Our full guide: How to Wash and Care for Hand-Block Printed Cotton", linking to /blogs/journal/how-to-care-for-hand-block-printed-cotton. Nothing else in the post changed. Read back and confirmed the post is still published.

## SEO re-check (22 Nov 2026)
Checked all 61 products, 24 collections, the pages and the blog posts.
- **Fixed:** 6 new photos on the 3 cotton tunics (olive green, off-white & brown, off-white & black) had no alt text and generic "Gemini_Generated_Image" file names. They now have descriptive alt text and file names (…-2/-3-kala-kari.png).
- **Fixed:** 3 search descriptions were slightly over 160 characters: Festive & Wedding Wear collection (165 → 155), Kurti vs Kurta vs Tunic post (163 → 151), gift guide post (164 → 158).
- **OK, no change:** every product has a unique SEO title and description; all other images have alt text; the occasion collections are published; the Size Exchange form page is hidden from search on purpose (seo.hidden); the diwali-sale collection stays unpublished and redirected.

## SEO re-check (26 Nov 2026)
- Products, collections and posts changed since 22 Nov (3 cotton tunics, Chocolate grid co-ord set, Festive & Wedding collection, Ajrakh post, care guide, 2 scheduled posts): all have SEO titles, descriptions and image alt text. No change needed.
- All 18 products named in the 6 Dec gift guide still have the same prices and are in stock and active.

## SKU fix (3 Dec 2026)
- Chocolate Hand-Embroidered Grid Co-Ord Set: the XL size added on 23 Nov had copied the 3XL SKU. Changed it to KK-HC-2PC-007-XL. Both sizes now have their own SKU, 1 in stock each, weight 0.6 kg.
- Inventory snapshot: 61 products, 187 SKUs (174 in stock, 13 sold out), 177 pieces.
- **Size names unified (3 Dec):** "XXL" changed to "2XL" on 6 products: white, maroon and black mul cotton pants, Rich Red Chanderi shirt, Off-White Chanderi 3-piece, Folk-Art Mustard co-ord. The Size option is linked to Shopify's standard size list (shopify.size), so each value was re-linked to the existing "2XL" entry. SKUs renamed to match (…-2XL). Stock, prices and variant IDs unchanged. Duplicate-SKU check: all 187 SKUs unique.

## Featured collection (4 Dec 2026)
- Moved the Handcrafted Rayon 2-Piece Suit (bestseller, in 3 of 4 orders) from position 14 to position 1 in the Featured collection. The homepage "Handpicked for you" Featured tab shows the first 12, so the suit now appears there. Sidekick's suggestions to re-enable the WELCOME10 homepage banner (the offer is already in the top bar and the Welcome Edit) and to add the suit to New In (it isn't new) were not followed.

## Jewellery & Accessories category (11 Dec 2026)
- Created 2 smart collections, **not published** (hidden until the 13 Dec launch):
  - **Jewellery & Accessories** (/collections/jewellery-accessories): products tagged "Jewellery & Accessories". Main category for lanyards and future handmade/oxidised jewellery.
  - **Phone Lanyards** (/collections/lanyards): product type "Lanyards". First sub-category; future ones (Earrings, Necklaces, Oxidised Jewellery…) follow the same pattern.
  - Both have an SEO title, description and intro text. Cover images to be added from the lanyard photos.
- Planned: 4 lanyard products (titles from the reels chat), SKUs KK-AC-LNY-001…004, menu item "Accessories" at launch. Waiting for prices, stock, photos and launch time.
- **Product 1 created (11 Dec, DRAFT):** Ivory Hand-Braided Cotton Phone Lanyard (/products/ivory-hand-braided-cotton-phone-lanyard), ₹300, SKU KK-AC-LNY-001, 0.05 kg, inventory not tracked, type Lanyards, tags incl. "Jewellery & Accessories" and "New Arrivals". 3 photos (crossbody on model, with phone, hanging) uploaded as optimised JPGs with descriptive file names and alt text. Description, SEO title and meta description set. Single colour (Ivory): the owner chose not to offer the 23 yarn colours as options. Both new collections now use lanyard photos as cover images. The smart collections had not yet picked up the draft product at the time of writing; check again at launch.
- **Product 2 created (11 Dec, DRAFT):** Pearl & Rainbow Clay Flower Beaded Phone Lanyard (/products/pearl-rainbow-clay-flower-beaded-phone-lanyard), ₹350, SKU KK-AC-LNY-002, 0.05 kg, not tracked, type Lanyards, same tags. 3 photos (worn crossbody with pink block-print kurti, full length, with phone) with alt text; description, SEO title and description.
- **Product 3 created (11 Dec, DRAFT):** Taupe & White Braided Phone Lanyard with Jute Flower (/products/taupe-white-braided-phone-lanyard-with-jute-flower), Rs 350, SKU KK-AC-LNY-003, 0.08 kg, 3 photos.
- **Product 4 created (11 Dec, DRAFT):** Classic Ivory Faux Pearl Phone Lanyard with Silver Clasp (/products/classic-ivory-faux-pearl-phone-lanyard-with-silver-clasp), Rs 350, SKU KK-AC-LNY-004, 0.06 kg, 4 photos.
- Product 1 photo order fixed: crossbody photo moved to first position.
- **Launch scheduled (11 Dec):** the 4 lanyards set to ACTIVE (still unpublished) and scheduled to publish on Online Store at 13 Dec 23:59 IST (18:29Z), together with the Jewellery & Accessories and Phone Lanyards collections (each now has 4 products). Reminder trig_014RpkKYKUPWZYWkUu3hzcR9 fires at launch to add the Accessories menu item and verify.
- **Homepage theme copy "Kala Kari - Lanyards Launch" (11 Dec, gid 139508973776, UNPUBLISHED):** duplicated from live "Shop by Style Fix". Added (a) a first slideshow slide "Handmade phone lanyards, hands-free and pretty." (lanyard 1 crossbody photo, buttons to /collections/lanyards and /collections/jewellery-accessories; slideshow max_blocks raised 5 to 6); (b) a 4th New In reel "New: phone lanyards" from the lanyards collection (reels grid now uses one column per reel, max_blocks 3 to 4; New In heading now "New dresses, tops & phone lanyards."); (c) a 7th Shop by style tile "Accessories" (lanyard 2 photo, links to jewellery-accessories), shown double-width when there are 7 tiles so rows end evenly. Owner publishes it after the 13 Dec 23:59 launch.
- **Accessory product layout (11 Dec):** new template templates/product.accessory.json in the "Kala Kari - Lanyards Launch" theme copy, made from product.json with the size-exchange note and the "Easy size exchange" trust icon removed, and "Complete the look" changed to "Pair it with another lanyard" (lanyards collection, 3 items, same type allowed, no pinned pants). The 4 lanyards now use templateSuffix "accessory"; until that theme is published they fall back to the normal product layout.
- **Minimum order Rs 600 (12 Dec, in "Kala Kari - Lanyards Launch" theme copy):** cart page and cart drawer (snippets/cart-summary.liquid) disable Checkout and hide express checkout buttons when the cart total is under Rs 600, with a note "Minimum order value is Rs 600. Add Rs X more to check out."; the phone bag bar (snippets/kk-cart-bar.liquid) shows "Add Rs X more" and links to the bag instead of checkout; "Buy it now" (blocks/accelerated-checkout.liquid) is hidden on products priced under Rs 600. Theme-level only: a direct checkout link can still bypass it; a checkout validation app would enforce it fully.
- **Changed to a small order fee instead of a hard minimum (12 Dec):** LIVE: India market delivery (market-driven shipping) changed from flat "Standard Delivery" Rs 99 to a value-based "Standard Delivery": Rs 0-599.99 = Rs 199 (Rs 99 + Rs 100 small order fee), Rs 600+ = Rs 99, same 3-5 day transit; old flat-rate option deleted. The General delivery profile got matching conditions (only used if market-driven shipping is turned off). Theme copy "Kala Kari - Lanyards Launch": checkout is no longer blocked; cart/drawer note now says "A Rs 100 small order fee applies to orders under Rs 600. Add Rs X more to avoid it. You can still check out now."; phone bag bar says "Add Rs X more to skip the Rs 100 small order fee" and keeps Checkout; Buy it now restored to the original file.

## Small order fee in shipping info (12 Dec 2026)
- Page /pages/shipping-policy: added a "Shipping charges" section (table: ₹600+ = ₹99; under ₹600 = ₹199 incl. ₹100 small order fee; international shown at checkout) and removed the old "charges shown at checkout" line from Tracking. Live.
- Shop policy SHIPPING_POLICY (/policies/shipping-policy) could not be updated: the app lacks the write_legal_policies scope. Owner to paste the "Shipping charges" paragraph in Settings > Policies.

## Fix: products showing out of stock (12 Dec 2026)
- Cause: the value-based "Standard Delivery" option created on the India market (DeliveryValueBasedOptionDefinition/602351239376) had no origin location, so the Orchid Heaven location could not ship to India and the storefront treated stock as unavailable. Product stock in admin was correct throughout.
- Fix: marketUpdate added origin location gid://shopify/Location/75845697744 to its rate group; includedLocations now shows "E/4/13, Orchid Heaven". Rates unchanged (under 600 = 199, 600+ = 99).
- Also noted: the owner published "Kala Kari - Lanyards Launch" (now MAIN) before the 13 Dec launch.
- **Pre-launch homepage (12 Dec):** made theme "Kala Kari - Before Lanyards" (gid 139514577104), a copy of the live "Lanyards Launch" with the lanyard slide (s_lanyards), lanyard reel (reel_lanyards) and Accessories tile (st7) disabled and the New In heading back to "New dresses, tunics & short tops." index.json checksum f43eb1d2... verified. Owner to publish it now and re-publish "Lanyards Launch" at the 13 Dec 23:59 launch; launch reminder updated.

## Health check (12 Dec 2026)
- All 65 products ACTIVE; 61 clothing products on Online Store with photos, SEO, descriptions, weights; no zero prices, negative stock or duplicate SKUs; every product has at least one size in stock.
- Fixed: Olive Green Jaipuri Print 2-Piece Suit Set, size M (added later) had no SKU; set KK-JP-2PC-002-M.
- Shipping: India-only (shipsToCountries = IN). Rates verified (under 600 = 199, 600+ = 99, origin Orchid Heaven). Removed the "orders outside India" sentence from /pages/shipping-policy since the store does not ship abroad.
- Menus, collections (24 live, 2 lanyard ones scheduled), discounts (WELCOME10 active; NAV10 and Diwali expired) checked OK.

## Lanyards launch (13 Dec 2026, 23:59 IST)
- Verified: all 4 lanyard products and the Jewellery & Accessories and Phone Lanyards collections are published on Online Store (4 products each).
- Main menu: added "Accessories" (/collections/jewellery-accessories) with children "Jewellery & Accessories" and "Phone Lanyards" (/collections/lanyards), between Occasion and Shop All. All existing items kept.
- Theme: "Kala Kari - Before Lanyards" is still MAIN; "Kala Kari - Lanyards Launch" unchanged (index.json 02c67ac8...). Owner asked to publish "Lanyards Launch" now.
- Owner published "Kala Kari - Lanyards Launch" (now MAIN). Verified homepage (index.json 02c67ac8...), accessory product template, cart notes; all 4 lanyards use template "accessory" and are available for sale.

## Health check after launch (14 Dec 2026)
- Live theme "Kala Kari - Lanyards Launch"; shipping rate active with Orchid Heaven origin; all live collections have products (diwali-sale intentionally hidden).
- 4 products were deleted by the owner on 12 Dec: Ajrakh Handblock Print Silk Long Kurti with Kutchi Work, Ivory Sleeveless Mul Cotton Kurta Set, Black and White Cotton Co-Ord Set, Ivory and Red Jaipuri Handblock Print 2-Piece Suit Set. Added 301 redirects: to /collections/kutchi-work, /collections/mul-cotton, /collections/co-ord-sets, /collections/jaipuri-prints. Still named and linked in 6 blog posts (co-ord styling, office wear x2, Ajrakh, care guide, gift guide, winter layering).
- New sizes added 12 Dec had no SKU; set: KK-KT-KUR-001-XL/-2XL, KK-CK-KUR-001-L, KK-CK-KUR-002-2XL, KK-HC-TUN-003-XL, KK-ML-PNT-001-S. No duplicates.
- Updated 6 blog posts to replace the deleted products with in-stock ones: co-ord styling (off-white deer-motif co-ord), office wear (black sleeveless co-ord; olive green Jaipuri 2-piece), Ajrakh (Kutchi patchwork long shrug), care guide (olive green Jaipuri 2-piece), winter layering (black sleeveless co-ord), gift guide (removed the Ajrakh silk kurti item). Verified no post links to a deleted product.
- 14 Dec: main menu Accessories child "Jewellery & Accessories" renamed to "All Accessories" (same link /collections/jewellery-accessories). Other items unchanged.
- 14 Dec: owner chose to remove the "All Accessories" child for now; Accessories menu now has only "Phone Lanyards". The Accessories heading still links to /collections/jewellery-accessories. Re-add an "All Accessories" child when jewellery is added.
- 14 Dec health check: 61 products live (57 clothing + 4 lanyards), no duplicate SKUs, all with stock in at least one size. Fixed: Cream Jamdani Silk Deer Motif 3-Piece Suit Set new 2XL size had no SKU, set KK-JD-3PC-002-2XL. Theme, shipping rate, collections, WELCOME10 OK. 20 Dec post (short-kurti-with-jeans) links only to live products; it is the last scheduled post.

## Weekly blog posts scheduled, round 2 (14 Dec 2026)
Sundays 10:00 IST (04:30Z), each with SEO title/description, cover image, tags and links to in-stock products, collections and other posts:
- 27 Dec: new-year-party-ethnic-outfit-ideas
- 3 Jan: how-to-wear-a-phone-lanyard
- 10 Jan: uttarayan-makar-sankranti-outfit-ideas
- 17 Jan: republic-day-outfit-ideas
- 14 Dec health check: all 61 products clean; fixed wrong product link in republic-day-outfit-ideas (mustard-pure-mul-... -> mustard-mul-cotton-paisley-embroidered-3-piece-suit-set). Shipping rates, theme, discounts OK.

## New product (14 Dec 2026)
- Coffee Brown Jaipuri Handblock Print Cotton 3-Piece Suit Set (gid 8553781788880), 6XL only, Rs 1,800, stock 1, SKU KK-JP-3PC-015-6XL, 0.8 kg. 3 photos (webp->jpg, alt text), SEO title/description, linked size option, published to Online Store, POS, Facebook & Instagram, Google. Collections: new-arrivals (first), jaipuri-prints (added to hand-picked sources), 3-piece-dresses, office-wear, everyday-cotton (automatic).
- Green Bandhani Leheriya Print Chanderi Long Shirt with Inner Slip (gid 8553782739152), M/L/XL/2XL, Rs 1,300, 1 each, SKUs KK-CH-SHT-002-M/L/XL/2XL, 0.4 kg. 3 photos with alt text, SEO, linked sizes, published to 4 channels. Collections: new-arrivals (hand-picked), tunics-shirts-shrugs, chanderi, pair-with, office-wear, everyday-cotton (automatic).
- Maroon Hand-Block Print Cotton Sleeveless Long Kurti with Detachable Sleeves (gid 8553783460048), S/L/XL, Rs 999, 1 each, SKUs KK-HB-KUR-001-S/L/XL, 0.4 kg. 4 photos with alt text, SEO, linked sizes, published to 4 channels. Collections: new-arrivals (hand-picked) plus automatic kurtis, cotton-kurtis, long-kurtis, office-wear.
- **14 Dec:** new product Brown Hand-Printed Chanderi Shirt with Coin Details (/products/brown-hand-printed-chanderi-shirt-coin-details), M & 2XL, Rs 999 (owner changed from 1,099), 1 each, SKUs KK-CH-SHT-003-M/2XL, 0.3 kg, 4 photos with alt text, SEO title/description. Collections: new-arrivals, tunics-shirts-shrugs, chanderi, pair-with, office-wear, under-1000. Published to Online Store, POS, Facebook & Instagram, Google.
- **14 Dec:** new product Black Cotton Lace Trim Co-Ord Set (/products/black-cotton-lace-trim-co-ord-set), size L, Rs 1,600, stock 1, SKU KK-HC-2PC-009-L, 0.6 kg, type 2-Piece Sets, 3 photos with alt text, SEO title/description. Collections: new-arrivals, 2-piece-sets, co-ord-sets, office-wear, everyday-cotton. Published to Online Store, POS, Facebook & Instagram, Google.
- **14 Dec:** new product White & Pink Lucknowi Chikankari Mul Cotton Long Kurti (/products/white-pink-lucknowi-chikankari-mul-cotton-long-kurti), size XL, Rs 2,100, stock 1, SKU KK-CK-KUR-005-XL, 0.4 kg, type Kurtis, craft Lucknowi Chikankari + Hand Embroidery, 5 photos with alt text, SEO title/description; pants not included (links to white mul pants). Collections: new-arrivals, chikankari (manual add), kurtis, mul-cotton, cotton-kurtis, long-kurtis, office-wear, everyday-cotton. Published to Online Store, POS, Facebook & Instagram, Google.
- **14 Dec:** new product Green & Indigo Ajrakh Handblock Print Cotton Long Kurti (/products/green-indigo-ajrakh-handblock-print-cotton-long-kurti), L & XL, Rs 1,100, 1 each, SKUs KK-KT-KUR-003-L/XL, 0.4 kg, type Kurtis, craft Ajrakh + Handblock Print + Kutchi Work, 5 photos with alt text, SEO title/description; pants not included (links to white mul pants). Collections: new-arrivals and kutchi-work (manual adds), plus tag/type rules. Published to Online Store, POS, Facebook & Instagram, Google.
- **14 Dec health check (2):** 68 products all active, in stock, SEO/photos/alt/SKUs/weights complete, no duplicate SKUs. Fixed: Pearl & Rainbow lanyard SEO description was 162 chars, shortened to 158. Collections none empty; menus and blog links OK; 17 posts published, 5 scheduled; shipping 199/99 active; WELCOME10 active; MAIN theme "Kala Kari - Lanyards Launch".

## Latest Drop on homepage (14 Dec 2026)
- New hand-picked collection "Latest Drop" (/collections/latest-drop, id 423753285840, sort newest first) with the 7 products added on 14 Dec; SEO title/description and cover image (Ajrakh kurti); published to Online Store, Facebook & Instagram, Google.
- Theme copy "Kala Kari - Latest Drop" (139536171216), duplicated from MAIN "Lanyards Launch". templates/index.json: new first slide s_latest (Ajrakh kurti, "Shop the latest drop") replacing s_new; new first New In reel reel_latest (latest-drop, 8) replacing reel_dresses; New In heading "Our latest drop, just landed." (theme limits: 6 slides, 4 reels). Verified uploaded file and 7 products in collection. Awaiting owner publish.
- **14 Dec:** owner published "Kala Kari - Latest Drop". New theme copy "Kala Kari - New Photos & Film Picks" (139536269520): Shop by style Kurtis tile -> white & pink chikankari kurti photo, 2-Piece Sets tile -> black lace co-ord rooftop photo (both "New pieces in"); Jaipuri Hand-Block craft photo -> coffee brown Jaipuri 3-piece; brand film section now has a product strip under the video (new snippet kk-film-pick) showing Latest Drop (7, tag New) then Lanyards (4, tag Lanyard), with links to both collections. Verified all 3 files by checksum. Awaiting owner publish.
- **14 Dec:** owner published "Kala Kari - New Photos & Film Picks" (MAIN). Verified index.json, kk-film.liquid and kk-film-pick.liquid match uploaded checksums.
- **14 Dec:** owner wanted the brand film video itself changed, not a product row. New theme copy "Kala Kari - New Brand Film" (139537383632): kk-film.liquid back to the original (product row removed; unused snippets/kk-film-pick.liquid left in theme since file deletes are blocked); film now points to new video Kalakari_film_web_v4.mp4 (Shopify Video 39309009846480, 37.25 s). The old "The Collection" scene (25.0-29.1 s) is replaced by "The Latest Drop" (7 new pieces) and "New · Phone Lanyards" (4 lanyards) in the same style; music spliced once at 27.9 s (2.75 s repeat on the beat) so the ending stays in sync. Caption: "Chikankari, Jaipuri & Kutchi craft · the latest drop · original score". Source and scene script in shopify/videos/. Awaiting owner publish.
- **14 Dec:** owner published "Kala Kari - New Brand Film" (MAIN). Verified index.json (8550af06...) and kk-film.liquid (original, ed52e528...) match.
- **15 Dec:** new product Red Ajrakh Handblock Print Cotton Long Kurti (/products/red-ajrakh-handblock-print-cotton-long-kurti, gid 8555173085392), M/L/XL/2XL, 1 each, Rs 1,100, SKUs KK-KT-KUR-004-M/L/XL/2XL, 0.4 kg, 4 photos (plain front first, close-up, back, seated) with alt text; SEO title/description; published to Online Store, POS, Facebook & Instagram, Google; added to new-arrivals, kutchi-work and latest-drop (rule collections pick it up automatically).
- **15 Dec:** new product Black Handblock Print Cotton Short Top with Tassel Tie (/products/black-handblock-print-cotton-short-top-tassel-tie, gid 8555175313616), L, 1 piece, Rs 850, SKU KK-HB-TUN-001-L, 0.3 kg, type Tunics, 4 photos (front, seated, close-up, back) with alt text; SEO title/description; published to Online Store, POS, Facebook & Instagram, Google; added to new-arrivals and latest-drop (rule collections tunics, short-kurtis, everyday-cotton, under-1000 etc. pending). Red Ajrakh kurti confirmed in all 8 collections.
- **15 Dec:** new product Wine Zigzag Handblock Print Cotton Strappy Top (/products/wine-zigzag-handblock-print-cotton-strappy-top, gid 8555179638992), XL x1, Rs 750, SKU KK-HB-TUN-002-XL, 0.25 kg, type Tunics, 4 photos with alt text, SEO title/description. Published to Online Store, POS, Facebook & Instagram, Google. Added to New Arrivals and Latest Drop; rule-based collections pending.
- **15 Dec:** new product Coral Pink Lucknowi Chikankari Cotton Short Kurti (/products/coral-pink-lucknowi-chikankari-cotton-short-kurti, gid 8555183341776), S/M x1 each, Rs 1,500, SKUs KK-CK-KUR-006-S/M, 0.3 kg, type Kurtis, 5 photos with alt text, SEO title/description. Published to all 4 channels. Added to New Arrivals, Chikankari, Latest Drop; rule-based collections pending.
- **15 Dec:** added Fuchsia Pink colour to the chikankari short kurti (gid 8555183341776): new Colour option (Coral Pink, Fuchsia Pink) before Size; Fuchsia S/M/L/2XL x1 each, Rs 1,500, SKUs KK-CK-KUR-006-FP-*, 5 photos with alt text. Coral SKUs renamed to KK-CK-KUR-006-CP-S/M. Each variant has its colour front photo. Product renamed "Lucknowi Chikankari Cotton Short Kurti", handle lucknowi-chikankari-cotton-short-kurti with redirect from the old coral handle; SEO title/description and description cover both colours. Still in all 8 collections.
- **15 Dec:** homepage "Shop every new piece" grid shortened from 16 to 8 products (kk_new_in grid_limit 16 -> 8). Made in theme copy "Kala Kari - Shorter New Grid" (139549999312); index.json checksum 2fd38311... verified. Awaiting owner publish.
- **15 Dec:** owner published "Kala Kari - Shorter New Grid" (MAIN); index.json checksum verified.
- **15 Dec SEO/site check:** 72 active products all OK (stock, price, photos+alt, SKUs unique, weights). Fixed: Pearl & Rainbow lanyard had lost its SEO title (side effect of the 14 Dec description-only seo update) -> restored. Collection SEO refreshed: chikankari and kurtis now say long and short kurtis (kurtis title "Handcrafted Kurtis for Women: Long & Short | Kala Kari"); jewellery-accessories description shortened to 150 chars. Collections none empty, menus OK, 22 blog posts with no broken product/collection links, delivery rate active, WELCOME10 active.

## Prices ending in 99 + small order fee limit ₹500 (15 Dec 2026)
- All product prices lowered by ₹1 so they end in 99/49 (e.g. 1500 → 1499, 350 → 349, 1050 → 1049); Yellow Jaipuri 2080 → 2099. Two products already at ₹999 left as is. All 72 verified.
- 7 product SEO descriptions with "Rs X" updated to new prices (title passed too).
- Blog "ethnic-wear-gifts-for-her-under-2000": all item prices updated; Wine Chikankari (₹999) moved into "Under ₹1,000".
- Small order fee limit changed ₹600 → ₹500 (owner asked for 500): India market value-based rates (₹199 up to 499.99, ₹99 from 500), backup delivery profile conditions, Shipping Policy page text.
- Theme copy "Kala Kari - Fee Under 500" (139550228688): cart-summary.liquid kk_min_order 50000 (md5 a9412c47...). Published by owner (23 Dec); verified live.
- Owner still to update Settings → Policies → Shipping policy text (₹600 → ₹500).
- Owner published "Kala Kari - Fee Under 500" (MAIN, 139550228688). Verified cart-summary.liquid a9412c47... and index.json unchanged.
- **15 Dec:** Navy Blue colour added to Lucknowi Chikankari Cotton Short Kurti (8555183341776): L and 3XL, 1 each, Rs 1,499, SKUs KK-CK-KUR-006-NB-L/3XL, 0.3 kg, 5 photos (variant image MediaImage 39314335826128). 3XL size value added (linked). Description and SEO updated to 3 colours, sizes S to 3XL.
- **15 Dec:** new product Maroon Patchwork Yoke Jaipuri Handblock Print Cotton 3-Piece Suit Set (8555553620176, /products/maroon-patchwork-yoke-jaipuri-handblock-cotton-3-piece-suit-set), L and 2XL x1, Rs 1,999, SKUs KK-JP-3PC-016-L/2XL, 0.8 kg, 4 photos. Collections: new-arrivals, latest-drop, jaipuri-prints (manual) + 3-piece-dresses, office-wear, festive-wedding-wear (auto). Published to all 4 channels.
- **15 Dec:** Maroon Patchwork Yoke Jaipuri 3-Piece Suit Set: L stock raised from 1 to 2 (owner has one more piece). 2XL stays 1. Verified L=2, 2XL=1.
- **15 Dec:** Olive Green colour added to the patchwork yoke suit (Product 8555553620176): Colour option (Maroon, Olive Green), Olive Green / L 1 pc, SKU KK-JP-3PC-016-OG-L, Rs 1,999, 4 photos. Maroon SKUs renamed MR-L / MR-2XL. Title now "Patchwork Yoke Handblock Print Cotton 3-Piece Suit Set", handle patchwork-yoke-handblock-print-cotton-3-piece-suit-set (redirect from old handle). Description and SEO cover both colours.
- **15 Dec:** Rust Red colour added to the patchwork yoke suit (Product 8555553620176): sizes M, L, XL, 2XL, 1 pc each, SKUs KK-JP-3PC-016-RR-M/L/XL/2XL, Rs 1,999, 4 photos. New size values M and XL. Colour order now Rust Red, Maroon, Olive Green so the size buttons read M, L, XL, 2XL (Shopify derives value order from variant order). Description and SEO cover 3 colours. Added craft Hand Embroidery + Kutchi Work, tags, and the kutchi-work collection. Total stock 8.
- **15 Dec:** Owner corrected: the rust red yoke is Jaipuri, not Kutchi. Description, photo alt text and craft metafield now say Jaipuri; removed the Kutchi Work tag and the kutchi-work collection. Hand Embroidery kept. SEO title unchanged.
- **15 Dec:** new product Teal Blue Jaipuri Angrakha Cotton 3-Piece Suit Set (Product 8555672600784, /products/teal-blue-jaipuri-angrakha-cotton-3-piece-suit-set), Rs 1,999, sizes M, L, 3XL 1 pc each, SKUs KK-JP-3PC-017-M/L/3XL, 0.8 kg, 4 photos, SEO set, published to 4 channels, in new-arrivals, latest-drop, jaipuri-prints (automatic collections to follow).
- **15 Dec audit:** 74 active products, no missing SEO/alt/SKU/weight/stock, no duplicate SKUs or titles, all prices end 99/49. Fixed: patchwork suit SEO description was 170 chars, shortened to fit 160 (title kept). Collections none empty, menus and 22 blog posts have no broken links, WELCOME10 active, live theme "Kala Kari - Fee Under 500".
- **15 Dec:** homepage New In section: "Shop every new piece" grid hidden (show_grid false) because it repeated the reels; intro shortened to "Tap through our newest handcrafted pieces, then tap any look to shop it." Uploaded to theme copy "Kala Kari - Reels Only" (139551736016), index.json md5 4005c25c verified. Published by owner (23 Dec); verified live.
- **15 Dec:** owner published "Kala Kari - Reels Only" (MAIN, 139551736016). Verified index.json 4005c25c and cart-summary a9412c47 (fee under 500 note) match.
- **15 Dec SEO/website check:** (1) Pair With collection claimed "under Rs 1,000" but includes the Rs 1,299 green Chanderi shirt; intro rewritten (longer, "from Rs 499"), SEO title/description updated. (2) Size Exchange Request page had no SEO title/description; added. (3) BUG: phone cart bar (snippets/kk-cart-bar.liquid) still used the old Rs 600 small-order limit; changed to 50000 (Rs 500). Uploaded to theme copy "Kala Kari - Cart Bar 500" (139551768784), md5 637cdeed verified. Owner to publish. All other collections, pages and 22 blog posts have SEO title, description and image alt.
- **15 Dec:** owner published "Kala Kari - Cart Bar 500" (MAIN, 139551768784). Verified kk-cart-bar 637cdeed, cart-summary a9412c47, index.json 4005c25c.
- **15 Dec:** new product Mustard Jaipuri Embroidered Cotton 3-Piece Suit Set (/products/mustard-jaipuri-embroidered-cotton-3-piece-suit-set), M/XL 1 each, Rs 1,999, SKUs KK-JP-3PC-018-M/XL, 5 photos, published to 4 channels, in all 6 collections (verified).
- **15 Dec:** mustard suit: added tags Festive Wear, Office Wear, 3 Piece Suit, Ethnic Wear, Cotton Ethnic Wear, Indian Wear (match other suits) so automatic Office Wear and Festive & Wedding Wear collections include it. Owner confirmed 1 per size.
- **15 Dec:** mustard suit: added size L (KK-JP-3PC-018-L, 1 piece, Rs 1,999), sizes reordered M/L/XL, SEO description updated. Now in all 6 collections (office-wear and festive-wedding-wear picked it up after the tag fix).
- **15 Dec:** new product Pink Jaipuri Embroidered Cotton 3-Piece Suit Set (/products/pink-jaipuri-embroidered-cotton-3-piece-suit-set), M/L 1 each, Rs 1,999, SKUs KK-JP-3PC-019-M/L, 4 photos, published to 4 channels, tags incl. Office Wear + Festive Wear, in all 6 collections (verified).
- **15 Dec:** Sage Green colour added to the pink Jaipuri suit (owner: "just another color of last product"). Colour option Sage Green/Pink; Sage S+L 1 each (KK-JP-3PC-019-SG-S/L), pink SKUs renamed PK-M/PK-L. Variants reordered (Sage S, Pink M, Pink L, Sage L) so sizes read S/M/L. 4 sage photos added. Renamed to "Jaipuri Embroidered Cotton 3-Piece Suit Set", handle jaipuri-embroidered-cotton-3-piece-suit-set, redirect from pink handle. Description and SEO cover both colours. Total stock 4.
- **15 Dec audit (2):** 76 products. Fixed size button order on 23 products via productVariantsBulkReorder (sizes were in the order they were added, e.g. L, M, 2XL): ajrakh kali flair, lime/maroon/navy chikankari long kurtis, rayon 2pc, designer red 3pc, indigo co-ord, royal blue leheriya, yellow/baby pink/maroon striped/classic black/navy jaipuri 3pc, olive jaipuri 2pc, maroon-olive jaipuri 3pc, black collared 2pc, wine chikankari short kurti, olive and off-white/brown tunics, kutchi shrug, white mul pants, chocolate co-ord, teal angrakha. Teal angrakha: owner-added 2XL had no SKU, set KK-JP-3PC-017-2XL; SEO description now lists M, L, 2XL, 3XL. Collections (none empty), menus, 22 articles (no broken links), offers all OK.
- **15 Dec Google/thumbnail audit:** all 76 products: SEO prices, sizes and colours match real data; no duplicate SEO titles/descriptions; every thumbnail has alt; colour variants each link to a photo of that colour. Fixed: option "Color" renamed "Colour" on rani pink chikankari 2pc, pastel pink rayon 2pc, maroon-olive jaipuri 3pc (now consistent with the 3 newer multi-colour products, so collection filters show one Colour group). Alt text now names the colour on rani pink thumbnail and both rayon photos (rayon alts were "view 2/3", now view 1/2). Not changed: 38 SEO titles are 61-68 chars (Google may cut "| Kala Kari"), 3 handles have an extra word vs title.
- **15 Dec:** owner approved shortening long Google titles. 37 product SEO titles over 60 chars now <=60: mostly "| Kala Kari Creations" -> "| Kala Kari"; manual trims on 10 (e.g. Rani Pink chikankari 2pc now names the colour; "Jaipuri Embroidered 3-Piece Suit, Pink & Sage"). SEO descriptions resent unchanged. Verified all 76 titles <=60.
- **15 Dec:** wrote abandoned checkout and new-arrivals email copy (shopify/email-copy.md) for the owner to paste into Shopify Email. Store data: 17 abandoned checkouts so far, 10 customers, 2 subscribed to email marketing. Shopify API does not expose whether the abandoned-checkout automation is on, or let me create Shopify Email campaigns, so owner sets these up.

## 16 Dec 2026 — Made in India / Vocal for Local / Secure Payments band
- New theme copy "Kala Kari - Made in India Footer" (139558191312), duplicated from live "Kala Kari - Cart Bar 500". Published by owner on 16 Dec 2026 (verified live).
- New section `sections/kk-proud-badges.liquid` added to the footer group, above the footer, so it shows on every page:
  - Made in India: "Handcrafted in Lucknow, Jaipur & Kutch" (spinning-wheel icon)
  - Vocal for Local: "Support Indian artisans" (hand icon)
  - 100% Secure Payments: "UPI, cards, net banking & wallets" (lock icon)
  - Row of payment logos (UPI, Visa, Mastercard, RuPay, net banking, Paytm, Google Pay, Amazon Pay, Amex, plus any other enabled method)
- Generic line icons only: no national flag, emblem or government "Make in India" logo.
- Homepage: the old "100% Secure Payments" strip (kk_payments) is disabled because the new band replaces it (avoids showing it twice).
- Cart: a small "🔒 100% secure payments · Handcrafted in India" line under the Checkout button (snippets/cart-summary.liquid).
- Footer social links (Facebook, Instagram) kept as on live.

## 16 Dec 2026 — Homepage reels: no repeated products
- Owner noticed "Latest drop" and "New 3-piece suit sets" reels showed the same suits (both drew the newest pieces from new-arrivals).
- `sections/kk-new-in.liquid`: reels now remember what earlier reels showed and skip it, so each product appears in only one reel.
- `templates/index.json`: reel titles changed to "More 3-piece suit sets" and "More tunics & short tops". Latest drop and lanyards unchanged.
- Result: Latest drop = 15 newest pieces; 3-piece reel = older suits (Coffee Brown, Beige & Dusty Pink Mul Chanderi, Indigo Dabu, Jamdani silks, etc.); tops reel = Pink Jaipuri top, Denim balloon top, Coffee pintuck tunic, Maroon mirror tunic.
- Theme "Kala Kari - No Repeat Reels" (139558420688) published by owner on 16 Dec 2026 (verified live).

## 16 Dec 2026 — Colour data for filters (Myntra-style Colour filter)
- Owner installed Search & Discovery and added the Size filter.
- Product colour (`shopify.color-pattern`, Shopify's standard Colour field used by filters and Google) now set on all clothing products:
  - 15 newer products had none: added (e.g. Teal angrakha → Teal; Sage/Pink suit → Sage Green + Pink; chikankari short kurti → Coral Pink, Fuchsia Pink, Navy; patchwork suit → Rust, Maroon, Olive Green; Kutchi shirt → Rust, Black, Blue from its description).
  - 23 products listed patterns as colours ("Floral", "Geometric", "Striped", "Animal"): patterns removed so only real colours show in the filter.
  - Rani Pink chikankari 2pc left unchanged (its colour is linked to its Colour option).
  - Phone lanyards: skipped (no product category, and colour filter is for clothing).
- New colour entries: Teal, Sage Green, Coral Pink, Fuchsia Pink.
- Swatch shades corrected so dots look like the fabric: Maroon, Olive Green, Rani Pink, Sky Blue, Navy, Lime Green, Dusty Pink, Pink, Red, Ocean Green, Green, Indigo, Blue, Mustard, Wine, Cream, Off White, Ivory.
- `sections/kk-collection.liquid`: colour filter options now show a round dot in the real shade next to the name. Theme "Kala Kari - Colour Filter Dots" (139560911056) published by owner on 16 Dec 2026 (verified live). Owner asked to switch S&D Colour filter source from the Colour product option to the Color category metafield.
- Confirmed (owner screenshot): Search & Discovery filters = Availability, Price, Size (product option), Color (category metafield). Colour filter now covers all clothing products with swatch dots.

## 16 Dec 2026 — New product: Pink Rose Embroidered Jaipuri Cotton 3-Piece Suit Set
- Product 8557372571856, /products/pink-rose-embroidered-jaipuri-cotton-3-piece-suit-set. Rs 1,999. Sizes M, XL, 2XL (1 each, confirmed by owner; verified in all 6 collections). SKUs KK-JP-3PC-020-M/XL/2XL, 0.8 kg.
- 4 photos (front, walking, seated, neckline close-up) with descriptive alt text. Colour data: Pink + Red (for the Colour filter).
- SEO title "Pink Rose Embroidered Jaipuri Cotton 3-Piece Suit | Kala Kari" (60 chars); description lists sizes and price.
- Published to Online Store, POS, Facebook & Instagram, Google. Added to New Arrivals, Latest Drop, Jaipuri Prints; automatic collections (3-piece-dresses, office-wear, festive-wedding-wear) pick it up from tags.

## 16 Dec 2026 — New product: White & Pink Embroidered Jaipuri Cotton 3-Piece Suit Set
- Product 8557377290448, /products/white-pink-embroidered-jaipuri-cotton-3-piece-suit-set. Rs 1,699. Sizes L, XL (1 each, confirmed by owner; verified in all 6 collections). SKUs KK-JP-3PC-021-L/XL, 0.8 kg.
- 4 photos (front, walking, seated, neckline close-up) with alt text. Colour data: White + Pink.
- SEO title "White & Pink Embroidered Jaipuri Cotton Suit Set | Kala Kari" (59 chars).
- Published to Online Store, POS, Facebook & Instagram, Google. Added to New Arrivals, Latest Drop, Jaipuri Prints; automatic collections via tags.

## 2026-12-16 — New product: Sky Blue Embroidered Jaipuri Cotton 3-Piece Suit Set
- Product 8557396852944, handle sky-blue-embroidered-jaipuri-cotton-3-piece-suit-set, Rs 1,699
- Size 3XL (SKU KK-JP-3PC-022-3XL), 1 piece (confirmed by owner)
- Colour Sky Blue + White; 4 photos with alt text; SEO title/description set
- Description links to the White & Pink colourway; in 6 collections (verified)
- Owner asked to merge Sky Blue into the White & Pink suit as a colour option instead of a separate product:
  - Product 8557377290448 now has options Colour (White & Pink, Sky Blue) + Size; new variant Sky Blue / 3XL (KK-JP-3PC-022-3XL, Rs 1,699, 1 piece)
  - 4 Sky Blue photos added; each colour's variant opens on its own front photo
  - Title -> "Thread Embroidered Jaipuri Cotton 3-Piece Suit Set" (handle unchanged); description, SEO, colour filter (White, Pink, Sky Blue) and Plus Size tag updated
  - Separate Sky Blue product 8557396852944 deleted; its URL redirects to the merged product

## 2026-12-16 — Fix: photo not changing when picking a colour
- Cause: picking a colour that doesn't come in the currently selected size (e.g. Olive Green while M selected) left no matching variant, so the photo/price stayed on the old colour. Product photo data was fine on all 7 colour-option products.
- Fix: new snippets/kk-variant-fix.liquid (rendered from kk-low-stock.liquid) switches the size to the nearest available one for that colour before the theme updates.
- Uploaded to duplicate theme "Kala Kari - Colour Photo Fix" (139561205968), checksums verified; published by owner and confirmed live.

## 2026-12-16 — New product: Teal Elephant Embroidered Jaipuri Cotton 3-Piece Suit Set
- Product 8557416677584, handle teal-elephant-embroidered-jaipuri-cotton-3-piece-suit-set, Rs 1,999
- Sizes M, XL, 2XL (SKUs KK-JP-3PC-023-M/XL/2XL), 1 each (confirmed by owner)
- Colour Teal; 4 photos with alt text; SEO title/description set; in all 6 collections (verified)

## 2026-12-16 — New product: Maroon Bandhani Print Jaipuri Cotton 3-Piece Suit Set
- Product 8557442924752, handle maroon-bandhani-print-jaipuri-cotton-3-piece-suit-set, Rs 1,999
- Sizes M, L, 2XL (SKUs KK-JP-3PC-024-M/L/2XL), 1 each (confirmed by owner)
- Colour Maroon; 4 photos with alt text; SEO title/description set; in all 6 collections (verified)

## 2026-12-16 — New product: Rust Mirror Work Sleeveless Jaipuri Cotton 3-Piece Suit Set
- Product 8557445120208, handle rust-mirror-work-sleeveless-jaipuri-cotton-3-piece-suit-set, Rs 1,999
- Sizes XL, 2XL (SKUs KK-JP-3PC-025-XL/2XL), 1 each (confirmed by owner)
- Colour Rust + Black; 4 photos with alt text; SEO title/description set; in all 6 collections (verified)

## 2026-12-16 — New product: Pink Pintuck Embroidered Jaipuri Cotton 3-Piece Suit Set
- Product 8557447938256, handle pink-pintuck-embroidered-jaipuri-cotton-3-piece-suit-set, Rs 1,499
- Size XL (SKU KK-JP-3PC-026-XL), 1 piece (confirmed by owner)
- Colour Pink; 4 photos with alt text; SEO title/description set; in all 6 collections (verified)
- Added "Maroon & Cream Zig-Zag Print Jaipuri Cotton Co-Ord Set" (8557454754000, handle maroon-cream-zigzag-print-jaipuri-cotton-co-ord-set): sleeveless kurta + pants, size M, ₹1,299, SKU KK-JP-2PC-006-M, 1 piece (confirmed by owner). 4 photos with alt text, colour Maroon + Cream, published to all 4 channels; in 7 collections (new-arrivals, latest-drop, jaipuri-prints, 2-piece-sets, co-ord-sets, office-wear, everyday-cotton).
- Added "Teal Floral Buta Print Jaipuri Cotton Co-Ord Set with Mirror Work" (8557472383184, handle teal-floral-buta-print-jaipuri-cotton-co-ord-set): sleeveless kurta (mirror work, shoulder tie tassels, back tie belt) + pants, size XL, ₹1,299, SKU KK-JP-2PC-007-XL, 1 piece (confirmed by owner). 4 photos with alt text, colour Teal, published to all 4 channels; in 7 collections (new-arrivals, latest-drop, jaipuri-prints, 2-piece-sets, co-ord-sets, office-wear, everyday-cotton).
- Added "Wine Cross-Stitch Embroidered Jaipuri Cotton Co-Ord Set" (8557709590736, handle wine-cross-stitch-embroidered-jaipuri-cotton-co-ord-set): flared kurta with embroidered yoke, keyhole neck, pockets + pants, size M, ₹1,599, SKU KK-JP-2PC-008-M, 1 piece (confirmed by owner). 4 photos with alt text, colour Wine, craft Hand Embroidery, published to all 4 channels; in 7 collections (new-arrivals, latest-drop, jaipuri-prints, 2-piece-sets, co-ord-sets, office-wear, everyday-cotton).
- Added "Pink Dotted Floral Print Jaipuri Cotton Co-Ord Set" (8557869367504, handle pink-dotted-floral-print-jaipuri-cotton-co-ord-set): V-neck kurta + lace-hem pants, sizes M, L, ₹1,299, SKU KK-JP-2PC-009, 1 per size (confirmed by owner). 4 photos with alt text, colour Pink, published to all 4 channels; in 7 collections (new-arrivals, latest-drop, jaipuri-prints, 2-piece-sets, co-ord-sets, office-wear, everyday-cotton).
- Added "Black Cutwork Jaipuri Cotton Co-Ord Set with Mirror Work" (8557887258832, handle black-cutwork-mirror-work-jaipuri-cotton-co-ord-set): cutwork kurta with mirror-work V-neck + black pants, size L, ₹999, SKU KK-JP-2PC-010-L, 1 piece (confirmed by owner). 4 photos with alt text, colour Black, craft Mirror Work + Hand Embroidery, published to all 4 channels; in 8 collections (new-arrivals, latest-drop, jaipuri-prints, 2-piece-sets, co-ord-sets, office-wear, everyday-cotton, under-1000).
- Owner request: set price to ₹799 on 5 co-ord sets (Pink Dotted Floral, Black Cutwork, Wine Cross-Stitch, Maroon Zig-Zag, Teal Floral Buta), all variants; no compare-at price. Google descriptions updated to say ₹799. All 5 now also in under-1000 (automatic).
- Added "Dusty Pink Pearl Pintuck Embroidered Jaipuri Mul Cotton 3-Piece Suit" (8557916520656, handle dusty-pink-pearl-pintuck-embroidered-jaipuri-mul-cotton-3-piece-suit): kurta + pants + scalloped dupatta, sizes 4XL, 5XL, ₹1,999, SKU KK-JP-3PC-027, 1 per size (confirmed by owner). 4 photos with alt text, colour Dusty Pink, fabric Mul Cotton, published to all 4 channels; in 7 collections (new-arrivals, latest-drop, jaipuri-prints, 3-piece-dresses, mul-cotton, office-wear, festive-wedding-wear).
- Added "Teal Green Hand-Embroidered Jaipuri Cotton Co-Ord Set with Crochet Lace" (8557920354512, handle teal-green-hand-embroidered-crochet-lace-jaipuri-cotton-co-ord-set): embroidered kurta with pearls, lace keyhole neck, asymmetric crochet-lace hem + pants, size XL, ₹799, SKU KK-JP-2PC-011-XL, 1 piece (confirmed by owner). 4 photos with alt text, colour Teal + Green, craft Hand Embroidery, published to all 4 channels; in 8 collections (new-arrivals, latest-drop, jaipuri-prints, 2-piece-sets, co-ord-sets, office-wear, everyday-cotton, under-1000).

## 2026-12-16 — New product: Grey Geometric Print Jaipuri Cotton Co-Ord Set with Collar
- Product 8557927366864, handle grey-geometric-print-jaipuri-cotton-co-ord-set, ₹799, size L, SKU KK-JP-2PC-012-L, 1 piece (confirmed by owner)
- 4 photos (front, seated, back, collar detail), colour grey + white, craft Jaipuri Print + Handblock Print
- Published to Online Store, POS, Facebook & Instagram, Google; added to new-arrivals, latest-drop, jaipuri-prints

## 2026-12-16 — New product: Pink Bold Floral Print Jaipuri Cotton Co-Ord Set with Tassel
- Product 8558151368912, handle pink-bold-floral-print-jaipuri-cotton-co-ord-set, ₹799, size 2XL, SKU KK-JP-2PC-013-2XL, 1 piece (confirmed by owner)
- 4 photos (front, back, seated, neckline detail), colour rani-pink + cream, craft Jaipuri Print + Handblock Print + Mirror Work
- Published to Online Store, POS, Facebook & Instagram, Google; added to new-arrivals, latest-drop, jaipuri-prints

## 2026-12-16 — New product: Pink & Purple Leheriya Jaipuri Cotton Co-Ord Set
- Product 8558166540496, handle pink-purple-leheriya-jaipuri-cotton-co-ord-set, ₹799, size M, SKU KK-JP-2PC-014-M, 1 piece (confirmed by owner)
- 4 photos (front, doorway, back, button detail), colour rani-pink + lavender, craft Leheriya + Jaipuri Print + Hand Embroidery
- Published to Online Store, POS, Facebook & Instagram, Google; added to new-arrivals, latest-drop, jaipuri-prints

## 2026-12-16 — New product: Lime Green Ikat Print Jaipuri Cotton Co-Ord Set
- Product 8558176764112, handle lime-green-ikat-print-jaipuri-cotton-co-ord-set, ₹799, size M, SKU KK-JP-2PC-015-M, 1 piece (confirmed by owner)
- 4 photos (front, back, seated, neckline detail), colour lime-green + blue, craft Jaipuri Print + Handblock Print
- Published to Online Store, POS, Facebook & Instagram, Google; added to new-arrivals, latest-drop, jaipuri-prints

## 2026-12-16 — New product: Pink & Plum Floral Print Jaipuri Cotton Co-Ord Set
- Product 8558183612624, handle pink-plum-floral-print-jaipuri-cotton-co-ord-set, ₹799, size 3XL, SKU KK-JP-2PC-016-3XL, 1 piece (confirmed by owner)
- 4 photos (front, back, seated, neckline detail), colour pastel-pink + wine, craft Jaipuri Print, tagged Plus Size
- Published to Online Store, POS, Facebook & Instagram, Google; added to new-arrivals, latest-drop, jaipuri-prints

## 2026-12-16 — New product: Teal Botanical Print Jaipuri Cotton Co-Ord Set with Collar
- Product 8558194098384, handle teal-botanical-print-jaipuri-cotton-co-ord-set, ₹799, size M, SKU KK-JP-2PC-017-M, 1 piece (confirmed by owner)
- 4 photos (front, back, seated, collar detail), colour teal + cream, craft Jaipuri Print
- Published to Online Store, POS, Facebook & Instagram, Google; added to new-arrivals, latest-drop, jaipuri-prints
- Added "Pink Floral Sleeveless Jaipuri Cotton Co-Ord Set" (pink-floral-sleeveless-jaipuri-cotton-co-ord-set), ₹799, size M, KK-JP-2PC-018-M, 1 piece (confirmed by owner). Colours pink + white; crafts Jaipuri Print, Handblock Print; 4 photos; published to 4 channels; added to new-arrivals, latest-drop, jaipuri-prints.
- Added "Navy Floral Print Jaipuri Cotton Co-Ord Set with Shirt Collar" (navy-floral-print-jaipuri-cotton-co-ord-set-shirt-collar), ₹799, size 2XL, KK-JP-2PC-019-2XL, 1 piece (confirmed by owner). Colours navy + red; crafts Jaipuri Print, Handblock Print; Plus Size tag; 4 photos; published to 4 channels; added to new-arrivals, latest-drop, jaipuri-prints.
- Added "White & Blue Rose Print Jaipuri Cotton Co-Ord Set" (white-blue-rose-print-jaipuri-cotton-co-ord-set), ₹799, size 2XL, KK-JP-2PC-020-2XL, 1 piece (confirmed by owner). Colours white + blue; craft Jaipuri Print; Plus Size tag; 4 photos; published to 4 channels; added to new-arrivals, latest-drop, jaipuri-prints.
- Added "Red & White Chevron Print Jaipuri Cotton Co-Ord Set with Collar" (red-white-chevron-print-jaipuri-cotton-co-ord-set), ₹799, size 2XL, KK-JP-2PC-021-2XL, 1 piece (confirmed by owner). Colours red + white; craft Jaipuri Print; Plus Size tag; 4 photos; published to 4 channels; added to new-arrivals, latest-drop, jaipuri-prints.
- Created new size metaobject XS (shopify--size, gid://shopify/Metaobject/128145260752, taxonomy value 17086) — store had no XS before.
- Added "Olive Geometric Print Jaipuri Cotton Shirt Co-Ord Set" (olive-geometric-print-jaipuri-cotton-shirt-co-ord-set), ₹799, size XS, KK-JP-2PC-022-XS, 1 piece (confirmed by owner). Colours olive-green + mustard; crafts Jaipuri Print, Handblock Print; 4 photos; published to 4 channels; added to new-arrivals, latest-drop, jaipuri-prints.
- Added "Rust Self-Stripe Jaipuri Cotton Co-Ord Set" (rust-self-stripe-jaipuri-cotton-co-ord-set), ₹799, size XL, KK-JP-2PC-023-XL, 1 piece (confirmed by owner). Colour rust; craft Jaipuri Print; Plus Size tag; 4 photos; published to 4 channels; added to new-arrivals, latest-drop, jaipuri-prints.
- Added "Sage Dotted Leaf Print Jaipuri Cotton Co-Ord Set with Collar" (sage-dotted-leaf-print-jaipuri-cotton-co-ord-set), ₹799, size S, KK-JP-2PC-024-S, 1 piece (confirmed by owner). Colours sage-green + black; crafts Jaipuri Print, Handblock Print; 4 photos; published to 4 channels; added to new-arrivals, latest-drop, jaipuri-prints.

## Added: Cream Palm Print Embroidered Jaipuri Cotton Co-Ord Set (2026-12-17)
- Product 8560049717456, handle cream-palm-print-embroidered-jaipuri-cotton-co-ord-set, ₹799, size XL
- SKU KK-JP-2PC-025-XL, 1 piece (confirmed by owner)
- Colours off-white + sage-green; crafts Jaipuri Print, Hand Embroidery; Plus Size tag
- 4 photos (front, back, seated, detail) with alt text; published to Online Store, POS, Facebook & Instagram, Google
- Added to new-arrivals, latest-drop, jaipuri-prints

## Added: Ivory & Pink Tribal Motif Print Jaipuri Cotton Co-Ord Set (2026-12-17)
- Product 8560068198608, handle ivory-pink-tribal-motif-print-jaipuri-cotton-co-ord-set, ₹799, size M
- SKU KK-JP-2PC-026-M, 1 piece (confirmed by owner)
- Colours off-white + fuchsia-pink; crafts Jaipuri Print, Handblock Print
- 4 photos (front, back, seated, detail) with alt text; published to Online Store, POS, Facebook & Instagram, Google
- Added to new-arrivals, latest-drop, jaipuri-prints

## Added: Cream Ikat Print Jaipuri Cotton Co-Ord Set with Lace Neckline (2026-12-17)
- Product 8560077930704, handle cream-ikat-print-jaipuri-cotton-co-ord-set, ₹799, size S
- SKU KK-JP-2PC-027-S, 1 piece (confirmed by owner)
- Colours cream + rani-pink; craft Jaipuri Print
- 4 photos (front, back, seated, detail) with alt text; published to Online Store, POS, Facebook & Instagram, Google
- Added to new-arrivals, latest-drop, jaipuri-prints

## Colour option added: Rust on Tribal Motif Print Co-Ord Set (2026-12-17)
- Owner chose to add the rust version as a Colour option on product 8560068198608 (not a separate product)
- Added Colour option (Ivory & Pink, Rust) before Size; new variant Rust / M, SKU KK-JP-2PC-028-M, ₹799, 1 piece (confirmed by owner)
- 4 rust photos added with alt text; each colour's variant linked to its own front photo
- Title renamed to "Tribal Motif Print Jaipuri Cotton Co-Ord Set" (handle unchanged); description, SEO, tags (Rust) and colour filter (rust added) updated

## Added: Wine Polka Dot Jaipuri Cotton Shirt Co-Ord Set (2026-12-17)
- Product 8560085860560, handle wine-polka-dot-jaipuri-cotton-shirt-co-ord-set, ₹799, size 3XL
- SKU KK-JP-2PC-029-3XL, 1 piece (confirmed by owner)
- Colours wine + white; craft Jaipuri Print; Plus Size tag
- 4 photos (front, back, seated, detail) with alt text; published to Online Store, POS, Facebook & Instagram, Google
- Added to new-arrivals, latest-drop, jaipuri-prints

## Added: Peach Watercolour Floral Jaipuri Cotton Co-Ord Set with Lapel Collar (2026-12-17)
- Product 8560094216400, handle peach-watercolour-floral-jaipuri-cotton-co-ord-set, ₹799, size XL
- SKU KK-JP-2PC-030-XL, 1 piece (confirmed by owner)
- Colours coral-pink + pink; craft Jaipuri Print; Plus Size tag
- 4 photos (front, back, seated, detail) with alt text; published to Online Store, POS, Facebook & Instagram, Google
- Added to new-arrivals, latest-drop, jaipuri-prints

## Added: Lemon Yellow Floral Jaipuri Cotton Co-Ord Set with Mirror Work Collar (2026-12-17)
- Product 8560108994768, handle lemon-yellow-floral-mirror-collar-jaipuri-cotton-co-ord-set, ₹799, size M
- SKU KK-JP-2PC-031-M, 1 piece (confirmed by owner)
- Colours yellow + pink; crafts Jaipuri Print, Mirror Work
- 4 photos (front, back, seated, detail) with alt text; published to Online Store, POS, Facebook & Instagram, Google
- Added to new-arrivals, latest-drop, jaipuri-prints

## Welcome offer hero banner (2026-12-17)
- WELCOME10 minimum lowered ₹999 → ₹799 (live, owner approved).
- New section `kk-hero-offer` (big "10% OFF on your first order" banner, copy-code button, Shop now link that applies WELCOME10) in theme copy "Kala Kari - Welcome Hero Banner" (139574280400, unpublished):
  - Homepage: full-size banner at the very top, above the slideshow.
  - All collection pages incl. Shop All: compact banner above the cover.
  - Not on product pages.
  - Photos (owner: use the costliest pieces, no ₹799 products): Mustard Mul Chanderi Embroidered 3-Piece (₹2,699) + Rani Pink Lucknowi Chikankari 2-Piece (₹2,449).
- Same theme copy: header offer bar, announcement, homepage Welcome Edit and old offer banner text changed ₹999 → ₹799.
- Blog post "Handcrafted Ethnic Wear Gifts for Her Under ₹2,000": WELCOME10 minimum text ₹999 → ₹799 (live, owner approved).
- Owner to preview and publish the theme copy.

## Offer moved into the homepage slideshow (2026-12-17)
- Owner published "Kala Kari - Welcome Hero Banner" (now live).
- Owner asked for the 10% OFF banner to be one of the sliding slides instead of a separate banner.
- New theme copy "Kala Kari - Offer Slide" (139574444240, unpublished):
  - `kk-slideshow` gets a new "Offer slide (10% OFF)" block type (same design: 2 photos + maroon panel, copy-code button, Shop now applies WELCOME10). max_blocks 6 → 8.
  - Homepage: offer is slide 1 (then latest drop, lanyards, tops, etc.); separate top banner removed from the homepage.
  - Collection pages keep the compact banner (they have no slideshow).
- Owner to preview and publish.

## Offer slide fixes (2026-12-17)
- Owner published "Kala Kari - Offer Slide" (live). Reported: heads cut on collection banner, homepage slides not auto-rotating, wanted effects on the offer slide. Also confirmed photos = 2 costliest products (Mustard Chanderi ₹2,699, Rani Pink Chikankari ₹2,449) — already in place.
- New theme copy "Kala Kari - Offer Slide Fixes" (139574575312, unpublished):
  - Heads cut: `style: 'object-position: ' | append: focal` inside image_tag doesn't work in Liquid (filters can't be chained inside filter arguments), so photos were centre-cropped. Now pre-assigned `pos_style` → photos anchored at the top. Fixed in both kk-hero-offer and the slideshow offer slide; zoom effects anchored at top too.
  - Auto-slide: slideshow now starts rotating on page load (every 6 s), no longer waits for a scroll/mouse move and no longer pauses on hover. Pauses only when the browser tab is hidden.
  - Offer slide effects: photo slow zoom, label drops in, "10" pops in then shimmers gold, % OFF slides in, text/buttons fade up, code box glows, Shop now shine sweep, twinkling gold stars. Disabled for reduced-motion users.
  - Collection banner: shimmering number, button shine, gentle photo zoom.
  - Phone: fixed a colour line where photo fades into the panel.
- WELCOME10 re-checked: ACTIVE, minimum ₹799.

## Site audit fixes (17 Dec 2026)
- Collections diwali-sale, under-1000, jewellery-accessories: WELCOME10 minimum in description changed ₹999 → ₹799.
- Short Kurtis collection SEO title shortened to "Short Kurtis for Women – Cotton & Chikankari | Kala Kari".
- 4 phone lanyards: category set to Mobile Phone Lanyards & Straps; colour filter set (Ivory braided → ivory; Classic pearl → ivory; Pearl & Rainbow → white + pink; Taupe & White → beige + white).
- Added Google titles (≤60 chars) to 5 co-ord sets that had none: Black Cutwork, Maroon & Cream Zig-Zag, Pink Dotted Floral, Teal Floral Buta, Wine Cross-Stitch.
- Shortened 4 Google titles over 60 chars: Navy Floral, Pink Rose 3-Piece, White & Blue Rose, Pink & Plum Floral.
- Olive Geometric co-ord meta description trimmed to 158 chars.
- Note: updating seo.title alone clears seo.description in the API; always send both. Descriptions were restored from the audit copy and verified.
- Optional items 5–7 (owner approved):
  - Collection "Handpicked Favourites" address changed /collections/diwali-sale → /collections/handpicked-favourites; existing redirect from /collections/diwali-sale now points to the new address (was /collections/all). No menus, pages or posts linked the old address.
  - Longer descriptions (~70 words) for New Arrivals, Featured and Handpicked Favourites.
  - Product titles shortened: "Maroon Block Print Sleeveless Long Kurti with Detachable Sleeves" (was 76 chars) and "Teal Green Embroidered Jaipuri Cotton Co-Ord Set with Crochet Lace" (was 71). Product web addresses unchanged.

## Menu clean-up (21 Dec 2026)
- Removed "Tunics" and "Dresses" from the footer menu (shown on every page) and from Main menu > Shop All, per owner: "Tunics" repeated "Tunics, Shirts & Shrugs" (all 9 tunics are already in it) and "Dresses" was confusing next to "3-Piece Suit Sets". The two items in the old Dresses collection (Denim Button-Front Midi Dress, Light Grey Chambray Smocked-Back Midi Dress) are still listed under Kurtis.
- The /collections/tunics and /collections/dresses pages still exist but are no longer linked from the menus. Homepage sections already link only to 3-piece-dresses and tunics-shirts-shrugs.
- Retired the old pages (owner: keep 3-Piece Suit Sets and Tunics, Shirts & Shrugs). Unpublishing is blocked through the API, so instead: Dresses collection handle → dresses-retired, Tunics → tunics-retired, both marked hidden from search engines (seo.hidden = 1). Redirects added: /collections/dresses → /collections/3-piece-dresses, /collections/tunics → /collections/tunics-shirts-shrugs. To remove them fully, delete the two "retired" collections in Shopify admin (the redirects keep working).

## Removed Shiprocket name (23 Dec 2026)
- Owner ships through other private couriers too. Replaced "through our shipping partner Shiprocket (and its network of courier companies)" with "through trusted courier partners" on the Shipping Policy page and FAQs page (live). Theme, products, collections and blog posts checked: no other mentions.
- Shopify built-in Shipping policy (checkout): owner made the same edit; verified 23 Dec, no policy mentions Shiprocket. Local copies in policies/shipping-policy.txt and POLICIES-to-paste.md updated.

## Site check (23 Dec 2026)
- Checked: 108 active products (SEO, photos, alt text, categories, colours, prices, SKUs, stock), 27 collections, 22 blog posts (incl. 4 scheduled), 8 pages, menus, policies. Blog prices match live prices; all product/blog/page links resolve.
- Fixed links still pointing at retired /collections/tunics and /collections/dresses (redirects would have sent "Dresses" to 3-piece suits):
  - Blog: "Kurti vs Kurta vs Tunic" and "How to Wear a Short Kurti with Jeans" → /collections/tunics-shirts-shrugs ("Shop tunics & tops").
  - Collections: Kurtis (removed Dresses from "Shop by style"), Tunics, Shirts & Shrugs ("Shop by style" now Short Kurtis · Long Kurtis · Pants), Short Kurtis and Everyday Cotton (tunic links → tunics-shirts-shrugs).
- Short Kurtis meta description was blank (lost in the 17 Dec SEO-title change): restored.
- Shortened 4 collection Google titles to ≤60 chars: Jaipuri Prints, Long Kurtis, Pair With, Latest Drop (descriptions resent unchanged).
- Not changed (owner decision): 6 products still have only 2 photos.

## India-only shipping (23 Dec 2026)
- Added "We currently ship only within India; international shipping is not available yet." to the Shipping Policy page and the FAQs "Where do you ship?" answer (live), and to local policy copies.
- Deleted the unused "International" delivery zone (28 countries, ₹1,800) from the General shipping profile. Only the Domestic India zone remains (₹99 / ₹199). Note: the shop uses market-driven shipping and India is the only active market, so checkout was already India-only.
- Checkout Shipping policy: owner added the same sentence; verified 23 Dec.

## SEO fixes (23 Dec)
- Homepage H1: already present (hidden, in sections/header.liquid) — no change needed.
- Size Guide page: added XS row (bust 32, waist 26, hip 34, shoulder 13 in). SEO title now "Size Guide for Kurtis & Suit Sets (XS to 6XL) | Kala Kari"; meta now says XS to 6XL.
- Blog "How to Choose Your Kurti Size" meta: M to 3XL → XS to 6XL. Blog "Kurti Styles for Body Shapes": "S to 6XL (34 to 50 in bust)" → "XS to 6XL (32 to 50 in bust)".
- Shortened SEO titles to ≤60 chars ("| Kala Kari"): Shipping Policy, Our Story, FAQs pages; Chikankari Care, Jaipur Block Printing, Office Wear, Winter Kurtis posts.
- Theme copy "Kala Kari - SEO Heading & XS Size" (139651776720): snippets/kk-size-chart.liquid adds XS to the product-page size chart. Published by owner (23 Dec); verified live.

## Discounts clean-up (23 Dec)
- Deleted expired discounts at owner request: Navratri NAV10 (code) and Diwali Dhamaka Sale 20% (automatic). WELCOME10 remains active.

## SEO tweaks (25 Dec)
- Mul Cotton collection image: black pants → Baby Pink Pure Mul Cotton Floral Print Anarkali 3-Piece Suit Set photo (alt: "Mul cotton suit sets for women - baby pink pure mul cotton floral print Anarkali 3-piece suit set").
- Featured collection (421902581968) hidden from search engines (seo.hidden=1) to avoid near-duplicate with Handpicked Favourites. Still works on the homepage and by link.

## 25 Dec 2026 – New Year Gift Fest on the website (theme "Kala Kari - New Year Gift Offer", published by owner 25 Dec)
- Discount "New Year Gift Fest" (free lanyard on ₹2,000+, 26 Dec–31 Jan): added 3-Piece Suit Sets, 2-Piece Sets, Tunics/Shirts/Shrugs, Pants, Chanderi and Co-Ord Sets to the "customer buys" collections so all clothing counts towards ₹2,000.
- Homepage 10% OFF slide: same slide, label switches to "New Year Gift Fest" from 26 Dec to 31 Jan and shows a gift strip "Free gift · Till 31 Jan – A handmade phone lanyard free on orders of ₹2,000 & above" (links to Lanyards). Fine print now "On orders of ₹799 & above · Once per customer". Gift strip hides itself after 31 Jan.
- Top bar (all pages): one bar only. Until 25 Dec midnight: WELCOME10 bar. 26 Dec–31 Jan: "New Year Gift Fest – 10% off on ₹799 & above + a free lanyard on ₹2,000 & above · Use code WELCOME10". From 1 Feb: WELCOME10 bar again (no end date).
- Announcement line reworded to "₹799 & above".

## 25 Dec 2026 – Hide "New here?" announcement during Gift Fest (theme "Kala Kari - Gift Fest Clean Top Bar", published by owner 25 Dec)
- sections/kk-announce.liquid: each rotating message can now have optional "Hide from" / "Hide until" dates.
- Message a1 ("New here? Get 10% off… WELCOME10") hidden 26 Dec 00:00 – 31 Jan 23:59 IST, since the Gift Fest top bar already shows WELCOME10. It comes back automatically on 1 Feb. The other 3 messages keep rotating.

## 25 Dec 2026 – Gift Fest: blog lines, cart reminder, lanyard page note
- Scheduled blog posts (New Year 27 Dec, Phone Lanyard 3 Jan, Uttarayan 10 Jan, Republic Day 17 Jan): added a "New Year Gift Fest" line after the intro (free lanyard on ₹2,000 & above till 31 Jan, add one to the cart). Still scheduled for the same dates; SEO descriptions unchanged.
- Theme copy "Kala Kari - Gift Fest Cart Reminder" (published by owner 25 Dec; live check OK):
  - New snippets/kk-gift-progress.liquid, shown in cart page and cart drawer (via snippets/cart-summary.liquid), 26 Dec–31 Jan only. Clothing under ₹2,000: "Add ₹X more of clothing to get a handmade lanyard free" + progress bar. ₹2,000+ without a lanyard: "You've unlocked a free handmade lanyard! Add one to your cart →". With a lanyard: "Your free lanyard is in the cart. It becomes free at checkout." Lanyards don't count towards ₹2,000.
  - Tested on the copy with the start date temporarily set to today: ₹799 cart → "Add Rs. 1,201 more"; + ₹2,449 suit → unlocked; + lanyard → "in the cart". Start date restored to 26 Dec 00:00 IST (checksum verified).
  - New blocks/kk-gift-note.liquid, added under the price on the 4 lanyard product pages (templates/product.accessory.json): "New Year Gift Fest – This lanyard is free with orders of ₹2,000 & above till 31 Jan…", dated 26 Dec–31 Jan.

## 26 Dec 2026 – Gift Fest: "one lanyard" wording
- Owner reminder: only ONE lanyard (customer's choice of the 4) is free on ₹2,000+. Discount already set that way (1 item, 100% off, once per order, the 4 lanyards).
- Lanyard blog post (3 Jan): "any one of our handmade lanyards is free… Choose your favourite of the four… One free lanyard per order; any extra lanyards are charged as usual." Still scheduled.
- New theme copy "Kala Kari - Gift Fest One Lanyard Wording" (139682021584; published by owner 26 Dec, live check OK):
  - Cart reminder: "get any one handmade lanyard free", "You've unlocked one free handmade lanyard!", and with 2+ lanyards: "One lanyard becomes free at checkout. The others are charged as usual."
  - Lanyard page note: "Get any one lanyard free with orders of ₹2,000 & above till 31 Jan. Just add your favourite to the cart along with your outfit. One free lanyard per order."
  - Tested in the copy with test carts (₹799, unlocked, 1 lanyard, 2 lanyards); all correct.

## 26 Dec 2026 – Theme library cleanup
- Owner removed all old theme copies (including the Gift Fest Cart Reminder backup). Only the live theme "Kala Kari - Gift Fest One Lanyard Wording" remains. Local copies of changed files stay in this repo.

## 28 Dec 2026 – Checkout required fields
- Owner set in Settings > Checkout: contact by email, full name required, address line 2 (flat/apartment) required, shipping phone required.
- Verified with a test checkout (no order): email, first/last name, address, apartment line, city, state, PIN code and phone all required.

## 28 Dec 2026 – Care guide links by craft (from Shopify insights email)
- Reviewed Shopify's "5 things worth doing" email. Skipped: Accessories link (collection is published with 4 lanyards, works), Jaipuri size charts (every product page already shows the size chart), payments trust block (disabled on purpose, replaced by newer band), artisan process section (disabled on purpose, overlaps craft regions/Our Story).
- Done: new theme copy "Kala Kari - Care Guide Links" (139707842768; published by owner 28 Dec, live check OK). New blocks/kk-care-text.liquid replaces the Care row text in templates/product.json. Chikankari products → Chikankari care guide; Jaipuri prints / Kutchi work → "How to Wash and Care for Hand-Block Printed Cotton"; other products (plain mul, Chanderi etc.) show the care text without a guide link (previously all linked to the Chikankari guide).
- Verified in the copy: Chikankari suit, Jaipuri co-ord, Ajrakh kurti, white mul pants all render correctly, no Liquid errors.

## 28 Dec 2026 – Sold-out product hidden
- Order #1007 sold the only Lime Green Ikat Print Jaipuri Cotton Co-Ord Set (M). Set to Draft (owner approved) and added 301 redirect /products/lime-green-ikat-print-jaipuri-cotton-co-ord-set → /collections/co-ord-sets. Active products: 107.

## 28 Dec 2026 – Lanyard prices unified
- Owner: all 4 lanyards ₹349. Ivory Hand-Braided Cotton Phone Lanyard changed ₹299 → ₹349 (others already ₹349). No product/blog/page text mentioned the old price. Theme still says "From ₹300" on the homepage lanyard tile and "from ₹300" on lanyard pages (pending owner OK for a theme copy).
- Theme copy "Kala Kari - Lanyard Price Text" (139709481168; published by owner 28 Dec, live check OK): homepage lanyard slide "From ₹300." → "₹349 each."; lanyard pages "Pair it with another lanyard" subheading "from ₹300" → "₹349 each". Diffed against live: only these 2 lines changed. Preview: no Liquid errors.

## 28 Dec 2026 – 2 new lanyards (drafts, waiting for photos)
- Created as DRAFT, ₹349, type Lanyards, accessory template, category Mobile Phone Lanyards & Straps, stock untracked, 0.06 kg, same tags as other lanyards:
  - Lily Bud Pearl Phone Lanyard (/products/lily-bud-pearl-phone-lanyard; renamed from Pink Lily Bud Faux Pearl Phone Lanyard), SKU KK-AC-LNY-005, gid 8581004361936.
  - Starfish Pearl Phone Lanyard (/products/starfish-pearl-phone-lanyard; renamed from Golden Starfish Faux Pearl Phone Lanyard), SKU KK-AC-LNY-006, gid 8581004460240.
- Descriptions, SEO titles and descriptions (≤160) set. No photos yet: I can't generate photos; owner to make them with the prompts in shopify/lanyard-photo-prompts.md.
- At launch: add photos + alt text, set Active, publish to sales channels, and add both to the New Year Gift Fest discount's free-lanyard product list (currently the 4 original lanyards).
- **Launched (28 Dec):** owner sent 8 photos (4 each). Uploaded as JPGs with descriptive file names and alt text (crossbody, with phone, full length, close-up). Both set ACTIVE and published to Online Store, Facebook & Instagram, Google & YouTube. Live check: both pages 200, no Liquid errors, ₹349, 4 photos each, both in /collections/lanyards (now 6 lanyards).
- New Year Gift Fest discount: owner said add both. Free-lanyard list now 6 products (still 1 per order, ends 31 Jan). Test carts (₹2,399 suit + 2× each new lanyard): one lanyard ₹0, the other ₹349, total ₹2,748. Correct.
- Blog "How to Wear a Phone Lanyard" (scheduled 3 Jan, date kept): "of the four" → "of the six"; added Starfish (holidays) and Lily Bud (pastel kurtis) lines and list items.

## 28 Dec 2026 – Wrist lanyards (new category, DRAFT until owner says launch)
- Created as DRAFT, ₹249 each (owner set ₹200 then corrected to ₹249), type "Wrist Lanyards", tag "Wrist Lanyard" (not "Lanyards", so they stay out of the phone-lanyard collection and Gift Fest), accessory template, stock untracked, 0.04 kg:
  - Green Seashell Pearl Braided Wrist Lanyard (/products/green-seashell-pearl-braided-wrist-lanyard), SKU KK-AC-WRL-001, gid 8581074878672.
  - Rainbow Bow Pearl Braided Wrist Lanyard (/products/rainbow-bow-pearl-braided-wrist-lanyard), SKU KK-AC-WRL-002, gid 8581074944208.
- Descriptions (phone / keys / pouch use), SEO title + description, 4 photos each with alt text (worn on wrist, with phone, full length, close-up).
- At launch: create "Wrist Lanyards" collection (product type = Wrist Lanyards) under Accessories menu; set ACTIVE + publish; the accessory template shows "Pair it with another lanyard" and the Gift Fest free-lanyard note, so give wrist lanyards their own template or hide the gift note for them (they are not in the free-gift offer).
- **Launched (28 Dec, owner: "launch the wrist lanyards now"):** both ACTIVE and published (Online Store, Facebook & Instagram, Google & YouTube). New smart collection "Wrist Lanyards" (/collections/wrist-lanyards, gid 424043839696, product type = Wrist Lanyards) with description, SEO and cover photo, published. Main menu: Accessories → Phone Lanyards, **Wrist Lanyards** (new). Jewellery & Accessories collection description + SEO now mention wrist lanyards.
- Theme copy "Kala Kari - Wrist Lanyards" (139710005456, from live Lanyard Price Text): new templates/product.wrist-lanyard.json (no Gift Fest note; "Pair it with another wrist lanyard", ₹249 each, from wrist-lanyards). Also fixed templates/product.accessory.json (phone lanyards) clothing text: "Fabric & craft / natural fabrics like cotton, mul and silk" → "Materials & craft" lanyard text; care → bead/cotton spot-clean; "Size exchange" row → "Returns": one size, damaged/incorrect within 48 hours (matches refund policy). Preview checked: no Liquid errors, wrist pages have no gift note. After owner publishes: set both wrist products' template to "wrist-lanyard".
- **Published (28 Dec):** owner published "Kala Kari - Wrist Lanyards". Both wrist products set to template "wrist-lanyard". Live check: wrist pages no gift note, "Pair it with another wrist lanyard", Materials & craft; phone lanyard pages keep gift note, new Materials/Care/Returns text, no clothing text; homepage, collection, cart no Liquid errors.

## 28 Dec 2026 – Site check after wrist lanyard launch
- 112 active products: all pass (≥2 photos with alt, SEO title/desc ≤160, category, SKU unique, price ends 49/99, weight, ≥2 collections; clothing in stock).
- 149 internal links on key pages: all 200 (only /buy and /discount/WELCOME10 redirect, as designed).
- 28 collections: none empty; fixed short-kurtis SEO description 161 → 158 chars ("Shipped" → "Ships"). handpicked-favourites unpublished (left as is).
- 22 blog posts: 19 live, 3 scheduled (3, 10, 17 Jan), all with cover image + alt.
- Suggested to owner: mention wrist lanyards on Phone Lanyards / New Arrivals collection text and in the 3 Jan lanyard blog post; homepage lanyard slide button for wrist lanyards (theme copy).

## 28 Dec 2026 – Wrist lanyard mentions (owner: "Add wrist mentions")
- Phone Lanyards collection: "Prefer it on your wrist? See our handmade wrist lanyards" link (replaces "more accessories coming soon").
- New Arrivals collection text: "handmade phone and wrist lanyards".
- Blog "How to Wear a Phone Lanyard" (scheduled 3 Jan): new "Bonus: wear it on your wrist" section linking both wrist lanyards (₹249, gift applies to phone lanyards only), list item "Quick errands and keys", "Shop wrist lanyards →" link; Gift Fest line now says "phone lanyards". Title kept "6 Stylish Ways".
- Theme copy "Kala Kari - Wrist Mentions" (139710169296) templates/index.json: lanyard slide → "Handmade lanyards," with ₹349 phone / ₹249 wrist text and 2nd button "Shop wrist lanyards"; homepage reel → "New: phone & wrist lanyards" from jewellery-accessories (8); Accessories tile note "New · Phone & wrist lanyards". Preview: 0 Liquid errors. Awaiting owner publish.
- **Published (28 Dec):** owner published "Kala Kari - Wrist Mentions". Live check: homepage shows "Shop wrist lanyards" button; wrist pages no gift note, phone lanyard pages keep it; 0 Liquid errors on /, product, /collections/all, /cart.

## 28 Dec 2026 – New product + category: Silver Bow Bag Charm (owner: "add this as a new product category under accessories section. price will be 199 rs")
- **Silver Bow Bag Charm** (/products/silver-bow-bag-charm, gid 8581154701520): ACTIVE, published Online Store / FB & IG / Google. Type "Bag Charms", category Apparel & Accessories > Handbag & Wallet Accessories > Keychains. ₹199, untracked stock, 0.03 kg. Tags Gift, Jewellery & Accessories, Bag Charm, Keychain, New Arrivals. Description doesn't call it handmade.
- 8 Colour options, SKUs KK-AC-BCH-001…008: Sky Blue Smiley, Red Heart, Brown Bone, Lilac Flower, Baby Pink, Green Shell, Hot Pink Shell, Yellow Shell. Each colour linked to the photo it appears in.
- 4 photos (bag: brown + baby pink; keys: sky blue + yellow; jeans/pouch: lilac + red; phone/tote: green + hot pink); Gemini corner sparkle cropped off (1472×1840, 4:5).
- New collection **Bag Charms** (/collections/bag-charms, gid 424044101840, type = Bag Charms), description + SEO + cover, published. Main menu Accessories → Phone Lanyards, Wrist Lanyards, **Bag Charms**. Jewellery & Accessories description/SEO updated (no longer says every accessory is handmade).
- Theme copy "Kala Kari - Bag Charms" (139710300368): new templates/product.bag-charm.json (no Gift Fest note, "Pair it with a lanyard" from jewellery-accessories, Materials/Care for metal charm, badge "Clips on in seconds" instead of "Handcrafted by artisans"); homepage Accessories tile "New · Lanyards & bag charms", reel "New: lanyards & bag charms". Preview: 0 Liquid errors. Product currently on accessory template; switch to bag-charm after publish.
- **Published (28 Dec):** owner published "Kala Kari - Bag Charms"; bag charm switched to template "bag-charm". Live check: bag charm page has no gift note, "Pair it with a lanyard", "Clips on in seconds"; homepage tile "Lanyards & bag charms"; phone lanyards keep gift note; 0 Liquid errors on product, home, collection, cart.

## 28 Dec 2026 – Gift guide: bow charms section
- Blog "Handcrafted Ethnic Wear Gifts for Her Under ₹2,000": new "Bow charms" section (owner: "keep it as bow charms only instead of small gifts") featuring the Silver Bow Bag Charm (₹199, 8 colours). Personality table row "Cute little extras → A silver bow bag charm"; footer link "Bow charms →" (/collections/bag-charms). An earlier "Small gifts under ₹500" version with lanyards was replaced.

## 28 Dec 2026 – Renamed "Silver Bow Bag Charm" → "Bow Bag Charm" (owner approved; avoids implying real silver)
- Title, handle /products/bow-bag-charm (301 from /products/silver-bow-bag-charm, checked), SEO title "Bow Bag Charm in 8 Colours | Kala Kari", description now "silver-tone bow". 4 photo alt texts renamed.
- Bag Charms + Jewellery & Accessories collection text/SEO, gift guide blog post (link + table row) updated; no "Silver Bow" left on live pages except Judge.me reviews app's hidden product name cache (updates on its own sync).

## 28 Dec 2026 – New products showcase (theme "Kala Kari - New Showcase", 139710365904 – published by owner 28 Dec, live check OK)
- Homepage slideshow: "Latest drop" slide now shows the new Jaipuri cotton co-ord sets (lemon yellow photo, "New Jaipuri co-ord sets, easy, breezy, everyday." ₹799, buttons Latest drop / All co-ord sets); new slide "A little bow for everything you carry." for Bow Bag Charms (₹199, 8 colours) after it. Order: offer, co-ords, bow charms, lanyards, tops, craft slides.
- Accessories tile on homepage now uses the bow charm photo.
- Announcement bar: new message "New: Bow Bag Charms in 8 colours, ₹199" → /collections/bag-charms.
- Shop / collection pages: "Jewellery & Accessories" added to the collection quick-links row.
- Cart page: "Our bestsellers" row replaced by "Add a little extra" showing accessories (bow charms, lanyards) – easy add-ons, helps reach ₹2,000 for the free lanyard.
- Preview checked: home, /collections/all, /collections/co-ord-sets, /cart – 0 Liquid errors.

## 28 Dec 2026 – SEO checker report (theme "Kala Kari - SEO Tags", 139710496976 – published by owner 28 Dec, live check OK)
- Checked each item on the live site:
  - robots.txt and sitemap.xml both exist (200); robots.txt lists the sitemap. The checker's bot gets 403 from Shopify's bot protection, so it reports them missing (false alarm).
  - Canonical tag was already on every page, split over several lines; now on one line so simple checkers can read it.
  - Encoding: the server already sends "charset=utf-8" in the HTTP header and the theme's first head tag is <meta charset>; Shopify inserts its own script above it, which can't be changed. No real problem.
  - Twitter/X card: added twitter:image + twitter:image:alt (same image as the Facebook/WhatsApp preview).
  - H1 (74 chars, warning only): left as is – no length limit for Google, and editing the 56KB header file isn't worth the risk.
- Preview checked on home, product, collection and blog post: canonical + twitter:image present, 0 Liquid errors.

## 28 Dec 2026 – Hindi & Tamil languages (owner chose)
- Added Hindi (hi) and Tamil (ta) to the store, UNPUBLISHED (hidden) until translated.
- Theme "Kala Kari - Language Switcher" (139710529744, unpublished): header language selector turned on (show_language). It only appears once a language is published.
- Owner steps: install free "Translate & Adapt" app → auto-translate Hindi and Tamil (free for 2 languages) → review key words → Settings → Languages → publish both → publish the Language Switcher theme.
- 28 Dec: owner auto-translated everything in Translate & Adapt (products, collections, menus, pages, blogs, theme). Added Hindi + Tamil to kalakaricreations.com (and myshopify domain) web presence → live at /hi/ and /ta/; hreflang tags present.
- Fixed: Hindi auto-translation turned the code WELCOME10 into "वेलकम10" in 6 theme settings (offer slide, top bars, shop page banner) → registered "WELCOME10" as the Hindi value. Tamil was fine.
- Language Switcher theme (139710529744) was copied before translating, so it lacks the 343 homepage/section translations → do NOT publish it. Owner turns on the language selector in the live theme instead (Customize → Header → Language selector).
- Instead of theme-editor steps: made fresh copy "Kala Kari - Languages" (139710595280) of the live theme AFTER translating (all 5,123 Hindi theme translations incl. fixed WELCOME10 copied) with header language selector on. Preview: selector shows हिन्दी / தமிழ், Hindi homepage slides translated, WELCOME10 correct, 0 errors. Published by owner 28 Dec, live check OK. "Language Switcher" (139710529744) is obsolete – can be deleted.

## Brand name fixed in Hindi & Tamil translations (Dec 2026)
- Replaced transliterated brand names (काला कारी, कला कारी, கலா கரி, etc.) with "Kala Kari" / "Kala Kari Creations" across Hindi and Tamil translations: product titles and SEO text, collections, pages (About, FAQ, Refund), policies, blog articles, homepage theme text, menu ("About Kala Kari").
- Cleaned junk/mistranslated words in Tamil text (e.g. சிகன்காரி spelling, broken words in the Featured collection).
- Kept the About page's Hindi line explaining the name's meaning (कलाकारी).
- Live check: /hi and /ta homepage, products, FAQ, refund, collections, blog all show 0 wrong spellings.
- Note: if English text changes later, Translate & Adapt may re-translate it; recheck the brand name then.
- Tamil title of Rust Self-Stripe co-ord set: "grey" (சாம்பல்) corrected to "rust" (துரு); English "sleeves" removed from Tamil SEO description.

## Homepage daily product shuffle (Dec 2026)
- New theme copy "Kala Kari - Daily Shuffle" (gid 139739529424), for the owner to publish.
- "Handpicked for you" tabs (Featured, Kurtis, 2-Piece Sets, 3-Piece Suit Sets): each tab now loads every in-stock piece in its collection (up to 50) and shows 12, in a new order each day.
- "Latest drop" reels (latest drop, 3-piece suits, tunics, accessories): each reel draws from up to 3x its size and shows a different set and order each day.
- The day changes at midnight India time. Everyone sees the same order all day. Sold-out pieces stay hidden as before.
- Tested on preview: no script errors, 12 cards per tab, 1 active frame per reel, the order differs on the next day and stays the same within a day.
- Published by owner; verified on the live homepage (no errors, shuffle works, same order all day).

## 2026-12-30 – Hindi/Tamil homepage text clean-up (live theme "Kala Kari - Daily Shuffle")
- Fixed 61 Hindi/Tamil homepage strings on the live theme via translationsRegister:
  - Tamil: "Kutchi" had been rendered as Kunchi/Kachi; Chikankari/Jaipuri spellings fixed; Kurtis was "கர்டிஸ்", now குர்திகள்; lanyards/bag charms had been mistranslated as "neck straps / bag decorations"; "hands-free" had been translated as "without hands"; "Featured", "Secure checkout", "Just landed", mul cotton and the gift-offer line corrected.
  - Hindi: Kutchi had been rendered as "कुंची"; "Pants" had been "पेंट" (paint), now पैंट; "Just landed" had been "उतरा हूँ" ("I landed"), now अभी-अभी आए; grammar fix in "No machine rushes it" line; lanyard spellings made consistent; "Drawn" step title.
  - Settings that must stay in English had been translated, which broke photo positions and one link. Reset to their English values: photo positions ("center top", "center 45%"…) on homepage slides, style tiles and the shop-page offer banner; the gift-line link (/collections/lanyards).
  - Hindi "/ea" price-per-unit label → "/पीस".
- Found: on /hi and /ta, the "More 3-piece suit sets" and "More tunics & short tops" reels are empty. The reels match by product type, and product types are translated in those languages. Needs a theme change (pending owner OK).
- Reels fix in duplicate theme "Kala Kari - Reels Fix" (139739988176, published by owner 2026-12-30; verified live): in templates/index.json the "More 3-piece suit sets" reel now draws from the 3-piece-dresses collection, and the "More tunics & short tops" reel from tunics-shirts-shrugs (both were new-arrivals filtered by product type, which fails when product types are translated). Preview: all 4 reels full in English, Hindi and Tamil (8/9/8/8 pieces), 1 active frame each, no JS or Liquid errors. The tunics reel now also includes shirts and shrugs (8 shown instead of 2).

## 2026-12-30 – Post-publish check
- Live sweep of 13 key pages × 3 languages (home, shop, kurtis, lanyards, bag charms, wrist lanyards, a product, contact, FAQ, cart, search, journal): all 200, no Liquid errors, no translated settings, no missing translations.
- No sold-out clothing; WELCOME10 and New Year Gift Fest active.
- All 5 new accessories have full Hindi and Tamil translations.
- Fixed Hindi title typo: "स्टारफिश पर्ल फ़ोन लैयर्ड" → "स्टारफिश पर्ल फ़ोन लैनयार्ड".

## 2026-12-30 – SEO check
- Audit: all 112 active products, 30+ collections, 8 pages and 22 articles have SEO titles/descriptions, alt text and no duplicates. Sitemaps include en/hi/ta; hreflang (x-default/en/hi/ta), canonicals, 1 H1 per page and Product/Article/Breadcrumb schema are all present. 3 articles are scheduled (3, 10, 17 Jan 2027).
- Fixed: the Journal blog SEO title was 84 characters after the theme suffix. It is now "Kala Kari Creations Journal: Craft & Styling Guides" (51; the theme adds no suffix to a title that already contains the shop name).
- Fixed: Tamil homepage meta title (சிகன்கரி→சிகன்காரி, ஜெய்பூரி→ஜெய்ப்பூரி) and meta description (ஜெய்புரி→ஜெய்ப்பூரி; "கோர்ட்ஸ்" (courts) → கோ-ஆர்ட் செட்கள்).
- Found (needs theme change, pending owner OK):
  - Titles show the brand twice ("… | Kala Kari – Kala Kari Creations", 60–78 characters).
  - /collections/all has the title "Products – Kala Kari Creations" and no meta description.
- SEO titles fix in duplicate theme "Kala Kari - SEO Titles" (139740152016, published by owner 2026-12-30; verified live). Edited snippets/meta-tags.liquid:
  - The " – Kala Kari Creations" suffix is added only when the title doesn't already contain "Kala Kari". Titles now read e.g. "Sage Dotted Leaf Jaipuri Cotton Co-Ord Set | Kala Kari" (54, was 76).
  - /collections/all gets its own title and meta description in en/hi/ta ("Shop All Handcrafted Ethnic Wear | Kala Kari"; was "Products – Kala Kari Creations" with no description). Its breadcrumb name is "Shop All".
  - og:title, og:description and twitter tags follow the same values.
  - Preview checked on 16 URLs across 3 languages (incl. page 2, cart, search): no Liquid errors; all titles ≤62 characters.

## 2026-12-31 – SEO check (after titles fix)
- Good: page weight ~100–115 KB compressed, images lazy-loaded except the first screen, Search Console verified, Google Analytics present, Article schema has dates and image, sitemaps/hreflang fine.
- Tamil meta titles/descriptions run long in characters (Tamil script). Left as is: Google cuts by width and Tamil search volume is small.
- Found (theme change, pending owner OK):
  - Product markup has no shippingDetails (₹99 / ₹199 under ₹500, dispatch 1–3 days, delivery 2–10 days, India only) and no return policy. Policy is size exchange only, no refunds, so Google would show it as "no returns".
  - Article author is typed as Person with the brand name; should be Organization.
- Shipping & returns data in duplicate theme "Kala Kari - Shipping & Returns Data" (139752440016, published by owner 2026-12-31; verified live):
  - snippets/meta-tags.liquid: the OnlineStore schema now has hasMerchantReturnPolicy and hasShippingService.
    - Returns: 3-day window, size exchange (ExchangeRefund), ₹99 exchange fee, link to /policies/refund-policy.
    - Shipping: India only; ₹99 on orders ₹500+, ₹199 under ₹500; handling 1–3 days; transit 2–10 days.
    - All values come from the published Shipping and Refund policies.
  - sections/main-blog-post.liquid: Article author changed from Person to Organization "Kala Kari Creations".
  - Preview: all JSON-LD parses on home, product (en/hi), collection, article (en/ta) and FAQ; no Liquid errors.

## 2026-12-31 – Site check
- 12 key pages × 3 languages: all 200, no Liquid errors or missing translations. All 152 homepage links resolve (only /checkout redirects, as expected).
- No sold-out clothing; 112 active products, 1 draft (lime green ikat, drafted on purpose); both offers active.
- Housekeeping for the owner: 14 themes in the store (Shopify's limit is 20). 12 old unpublished copies can be deleted in Online Store → Themes. I can't delete themes. Suggest keeping the live theme plus "Kala Kari - SEO Titles" as a backup.
- Owner deleted the 12 old theme copies. Store now has 2 themes: "Kala Kari - Shipping & Returns Data" (live) and "Kala Kari - SEO Titles" (backup).
- SEO check: all collections, pages and articles have complete, up-to-date Hindi/Tamil translations. Policies, menus and shop text have no brand-name slips.
- Fixed Journal blog translations (missed in the earlier brand fix):
  - Hindi blog name "कलाकारी जर्नल" → "Kala Kari जर्नल".
  - Hindi/Tamil SEO titles were outdated after the English title change; now "Kala Kari Creations जर्नल: शिल्प और स्टाइलिंग गाइड्स" / "Kala Kari Creations இதழ்: கைவினை & ஸ்டைலிங் வழிகாட்டிகள்".
  - Tamil description: ஜெய்புரி → ஜெய்ப்பூரி.

## 2027-01-02: No more size exchanges
Owner decision: no size exchanges (shipping through private couriers makes it impossible). All sales final except damaged/incorrect items (report within 48 hours).
- Return Policy page: retitled "Return Policy" and rewritten; new meta title/description.
- FAQ, Size Guide, Terms pages: exchange wording removed; FAQ now "Returns" + "How do I make sure I order the right size?".
- Blog posts updated: what-to-wear-indian-wedding-guest, how-to-choose-your-kurti-size, ethnic-wear-gifts-for-her-under-2000.
- Collections updated (FAQ "Can I exchange the size?" -> "Can I return an item?"): chikankari, 2-piece-sets, dresses-retired, tunics-retired, cotton-kurtis, long-kurtis, short-kurtis.
- Size Exchange page unpublished; redirect /pages/size-exchange -> /pages/refund-policy. Footer Support menu: removed "Size Exchange Request", renamed to "Return Policy".
- Theme copy "Kala Kari - No Exchanges" (139775967440): product pages now say "Check your size before ordering", trust badge "Damaged items replaced", section "Returns"; accessory, wrist-lanyard and bag-charm templates updated; Google product data now says returns not permitted (MerchantReturnNotPermitted). Published by owner 2027-01-02 (confirmed: live theme name on storefront).
- Hindi/Tamil translations updated for Return Policy, FAQ, Size Guide and Terms pages.
- Hindi/Tamil translations updated for the 7 collections (chikankari, 2-piece-sets, dresses-retired, tunics-retired, cotton-kurtis, long-kurtis, short-kurtis) and 3 blog posts (wedding guest guide, kurti size guide, gifts under 2,000). All now show outdated = false in Translate & Adapt. Live Hindi/Tamil blog, FAQ and size-guide pages checked: no exchange wording.
- Translation fixes made at the same time: Tamil long-kurtis text used "பட்டுக்குர்தி" (silk kurti) for "long kurti", now "நீளமான குர்தி"; Tamil kurti size guide said "thigh" for hip, now "ஹிப்".
- Refund policy pasted by owner 2027-01-02 (updated 08:45 UTC); checked via API, matches shopify/refund-policy-to-paste.md word for word. Hindi and Tamil translations added for the refund policy and the shipping policy (translationsRegister, no errors); section titles in bold. Verified live on /hi and /ta policy pages.
- Shopify refund policy (Settings > Policies) could not be edited via API: text for owner to paste in shopify/refund-policy-to-paste.md.
- Terms of Service (section 3, Orders): owner changed "subject to return or exchange solely in accordance with our return and refund policy" to "subject to our return and refund policy" (verified via API, no "exchange" left in English). Hindi Terms translation re-registered via API with the exchange sentence replaced ("आपकी खरीदारी हमारी रिटर्न और रिफ़ंड नीति के अधीन है।"), verified read-back, outdated=false. Tamil Terms translation also re-registered via API with the exchange sentence replaced ("உங்கள் கொள்முதல்கள் எங்கள் திருப்பியளித்தல் மற்றும் பணத்தைத் திரும்பப்பெறுதல் கொள்கைக்கு உட்பட்டவை."). Both live pages (/hi and /ta terms-of-service) checked: new sentence present, no exchange wording. Nothing left for the owner to do.

## 2027-01-02 — "Hello Valentine" offer (6–14 Feb 2027) prepared

- **Discount**: automatic "Hello Valentine – Free Bow Bag Charm on orders above ₹1,499" (DiscountAutomaticNode/1151461359824). Scheduled 6 Feb 00:00 to 14 Feb 23:59:59 IST. Spend ₹1,499 on the 10 clothing collections and get 1 Bow Bag Charm (any colour) free, max 1 per order. Combines with WELCOME10 and shipping discounts.
- **Theme copy** "Kala Kari - Valentine's Gift Week" (OnlineStoreTheme/139777376464), unpublished, for the owner to publish any day before 6 Feb. Today it still shows the New Year Gift Fest (checked: 200, no Liquid errors, 8 slides).
  - New section `sections/kk-love-bar.liquid`: a blush-pink "Hello Valentine" top bar with drifting hearts, a swaying ribbon bow, 2 rotating messages, a ticket-style WELCOME10 chip and a "Pick your bow" link. Shows only 6–14 Feb.
  - `sections/kk-slideshow.liquid`: second gift slot (`gift2_*`) on the Welcome Offer slide. 6–14 Feb: label "Hello Valentine", a tilted "A little bow, on us" gift card, rose-pink slide colours, and a custom photo.
  - `sections/header-group.json`: Valentine bar 6–14 Feb. Welcome bar 1–5 Feb, and again from 15 Feb.
  - `templates/index.json`: gift2 settings. Image `hello-valentine-slide-square-kala-kari.jpg` is a cut-out Baby Pink Anarkali and Rani Pink Chikankari with the red-heart Bow Bag Charm on a pink heart background.
  - `templates/index.valtest.json` was a test page. The API blocks deleting it, so it now holds only the date-limited bar. It is harmless and can be deleted from Shopify admin → Themes → Edit code.
- Not done: Hindi/Tamil translations of the new Valentine text (it will show in English on /hi and /ta).
- 2027-01-02: Owner published "Kala Kari - Valentine's Gift Week" (now live). Checked live: 200, no Liquid errors, New Year Gift Fest still showing, Valentine bar hidden until 6 Feb.

## 2027-01-02 — Hindi & Tamil for Hello Valentine + homepage translation fixes

- Added Hindi and Tamil for all Valentine text (32 translations): the top bar (label, 2 messages, dates, "Pick your bow"), the slide gift card (label, title, text, button, slide label), and the welcome bar that comes back on 15 Feb. "Hello Valentine" = हैलो वैलेंटाइन / ஹலோ வேலன்டைன். Brand kept as "Kala Kari".
- Fixed older auto-translation mistakes on the homepage (checked live on /hi and /ta):
  - Tamil tunics slide: removed stray Chinese characters (刺绣). Now reads "பின்டக் எம்ப்ராய்டரி … ஷாம்ப்ரே மிடி டிரெஸ்களும்".
  - Tamil bow charm slide: fixed the broken "ச charm-உடன்". Now "தனி மினி சார்ம்".
  - Tamil "How it's made" step 4: removed a stray "l".
  - Tamil Jaipur slide: fixed the misspelled Jaipur (ஜைப்வரின் → ஜெய்ப்பூர்).
  - Hindi tunics slide: "चेंबरले मिडियां" → "शैम्ब्रे मिडी ड्रेसेस".
  - Hindi Jaipur slide: "मुलायम कॉटन" (soft cotton) → "मल कॉटन" (mul cotton).
- The small "Copy" button on the offer bars stays in English, as on all the other bars.

## 2027-01-02: Tamil translation clean-up
- Fixed Tamil auto-translation glitches: Chinese characters (刺绣), random foreign words, and "glove-less" (கையுறை இல்லாத) used instead of "sleeveless".
- Fixed: 31 short fields (titles, SEO titles and descriptions, summaries) and 37 long descriptions across products, collections and blog posts.
- Fixed: theme text on product pages ("Fabric & craft" blurb) and the Bow Bag Charm "pair with" line.
- Verified on live /ta pages (home, all products, Chikankari collection, 2 blog posts, a product page): no Chinese characters or bad words left.

## 2027-01-02: Shorter blog SEO titles
- Shortened Google titles (English, Hindi, Tamil) so they show in full in search results:
  - real-vs-machine-chikankari: "Real vs Machine Chikankari: How to Spot It | Kala Kari"
  - leheriya-and-bandhani-explained: "Leheriya vs Bandhani: Tie-Dye Explained | Kala Kari"
  - mul-cotton-chanderi-silk-fabric-guide: "Mul Cotton vs Chanderi vs Silk: Fabric Guide | Kala Kari"
  - how-to-style-a-co-ord-set: "How to Style a Co-Ord Set: 5 Easy Looks | Kala Kari"
- Full SEO audit the same day (112 products, 29 collections, 8 pages, 22 posts, live technical checks): no other issues.
