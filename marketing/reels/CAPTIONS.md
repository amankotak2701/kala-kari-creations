# Instagram reels: tunics & shrug

Four 16-second 1080×1920 reels, one per product. Each one has a hook on the full look,
two slow close-ups on the craft details, the product name, and a maroon end card with the logo,
"DM us to order", the Call / WhatsApp number and "Video call appointments available".

Each reel has its own soft background track (tanpura drone, warm pad and bell melody). The
tracks were composed in `music.py` and use no samples or third-party recordings, so there is no copyright
claim to worry about. When you post, you can still swap in a track from Instagram's audio library
if you prefer.

Before posting, check the names and details against your Shopify listings and correct any that
differ (fabric, sizes, price).

Posting tips: pick a cover frame from the first 2 seconds (the full look with the hook text).
Turn on "Also share to feed". Keep the phone number in the caption so people can copy it.

---

## 1. Patchwork Block Print Long Shrug
File: `kalakari-reel-shrug-patchwork.mp4`

> Every patch tells a story ✨
> Our long shrug is pieced together from hand block-printed patchwork: indigo, rust, mustard and
> deep maroon prints in one flowing silhouette. Throw it over a black dress, a kurta or jeans and
> you're done.
>
> 💬 DM us to order
> 📞 Call / WhatsApp: +91 94081 14592
> 🎥 Video call appointments available
> 📦 Pan-India delivery
>
> #KalaKariCreations #BlockPrint #PatchworkShrug #HandBlockPrint #EthnicWear #IndianFashion
> #Handcrafted #SlowFashion #SustainableFashion #ShrugStyle #IndoWestern #VocalForLocal
> #MadeInIndia #EthnicLayering

## 2. Olive Smocked Yoke Tunic
File: `kalakari-reel-tunic-olive-smocked.mp4`

> Quiet colour, loud craft 🌿
> An olive tunic with a hand-smocked yoke, little mirror accents and white paisley thread work on
> the sleeves. It's easy enough for every day and special enough to be noticed.
>
> 💬 DM us to order
> 📞 Call / WhatsApp: +91 94081 14592
> 🎥 Video call appointments available
> 📦 Pan-India delivery
>
> #KalaKariCreations #ShortKurti #Tunic #Smocking #ThreadWork #MirrorWork #EthnicWear
> #OfficeWearIndia #EverydayEthnic #Handcrafted #IndianFashion #VocalForLocal #MadeInIndia

## 3. Ivory Leaf Appliqué Tunic
File: `kalakari-reel-tunic-ivory-leaf.mp4`

> Nature, stitched by hand 🍂
> Soft ivory with hand-cut brown appliqué leaves, finished with delicate running stitches. Wear
> it with wide-leg pants on slow mornings and long days alike.
>
> 💬 DM us to order
> 📞 Call / WhatsApp: +91 94081 14592
> 🎥 Video call appointments available
> 📦 Pan-India delivery
>
> #KalaKariCreations #Applique #AppliqueWork #IvoryTunic #MinimalEthnic #Handcrafted
> #SlowFashion #NeutralStyle #EthnicWear #IndianFashion #CoOrdSet #VocalForLocal #MadeInIndia

## 4. Ivory Lotus Appliqué Tunic
File: `kalakari-reel-tunic-ivory-lotus.mp4`

> Bloom in black & ivory 🪷
> A border of lace lotus appliqué, a striped V-neck and tiny silver ghungroos that chime as you
> move. It's a modern classic rooted in craft.
>
> 💬 DM us to order
> 📞 Call / WhatsApp: +91 94081 14592
> 🎥 Video call appointments available
> 📦 Pan-India delivery
>
> #KalaKariCreations #LotusMotif #Applique #BlackAndWhite #ShortKurti #Tunic #EthnicWear
> #Handcrafted #IndianFashion #EthnicChic #FestiveWear #VocalForLocal #MadeInIndia

---

## Re-rendering

Edit the text and shots in the `REELS` dict in `make_reels.py`, then run:

    npm pack @fontsource/cinzel @fontsource/cormorant-garamond   # extract to <fonts>/fontsource-cinzel etc.
    python3 make_reels.py <photos_dir> <fonts_dir> . [reel_id ...]

`<photos_dir>` holds the four product photos as `1.webp` (shrug), `2.webp` (olive), `3.webp` (leaf)
and `4.webp` (lotus).

---

## Navratri greeting reel
File: `kalakari-reel-navratri-greeting.mp4` (24 s, 1080×1920, original garba-style music: soft dhol, flute and tanpura)

Scenes: शुभ नवरात्रि / Happy Navratri with diyas and a marigold toran → Jaipuri, Chikankari and Kutchi
collections → Navratri offer (10% off above ₹3,000, code NAV10, valid till 19 Oct) → shop at
www.kalakaricreations.com, follow @kalakaricreations27, Call / WhatsApp +91 94081 14592.

> शुभ नवरात्रि! 🪔✨ Wishing you and your family nine nights of colour, devotion and dance.
>
> 🎁 Navratri Offer: 10% OFF on orders above ₹3,000
> 🏷️ Use code NAV10 · valid till 19 October
>
> Shop our Jaipuri, Chikankari, Kutchi & more collections at 🌐 www.kalakaricreations.com (link in bio)
> 📞 Call / WhatsApp: +91 94081 14592
> 🎥 Video call shopping available · 📦 Pan-India delivery
> ✨ Follow @kalakaricreations27 for new drops
>
> #Navratri #NavratriOutfits #Chikankari #EthnicWear #KalaKariCreations

---

## Kutchi patchwork shrug: fast-cut reel
File: `kalakari-reel-shrug-fastcut.mp4` (11 s, 1080×1920, original soft Kutchi folk music)

Hook "Every patch tells a story" → patchwork yoke → print panels → flowing hem → ₹1,500 (L · XL · 2XL)
→ Navratri NAV10 offer → "Comment SHRUG for the link".

> Every patch tells a story 🧵 Hand block-printed Kutchi patchwork, one long shrug. Throw it over a
> black dress, a kurta or jeans.
>
> ₹1,500 · Sizes L, XL, 2XL
> 🪔 Navratri: 10% OFF above ₹3,000 with NAV10 · ends 19 Oct
>
> 💬 Comment "SHRUG" and we'll DM you the link
>
> #Shrug #KutchiWork #BlockPrint #NavratriOutfits #KalaKariCreations

---

## Off-white chanderi 3-piece: fast-cut reel
File: `kalakari-reel-chanderi-3pc-fastcut.mp4` (11 s, 1080×1920, soft tanpura/pad/bell music)

Hook "Pure chanderi." → block-printed yoke → paisley dupatta → borders → ₹2,200 (M–3XL)
→ NAV10 "last chance" offer → "Comment CHANDERI for the link".

> Pure chanderi. 🤍
> Off-white chanderi kurta with a hand block-printed yoke, matching pants and a paisley dupatta.
>
> ₹2,200 · Sizes M to 3XL
> 🪔 Last chance: 10% OFF above ₹3,000 with NAV10 · ends 19 Oct
>
> 💬 Comment "CHANDERI" and we'll DM you the link
>
> #Chanderi #ChanderiSuit #SuitSet #NavratriOutfits #KalaKariCreations

Alternative hooks to test in later reels (swap the first scene text):
1. "3 pieces. 1 price. ₹2,200."
2. "The suit your mom will ask to borrow"
3. "Office to Navratri in one chanderi set"

---

## Happy Dussehra reel
File: `kalakari-reel-happy-dussehra.mp4` (18 s, 1080×1920, original soft bansuri in raag Yaman, tabla and tanpura)

शुभ दशहरा / Happy Dussehra with a gold bow & arrow, fireworks, diyas and a marigold toran → Classic Black
Jaipuri 3-piece, Sky Blue chikankari suit, Kutchi block-print shirt → www.kalakaricreations.com, @kalakaricreations27, Call / WhatsApp.

> शुभ दशहरा! 🏹✨ May goodness always win, and may this Vijayadashami bring you joy, courage and new beginnings.
>
> From our family to yours, Happy Dussehra 🙏
>
> Shop Jaipuri, Chikankari & Kutchi pieces at 🌐 www.kalakaricreations.com
> 📞 WhatsApp +91 94081 14592 · 📦 Pan-India delivery
>
> #HappyDussehra #Dussehra2026 #Vijayadashami #EthnicWear #KalaKariCreations

---

## Brand reel (after Navratri, for ads)
File: `kalakari-brand-reel-9x16.mp4` (15 s, 1080×1920, same music as the Navratri brand reel). Script: `brand_reel.py`.

No offer. Maroon Lucknowi chikankari kurti (₹1,500) → Navy blue Jaipuri 3-piece (₹1,300) → Ajrakh kali flair
kurti (₹1,600) → tunics → mul cotton pants → mother & son story → end card with kalakaricreations.com and Call / WhatsApp.

> Handcrafted. Not mass-made. ✨ Lucknowi chikankari, Jaipuri hand-block prints and Kutchi Ajrakh, made in
> small batches from our Ahmedabad home by a mother & son.
>
> 🌐 Shop at www.kalakaricreations.com
> 📞 Call / WhatsApp: +91 94081 14592 · 📦 Pan-India delivery · Easy size exchange
>
> #Chikankari #JaipuriPrint #Ajrakh #EthnicWear #KalaKariCreations

---

## "Which one is your pick?" clock reel
File: `kalakari-reel-pick-your-favourite.mp4` (16 s, 1080×1920, original light, fun music: pizzicato melody,
offbeat strums, dholak, claps and a clock tick). Script: `clock_reel.py` (product cut-outs in `cutouts/`).

A maroon clock hand ticks round the screen, one word per tick, and a product pops in where it points:
"Which one is your pick? Chikankari, Jaipuri or Ajrakh?" → number badges 1–8 with "Comment the number below!"
→ end card: kalakaricreations.com, Call / WhatsApp, @kalakaricreations27.

1 Rani Pink chikankari suit · 2 Yellow Jaipuri 3-piece · 3 Sky Blue chikankari suit · 4 Parrot Green Jaipuri 3-piece
· 5 Classic Black Jaipuri 3-piece · 6 Maroon Lucknowi chikankari kurti · 7 Navy Blue Jaipuri 3-piece · 8 Ajrakh kali flair kurti

> Which one is your pick? 👀✨ Comment the number 1–8 below 👇
>
> Chikankari, Jaipuri hand-block prints & Kutchi Ajrakh, handcrafted in small batches.
> 🌐 Shop at www.kalakaricreations.com
> 📞 Call / WhatsApp: +91 94081 14592 · 📦 Pan-India delivery
>
> #Chikankari #JaipuriPrint #Ajrakh #EthnicWear #KalaKariCreations

Reply to each comment with that product's link: it lifts the reel's reach and starts DMs.

---

## Cartoon story reel: Riya & Priya
File: `kalakari-reel-story-riya-priya.mp4` (32.6 s, 1080×1920, soft, light original background music: warm
electric-piano chords, a low pad and gentle bass, no high or bright sounds; light soft pops on every speech
bubble, a soft whoosh, thump and pop when each parcel arrives). Script: `story_reel.py`.
`kalakari-reel-story-riya-priya-no-music.mp4` is the same reel with sound effects only, to add a song from
Instagram's music library when posting (`python3 story_reel.py remusic <in> <out> sfx`).

Riya & Priya → a big fashion store (₹4,999, machine-made "chikankari") → a famous shopping app (faded after one
wash, wrong size, no exchange) → sad → they find Kala Kari Creations on Instagram → order on kalakaricreations.com
(size help on WhatsApp / video call) → the parcel: real chikankari & Jaipuri → "Now Kala Kari Creations is their
fashion destination" → end card. The store and app are fictional and unnamed.

> POV: You finally found real chikankari that's worth every rupee 😍💛
>
> Real hand chikankari, Jaipuri hand-block prints & Ajrakh, handcrafted in small batches.
> ✅ Easy size exchange · 🎥 Video call shopping · 📦 Pan-India delivery
> 🌐 www.kalakaricreations.com · 📞 WhatsApp +91 94081 14592
>
> Tag your shopping bestie 👭
>
> #Chikankari #JaipuriKurti #HandmadeFashion #EthnicWear #KalaKariCreations

---

## "I know I should sleep… but the voices in my head go" trend reel
File: `kalakari-reel-voices-in-my-head.mp4` (6.5 s, ends with the sound, 1080×1920). Script: `voices_reel.py`.

Same format and timing as the reference trend reel, with our own maroon velvet arch and gold lotus artwork:
typed "I know I should sleep" → BUT / THE / VOICES / IN / MY / HEAD / GO → fast cuts of Kala Kari chikankari,
Jaipuri and Ajrakh pieces on the beat (12 cuts) → end card with kalakaricreations.com, Call / WhatsApp, @kalakaricreations27.
Uses the reference's sound, ending where it ends; a website band shows on every product cut. For extra reach, pick the same trending sound in
Instagram's audio library when posting.

> Me at 2 AM: "just one more scroll" 🌙🛍️
> The voices in my head: chikankari, Jaipuri, Ajrakh… ADD TO CART 😅
>
> 🌐 www.kalakaricreations.com · 📞 WhatsApp +91 94081 14592
>
> #Chikankari #JaipuriKurti #EthnicWear #KurtiLove #KalaKariCreations

### Version 2 (new products)
File: `kalakari-reel-voices-in-my-head-v2.mp4` (6.5 s). Same reel, with 12 product shots not used in any earlier reel:
Pink Jaipuri, Maroon & Striped Jaipuri, Maroon & Olive Green Jaipuri 3-piece dresses, Rich Brown Bandhani Anarkali · Rich Red Hand-Embroidered Chanderi Shirt
(full look + close-up) · Mushroo Grey Silk Kutchi kurti · Pure Mul Cotton Relaxed Pants (maroon, black, white).
(`KK_VOICES=v2 python3 voices_reel.py x <audio.wav> <out.mp4>`)

### Version 3 (tunics, co-ords, sets)
File: `kalakari-reel-voices-in-my-head-v3.mp4` (6.5 s). 12 cuts: Sky Blue Lucknowi chikankari 2-piece · Folk-Art Mustard
co-ord · Olive Green tunic · Classic Black Jaipuri 3-piece · Black and White co-ord (lace trim) · Off-White and Brown tunic ·
Olive Green Jaipuri Print 2-piece (tassels) · Ivory Sleeveless kurta set · Off-White and Black (lotus) tunic ·
Pink rayon 2-piece · Olive Green Leheriya 3-piece · Black Collared 2-piece. Photos in `../product-photos/reel-uploads/`.
(`KK_VOICES=v3 python3 voices_reel.py x <audio.wav> <out.mp4>`)

---

## Diwali Dhamaka offer reel: FLAT 20% OFF till 9 Nov
File: `kalakari-reel-diwali-dhamaka-20-off.mp4` (9.8 s, 1080×1920). Script: `diwali_offer_reel.py`.

Timed like the reference trend reel, with its music: tilt down from the dusk sky to a lit palace avenue as a rocket
climbs → burst → Diwali Dhamaka Sale badge (Diwali → DHAMAKA → SALE) → FLAT 20% OFF · ON ALL PRODUCTS with fireworks
→ everything clears → OFFER VALID TILL ribbon + 9 NOV zooms in → logo + "Shop now at kalakaricreations.com".
Lettering: Rozha One (Diwali), Alfa Slab One marquee gold with twinkling bulbs (DHAMAKA, SALE, 20%, 9 NOV), Poppins ribbons.

> 🪔 DIWALI DHAMAKA SALE IS LIVE 🎆
> FLAT 20% OFF on ALL products: chikankari, Jaipuri, Ajrakh, co-ords, tunics & more ✨
>
> ⏳ Offer valid till 9th November
> 🌐 Shop now at www.kalakaricreations.com (link in bio)
> 📞 WhatsApp +91 94081 14592 · 📦 Pan-India delivery
>
> #DiwaliSale #DiwaliDhamaka #Chikankari #EthnicWear #KalaKariCreations

---

## Brand reel with the Diwali offer
File: `kalakari-brand-reel-diwali-9x16.mp4` (15 s, 1080×1920, same music as the brand reel). Script: `brand_reel_diwali.py`.

The current brand reel (maroon chikankari, navy Jaipuri, Ajrakh kali, off-white tunic, pants, mother & son) plus a
Diwali Dhamaka offer scene (FLAT 20% OFF on all products · valid till 9 November, toran and flickering diyas) and the
offer line on the end card.

> Handcrafted. Not mass-made. ✨ This Diwali, get FLAT 20% OFF on all products 🪔
> Lucknowi chikankari, Jaipuri hand-block prints, Kutchi Ajrakh, tunics & more, made in small batches from our
> Ahmedabad home by a mother & son.
>
> ⏳ Offer valid till 9th November
> 🌐 www.kalakaricreations.com · 📞 WhatsApp +91 94081 14592 · 📦 Pan-India delivery
>
> #DiwaliSale #Chikankari #JaipuriPrint #EthnicWear #KalaKariCreations

---

## "New festive arrivals · Coming soon" sparkler teaser
Files: `kalakari-reel-new-festive-arrivals-4x5.mp4` (feed, same 4:5 frame as the reference) and
`kalakari-reel-new-festive-arrivals-9x16.mp4` (Reels/Stories). 9 s, reference music. Script: `sparkler_reel.py`.

Kala Kari logo on deep maroon; the hand with a gold ring and kada (from the reference reel) holds a sparkler that lights at
0.35 s and burns towards the fingers; "New" (1.1 s) → "festive" (2.7 s) → "arrivals" (5.0 s) fade in word by word,
then "COMING SOON · STAY TUNED" (5.8 s).

> Something new is sparkling at Kala Kari ✨🪔
> New festive arrivals are on their way: handcrafted chikankari, Jaipuri & more.
>
> Coming soon… stay tuned! 👀
> 🔔 Turn on post notifications so you're the first to shop
>
> #NewArrivals #FestiveWear #Chikankari #EthnicWear #KalaKariCreations

---

## "HEY HEY HEY · STOP · LOOK AT · THIS" new arrivals reel
File: `kalakari-reel-new-arrivals.mp4` (8.75 s, 1080×1920, reference audio). Script: `new_arrivals_reel.py`.
Photos (in order) in `../product-photos/new-arrivals-ai/`: blush pink mul 3-piece, denim floral top, mustard mul
chanderi 3-piece, indigo Dabu 3-piece, pink Jaipuri top, indigo denim dress, Jamdani silk 3-piece → hero: ivory silk
embroidered 3-piece, with "New arrivals at kalakaricreations.com".

> New arrivals just dropped 💕 Which one is your favourite? Comment 1–8 👇
> Handcrafted chikankari, Jamdani, Dabu, mul chanderi & more, now on our website.
>
> 🌐 www.kalakaricreations.com · 📞 WhatsApp +91 94081 14592 · 📦 Pan-India delivery
>
> #NewArrivals #EthnicWear #Chikankari #IndianFashion #KalaKariCreations

---

## "The invite says Diwali season. Dress code: unforgettable." new edit reel
File: `kalakari-reel-new-edit.mp4` (19.9 s, 1080×1920). Scripts: `edit_story_reel.py` (video) and
`edit_story_voiceover.py` (narration: open-source Kokoro TTS voice "am_michael", in the reference's timing, with
phoneme spellings for Diwali "dee-vaa-lee", Lakshmi Puja "luck-shmee poojaa", Rangoli "run-go-lee", over a soft
original music bed): "The invite says… Diwali season. The dress code says… unforgettable. Diwali night. Lakshmi Puja.
Rangoli morning. Bhai Dooj. Every piece, hand-embroidered in Jaipur. Shop at Kala Kari Creations."
Photos in `../product-photos/new-edit-ai/` (p1–p4, a = main, b = second): 01 Diwali night, champagne mul chanderi ·
02 Lakshmi Puja, Jamdani silk (deer) · 03 Rangoli morning, mustard mul mirror-work · 04 Bhai Dooj, dusty pink mul
chanderi.

> The invite says Diwali season. The dress code says unforgettable. ✨🪔
> 01 Diwali night · 02 Lakshmi Puja · 03 Rangoli morning · 04 Bhai Dooj
> Which look is yours this Diwali? Comment 1, 2, 3 or 4 👇
>
> Shop the New Edit at 🌐 www.kalakaricreations.com · 📞 WhatsApp +91 94081 14592
>
> #DiwaliOutfits #DiwaliSeason #FestiveWear #EthnicWear #HandEmbroidered #KalaKariCreations

---

## "Customer ne bola 'kuch different dikhao'" reel
File: `kalakari-reel-kuch-different-dikhao.mp4` (14.9 s, 1080×1920). Script: `kuch_different_reel.py`.
Music: the trending audio from the reference reel, with its last bar repeated once for the end card
(`music/kuch-different-dikhao-ext.wav`). Photos in `../product-photos/kuch-different-dikhao/`.
Typewriter hook on dark maroon, then on the drop 4 new Jaipuri cotton 3-piece suits flash in on the beat
(full look, then embroidery close-up), each tagged with sizes in stock and price, ending on a "Shop now" card.
01 Teal Elephant Embroidered (M, XL, 2XL · ₹1,999) · 02 Maroon Bandhani Print (M, L, 2XL · ₹1,999) ·
03 Pink Rose Embroidered (M, XL, 2XL · ₹1,999) · 04 Thread Embroidered, White & Pink (L, XL) / Sky Blue (3XL) · ₹1,699.

> Customer ne bola "kuch different dikhao"… toh humne yeh dikhaya 👀✨
> 01 Teal Elephant · 02 Maroon Bandhani · 03 Pink Rose · 04 Thread Embroidered
> Hand-embroidered Jaipuri cotton 3-piece suits. Kaunsa number aapka? Comment 1, 2, 3 ya 4 👇
>
> 🌐 www.kalakaricreations.com · 📞 WhatsApp +91 94081 14592 · 📦 Pan-India delivery
>
> #KuchDifferent #JaipuriSuits #3PieceSuit #HandEmbroidered #EthnicWear #NewArrivals #KalaKariCreations

---

## "Choose your pink for the season" reel
File: `kalakari-reel-choose-your-pink.mp4` (14.6 s, 1080×1920). Script: `choose_pink_reel.py`.
Music: the audio from the reference reel (`music/choose-your-colour.wav`). Photos in `../product-photos/choose-your-pink/`.
Blush shop-carousel: 8 of the newest pink pieces swipe in on every 4th beat. The centre card's heart pops "liked" as it
lands, and its name, price and size fade in below. Then the gold KK monogram spins in, shrinks into the logo's arch,
and the reel ends on "The Pink Edit" with the website.
Pink Floral Sleeveless (M) · Pink & Purple Leheriya (M) · Ivory & Pink Tribal (M) · Pink & Plum Floral (3XL) ·
Pink Bold Floral (2XL) · Cream Ikat with pink lace (S) · Pink Dotted Floral (M, L), all ₹799 ·
Dusty Pink Pearl Pintuck 3-piece suit (4XL, 5XL · ₹1,999).

> Choose your pink for the season 💗
> Which one is yours? Comment 1 to 8 👇
> 01 Floral Sleeveless · 02 Leheriya · 03 Tribal Print · 04 Pink & Plum · 05 Bold Floral · 06 Ikat with Lace · 07 Dotted Floral · 08 Pearl Pintuck Suit
>
> Jaipuri cotton co-ords from ₹799, one-of-a-kind sizes, so grab yours before it's gone ✨
> 🌐 www.kalakaricreations.com · 📞 WhatsApp +91 94081 14592 · 📦 Pan-India delivery
>
> #ThePinkEdit #ChooseYourPink #JaipuriCoordSet #CottonCoordSet #EthnicWear #NewArrivals #KalaKariCreations

---

## "The Co-ord Edit" lookbook reel
File: `kalakari-reel-coord-lookbook.mp4` (20.2 s, 1080×1920). Script: `coord_lookbook_reel.py`.
Music: the audio from the reference reel (`music/coord-lookbook.wav`). Photos (Gemini sparkle removed) in `../product-photos/coord-lookbook/`.
A maroon Kala Kari lookbook slides onto a sunlit linen table, the gold cover shimmers and opens on the beat, and the pages
turn on every beat through 18 of the newest 2-piece Jaipuri cotton co-ord sets (name, NEW IN stamp, ₹799; no sizes).
It ends on an "All at ₹799" collage page, closes to the back cover, and the KK monogram spins into the logo with the website.

> Naya saal, naye co-ords ✨📖
> Flip through The Co-ord Edit: 18 brand-new Jaipuri cotton 2-piece sets, all at ₹799.
> Lemon florals, rose prints, polka dots, ikat, chevrons, cutwork and crochet lace: easy, breezy and made for everyday 2027.
>
> Which page is your favourite? Comment the number 👇
>
> 🌐 www.kalakaricreations.com · 📞 WhatsApp +91 94081 14592 · 📦 Pan-India delivery
> Pieces are limited, so grab yours before they're gone 💛
>
> #CoordSet #JaipuriCoordSet #CottonCoordSet #TheCoordEdit #NewArrivals #EthnicWear #NewYear2027 #KalaKariCreations

---

## "Kai Po Che!" Makar Sankranti / Uttarayan greeting reel
File: `kalakari-reel-kai-po-che.mp4` (29.4 s, 1080×1920). Script: `kai_po_che_reel.py`.
Music: the audio from the reference reel (`music/kai-po-che.wav`). Post it close to 14 January 2027.
A marigold iris opens on a warm Uttarayan sky. A Jaipur rooftop skyline rises with women and kids flying patangs, a rival kite
is cut ("Kai po che!"), the camera tilts up after our maroon-and-gold kite, and it becomes the "O" in KAI PO CHE before
the wish builds. The kite then lands as the diamond in the Kala Kari logo, with the website.

> Kai po che! 🪁
> Patang, pehnava aur dher saari khushiyan ✨
>
> Wishing you and your family a very Happy & Safe Makar Sankranti and Uttarayan! May your spirits soar as high as your kites 💛
> Fly safe, and please be kind to the birds: say no to sharp manjha 🕊️
>
> With love,
> Team Kala Kari Creations
> 🌐 www.kalakaricreations.com
>
> #KaiPoChe #MakarSankranti #Uttarayan #HappyUttarayan #MakarSankranti2027 #KiteFestival #FestiveVibes #KalaKariCreations

---

## "New Year Gift Fest" offer reel
File: `kalakari-reel-new-year-gift-fest.mp4` (21 s, 1080×1920). Script: `gift_fest_reel.py`.
Music: the reference reel's track, extended on the beat (`music/new-year-gift-fest.wav`).
Offer (live on the website as an automatic discount, 26 Dec 2026 12:00 am – 31 Jan 2027 11:59 pm IST): one free phone lanyard
(any of the 4) on orders of ₹2,000 or more, excluding the lanyard. The customer adds the lanyard to the cart and checkout
makes it free. WELCOME10 (10% off the first order, min ₹799, code entered by the customer) works on its own at any order value and can be combined with the free lanyard on ₹2,000+ orders.

> 🎁 The New Year Gift Fest is HERE! 🎁
>
> Starting tonight at 12 AM till 31st January:
> ✨ Shop for ₹2,000 or more and get a handcrafted phone lanyard FREE: pick any one of our four!
> ✨ Plus, enjoy an extra 10% OFF your first order with code WELCOME10
>
> How to claim: add your outfits and any one lanyard to your cart, and the lanyard becomes free at checkout. 🛍️
>
> Suits, co-ords, kurtis… start the new year in something handcrafted 💛
>
> 🌐 www.kalakaricreations.com
> 📞 WhatsApp: +91 94081 14592
>
> #NewYearGiftFest #NewYearSale #FreeGift #KalaKariCreations #JaipuriSuits #CoordSets #ChikankariKurti #HandblockPrint #ShopHandmade #NewYear2027

---

## "New Year Launch: New in Accessories" reel (Bow Charms, Wrist Lanyards, Lily & Starfish lanyards)
File: `kalakari-reel-new-in-accessories.mp4` (23 s, 1080×1920). Script: `accessories_launch_reel.py`.
Music: the merchant's chosen upbeat track, first 23 s (`music/accessories-launch.wav`). Photos in `../product-photos/accessories-launch/`.
Post it once the products are live on the website: the ending says they are available now.

> ✨ New Year Launch: NEW IN ACCESSORIES ✨
>
> Starting 2027 with a little something extra for your phone, bag & keys 🎀
>
> 🎀 Bow Charms: our new category! Shiny silver bows with colourful cords and cute little charms. Hang them on your bag, keys, pouch or even your jeans.
> 💗 Wrist Lanyards: our new category! Hand-braided wristlets in Rainbow Pearl Bow and Sage Green Shell. Wear it, clip it, carry it: phone, keys or pouch.
> 🌷 Lily Phone Lanyard: pearls with sweet pink-and-green flower beads
> ⭐ Starfish Pearl Lanyard: classic pearls with golden starfish
>
> Now available in the Accessories section on our website 🛍️
> 🌐 www.kalakaricreations.com · link in bio
>
> #KalaKariCreations #NewYearLaunch #NewInAccessories #BowCharms #BagCharms #WristLanyard #PhoneLanyard #PhoneCharm #CuteAccessories #GiftIdeas

---

## "Gift Fest is now live" hot-air-balloon reel
File: `kalakari-reel-gift-fest-balloons.mp4` (22 s, 1080×1920). Script: `balloon_fest_reel.py`.
Scenes: merchant's Gemini images (Sea Link, India Gate, Taj Mahal, Victoria Memorial, beach, Hawa Mahal) in `assets/balloon-fest/`, sparkle removed. Every balloon is cut out (`*.mask.png`, `*.small*.png`) over a LaMa clean plate (`*.plate.jpg`) so each one drifts with the wind. Music: the reference reel's track (`music/balloon-fest.wav`).

> 🎈 Something special is floating your way… the GIFT FEST is now LIVE! 🎁
>
> From Mumbai to Jaipur, our balloons are carrying gifts across India ✨
>
> 🎁 Shop for ₹2,000 or more and get a handcrafted phone lanyard FREE
> 💛 New here? Get an extra 10% OFF your first order with code WELCOME10 (on orders above ₹799)
> 📅 Till 31st January
>
> Add your favourites and any one lanyard to your cart, and the lanyard is on us! 🛍️
>
> 🌐 www.kalakaricreations.com · link in bio
> 📞 WhatsApp: +91 94081 14592
>
> #GiftFest #KalaKariCreations #NewYearSale #FreeGift #JaipuriSuits #CoordSets #ChikankariKurti #HandblockPrint #ShopHandmade #MadeInIndia

---

## Pongal reel: "Pongal is a feeling" (post on 15 January)

File: `kalakari-reel-pongal.mp4` (30 s, 1080x1920). Script: `pongal_reel.py`. Music: `music/pongal-violin.wav` (the Carnatic violin track the merchant supplied, first 30 s with a fade out).

Pieces (all chosen because they had not appeared in an earlier reel or post): maroon Lucknowi chikankari long kurti, mustard mul cotton paisley suit, yellow Jaipuri suit, lime-green Lucknowi chikankari long kurti, rust mirror-work sleeveless suit, cream jamdani silk paisley suit, patchwork-yoke handblock suit, teal-blue Jaipuri angrakha suit, beige mul chanderi zari suit.

Flow: a rice-flour kolam draws itself under a mango-leaf thoranam, "Pongal is a feeling." · "Mornings drawn in kolam." · "Sweet pongal on the plate." · "Sugarcane, sunshine & smiles." · "Malli poo in my hair." · family polaroids, "Family pictures, all day long." · "Happy Pongal" + Tamil greeting + logo.

### Caption

Pongal is more than a festival; it's a feeling 🌾✨

Kolam at sunrise, sweet pongal bubbling over, sugarcane by the door and malli poo in your hair... every little moment deserves an outfit that feels just as special 💛

Celebrate your roots this harvest season in handcrafted Jaipuri suits, chikankari kurtis and festive sets from Kala Kari Creations.

இனிய பொங்கல் நல்வாழ்த்துக்கள்! May your home overflow with joy, just like the pongal pot 🍯🌼

🛍️ Shop your Pongal favourites at www.kalakaricreations.com (link in bio)
📞 WhatsApp: +91 94081 14592

#KalaKariCreations #HappyPongal #Pongal2027 #PongalLookbook #MakarSankranti #HarvestFestival #FestiveWear #JaipuriSuits #ChikankariKurti #HandblockPrint #EthnicWear #SuitSets #ShopSmall #MadeInIndia

---

## Republic Day reel: "Bharat, in every thread" (post on 26 January)

File: `kalakari-reel-republic-day.mp4` (35 s, 1080x1920). Script: `republic_day_reel.py`. Music: `music/republic-day-sitar.wav` (the merchant's "Indian Zen Atmosphere / Calm Sitar Flow" track from 0:11, faded).

Images: the reference slides the merchant supplied (craft map + Toda, Ajrakh, Dokra, Tangaliya, Block Print, Dongaria, Jamdani, Chikankari photos), cropped from the screenshots and cleaned with LaMa (Instagram UI, counters and old labels removed). They come from another brand's post (@jaypore); credit them in the caption.

### Caption

This Republic Day, let's celebrate Bharat 🇮🇳

From Toda embroidery in the Nilgiris to Ajrakh in Kutch, Dokra in Odisha, Jamdani in Bengal and Chikankari in Lucknow, every craft carries the story of the hands that made it. 🧵✨

At Kala Kari Creations, we're proud to celebrate these artisans and the handcrafted traditions that make India truly special.

हर धागे में भारत. In every thread, a story of Bharat. 🧡🤍💚

Happy Republic Day from all of us at Kala Kari Creations!

📸 Craft images: @jaypore
🛍️ www.kalakaricreations.com (link in bio)

#KalaKariCreations #HappyRepublicDay #RepublicDay2027 #26January #CraftsOfIndia #Handmade #HandcraftedInIndia #VocalForLocal #Ajrakh #Chikankari #Jamdani #BlockPrint #Toda #Dokra #IndianTextiles #SupportArtisans

---

## Gift Fest "departures board" reel

File: `kalakari-reel-gift-fest-departures.mp4` (10 s, 1080x1920). Script: `gift_fest_departures_reel.py`. Music: `music/gift-fest-departures.m4a` (the reference reel's audio).

Recreates the reference split-flap departures board exactly (layout, colours, flip timing measured per tile, footer at 7.9 s) with our offer: FREE LANYARD / ON ₹2,000+ · GIFT FEST / NOW BOARDING · EXTRA 10% OFF → WELCOME10* · GATE / KALA KARI / CREATIONS.COM.

### Caption

✈️ Now boarding: the Kala Kari Gift Fest!

🎁 FREE lanyard on orders above ₹2,000
💸 Extra 10% OFF with code WELCOME10 (on orders above ₹799)

Handcrafted Jaipuri suits, chikankari kurtis, co-ord sets & more are ready for take-off. Grab your favourites before the gate closes on 31 January! 🛫

🛍️ Shop now: www.kalakaricreations.com (link in bio)
📞 WhatsApp: +91 94081 14592

*Free lanyard valid till 31 Jan on orders above ₹2,000. WELCOME10 valid on orders above ₹799.

#KalaKariCreations #GiftFest #NowBoarding #FreeGift #WELCOME10 #JaipuriSuits #ChikankariKurti #CoordSets #EthnicWear #ShopNow #NewYearSale #ShopSmall

---

## "New outfits" elevator reel

File: `kalakari-reel-new-outfits.mp4` (17.7 s, 1080x1920). Script: `new_outfits_reel.py`. Music: `music/new-outfits.m4a` (the reference reel's audio).

Same structure and timing as the reference: elevator doors open, then the Tops & Tunics look (Brown Hand-Printed Chanderi Shirt with Coin Details), then a crossfade to the co-ords look (Denim Paisley Embroidered Co-ord Set) with "Now on / Gift Fest", then the white end card "Find what speaks to your style. Shop the New Year Gift Fest." and the logo. Both products had not appeared in earlier reels.

### Caption

New outfits? Already thinking about them 👀✨

From our hand-printed chanderi shirt with coin details to the denim paisley embroidered co-ord set, there's a style that speaks to you at Kala Kari Creations 🤎💙

🎁 New Year Gift Fest: FREE lanyard on orders above ₹2,000 (till 31 Jan)
💸 Use code WELCOME10 for 10% off on orders above ₹799

🛍️ Shop now: www.kalakaricreations.com (link in bio)
📞 WhatsApp: +91 94081 14592

#KalaKariCreations #NewOutfits #GiftFest #CoordSet #DenimCoord #ChanderiShirt #HandBlockPrint #TopsAndTunics #EthnicWear #IndianWear #ShopSmall #NewYearShopping

---

## "Pick your Long weekend VIBES" reel

File: `kalakari-reel-long-weekend.mp4` (8.9 s, 1080x1920). Script: `long_weekend_reel.py`. Music: `music/long-weekend.m4a` (the reference reel's audio).

Accordion colour panels, same layout and motion as the reference: Navy Floral Print Jaipuri Cotton Co-Ord Set (blue), Teal Botanical Print Jaipuri Cotton Co-Ord Set (teal), Off-White Deer-Motif Co-Ord Set (sand). None had appeared in earlier reels. Ends on the Kala Kari logo card.

### Caption

A long weekend, dressed in colours worth slowing down for 💙💚🤍

Pick your mood, pick your fit:
💙 Navy Floral Print Jaipuri Co-ord Set, for easy city strolls
💚 Teal Botanical Print Co-ord Set, for garden brunches
🤍 Off-White Deer-Motif Co-ord Set, for slow sunny mornings

Which vibe are you picking this New Year weekend? Tell us below 👇

🎁 Gift Fest: FREE lanyard on orders above ₹2,000 (till 31 Jan)
💸 Use code WELCOME10 for 10% off on orders above ₹799

🛍️ Shop now: www.kalakaricreations.com (link in bio)
📞 WhatsApp: +91 94081 14592

#KalaKariCreations #LongWeekend #PickYourVibe #CoordSet #JaipuriCotton #HandBlockPrint #NewYearWeekend #EthnicWear #CottonCoords #ShopSmall #GiftFest

---

## "Rare Threads, Rare Finds" post (denim balloon sleeve top)

File: `posts/kalakari-post-rare-finds-denim.jpg` (1080x1350). Script: `posts/rare_finds_denim_post.py`.

Hang-tag layout: close-up of the Denim Floral Embroidered Balloon Sleeve Top, two hanging tags with full-length and back views, headline and logo.

### Caption

Rare threads, rare finds 🤍💙

Soft denim, hand-embroidered florals, gathered yoke and dreamy balloon sleeves. Our Denim Floral Embroidered Balloon Sleeve Top is the everyday piece that never feels everyday ✨

Pair it with white pants for brunch, or with denims for a tonal look.

🛍️ Shop now: www.kalakaricreations.com (link in bio)
📞 WhatsApp: +91 94081 14592

#KalaKariCreations #RareFinds #DenimTop #HandEmbroidered #BalloonSleeves #EmbroideredDenim #EthnicFusion #EverydayStyle #IndianFashion #ShopSmall

---

## "A few wardrobe resolutions" carousel (6 slides)

Files: `posts/wardrobe-resolutions/kalakari-wardrobe-resolutions-1..6.jpg` (1080x1440). Script: `posts/wardrobe_resolutions_post.py`.

Uses the reference illustrations sent by the merchant (from @pironi.official): original text and app icons removed, backdrop recoloured to Kala Kari maroon, new lines and logo in Kala Kari type. Caption credits the illustrations.

### Caption

Our little wardrobe resolutions for 2027, because getting dressed should always feel like *you* 🤍

Which one are you keeping this year? Tell us 1–6 in the comments 👇

🎁 Gift Fest: FREE lanyard on orders above ₹2,000 (till 31 Jan)
💸 Use code WELCOME10 for 10% off on orders above ₹799

🛍️ Shop handcrafted styles: www.kalakaricreations.com (link in bio)
📞 WhatsApp: +91 94081 14592

Illustrations: @pironi.official

#KalaKariCreations #WardrobeResolutions #NewYear2027 #StyleResolutions #NewYearNewStyle #EthnicWear #IllustratedFashion #ShopSmall

---

## "Dear 2027" wish-letter reel (posting 28 Jan 2027)

File: `kalakari-reel-dear-2027.mp4` (15 s, 1080x1920). Script: `dear_2027_reel.py`. Music: `music/dear-2027.m4a` (the reference reel's audio).

Maroon backdrop, ivory envelope with a KK wax seal, five outfit polaroids (palm print co-ord, grey silk mirror-work kurti, olive geometric co-ord, black lace-trim co-ord, coffee tulip pintuck tunic), a Kala Kari postcard postmarked JAN 28 2027 with the wishes written line by line, polaroids flying back into the envelope, seal stamped, "Here's to 2027" sign-off.

### Caption

Dear 2027, one month in and our fashion wishes are still going strong 💌

✨ More handcrafted favourites
✨ Fewer 'nothing to wear' days
✨ New prints to fall in love with
✨ Colours that feel like you
✨ An outfit for every mood
✨ A little more Kala Kari every day

Sealed with love, sent your way 🤍 Which wish are you ticking off first?

⏳ Last 3 days of our Gift Fest: FREE lanyard on orders above ₹2,000 (ends 31 Jan)
💸 Use code WELCOME10 for 10% off on orders above ₹799

🛍️ Shop now: www.kalakaricreations.com (link in bio)
📞 WhatsApp: +91 94081 14592

#KalaKariCreations #Dear2027 #FashionWishlist #GiftFest #LastChance #HandBlockPrint #JaipuriCotton #CoordSet #EthnicWear #ShopSmall

---

## Gift Fest "last call" receipt reel (posting 30 Jan 2027)

File: `kalakari-reel-gift-fest-last-call.mp4` (7.4 s, 1080x1920). Script: `gift_fest_last_call_reel.py`. Music: `music/gift-fest-last-call.m4a` (the reference reel's audio).

A wall printer on a maroon wall prints a long slip: The New Year GIFT FEST · FREE LANYARD on orders above ₹2,000 · + extra 10% off with WELCOME10 above ₹799 · ENDS TOMORROW. A maroon rubber stamp stamps "LAST CHANCE · ENDS 31 JAN", then a Kala Kari end card.

### Caption

🚨 Last call, lovelies! Our New Year Gift Fest ends TOMORROW 🚨

🎁 FREE lanyard on every order above ₹2,000
💸 Plus an extra 10% off with code WELCOME10 (orders above ₹799)

Both work together, so this is the best time to grab that co-ord, kurti or suit sitting in your cart 🛍️ Offer ends 31 Jan at midnight, no extensions ⏳

🛍️ Shop now: www.kalakaricreations.com (link in bio)
📞 WhatsApp: +91 94081 14592

#KalaKariCreations #GiftFest #LastChance #EndsTomorrow #FreeGift #JaipuriCotton #HandBlockPrint #CoordSet #EthnicWear #ShopSmall
