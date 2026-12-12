# Content for cartoonify.me (content/home_<lang>.py → HOME dict, content/pages_<lang>.py → PAGES list)

Site for the iOS app **Cartoonify Me** (App Store id6747951776, seller-facing name in app: "Cartoonify").
Angle: turn your photo into a cartoon / AI avatar in many styles; style guides, use cases, a free in-browser cartoon filter
and a "which cartoon style are you?" quiz.

App facts you may use (App Store listing + real screens only):
- Home screen: "Add Your Photo" (upload a photo), "Cartoon Style" picker with "Show All", "Character Persona" chips
  (None, Random, Robot, Zombie, Vampire … ; listing also mentions Superhero, Angel), "Number of Images" 1–10,
  "Create Cartoon" button, "View History".
- Styles (16, exact in-app names): Anime, Cartoon, Clay, Gothic, Graphic Novel, Block Style, Emoji Style, Voxel Art,
  Minimalist, Pixel Art, Random, Yellow Family, Sketch, Paper Cutout, Toy, Watercolor.
- Result screen: "Your Cartoon Transformations", "Image 7 of 10" carousel, Save, Share, Save All (10), Create More Cartoons.
  "Cartoon History" with date/time and style name. Multiple aspect ratios; high-quality PNG output.
- Premium (in-app purchase): unlimited creations, all 16 styles, full history, no watermarks, priority processing.
  Do NOT state prices, trial lengths, ratings, user counts, speed in seconds, accuracy.
- Trademarks: use the app's own style names. You may say a style is "inspired by" a well-known look at most ONCE per page
  in body text (e.g. Block Style → toy-brick figures; Voxel Art → blocky voxel games; Yellow Family → classic yellow-skinned
  TV sitcom cartoons; Paper Cutout → construction-paper cutout animation), never in titles/h1/slugs, never claim affiliation.
  No real celebrity names. Only your own photos or photos of people who agreed; for kids' photos, a parent/guardian decides.

## home_<lang>.py
Copy the exact structure and keys of /Users/asilarslan/fashiontryon/content/home_en.py (read it), with these changes:
- name/locale/badge: en English en_US en-us; de Deutsch de_DE de-de; es Español es_ES es-es; fr Français fr_FR fr-fr.
- hubs: k1 styles hub, k2 uses hub, k3 guides hub, t1 cartoon filter tool, t2 style quiz (paths below).
- nav: k1 "Styles", k2 "Ideas", k3 "Guides", t1 "Free cartoon filter", get.
- title/desc/h1/sub/eyebrow: cartoon yourself / photo to cartoon / AI avatar angle
  (e.g. EN title "Cartoonify Me: Turn Your Photo into a Cartoon with AI (16 Styles)").
- REMOVE ex_h2/ex_lead/ex_labels/ex; ADD gallery_h2, gallery_lead and styles = dict with EXACT keys
  anime cartoon clay gothic graphic-novel block-style emoji-style voxel-art minimalist pixel-art random yellow-family sketch
  paper-cutout toy watercolor → display name (keep the English in-app names; you may add nothing else).
- ADD personas_h2, personas_p (Character Persona feature, examples Robot, Zombie, Vampire, Superhero, Angel).
- k1_h2/k1_lead, k2_h2/k2_lead, k3_h2, tools_h2, t1_h2/t1_p/t1_btn, t2_h2/t2_p/t2_btn.
- t1 (free in-browser cartoon filter — a simple canvas effect, NOT the app's AI) dict: title, desc, h1, intro, pick
  ("Choose a photo"), empty ("Your cartoon preview appears here"), modes = dict with EXACT keys comic, sketch, poster →
  label, strength ("Detail"), download ("Download PNG"), note (one sentence: runs in your browser, the photo is not uploaded;
  for real AI styles use the app), body (HTML 350-500 words: how the filter works — color reduction + edge lines — vs AI
  cartoonization, tips for photos), faq (3-4).
- t2 (quiz "Which cartoon style are you?") dict: title, desc, h1, intro, btn ("Show my style"), result ("Your style"),
  read ("See this style"), retake ("Start again"), qs = list of 6 tuples (qkey, question, [(answer, style_key) x4]),
  style_key one of the k1 page keys below, every k1 key used at least once overall (24 answers, 15 keys); body (300-400
  words), faq (3).
- steps (5 from the listing: upload, choose style, optional persona, choose 1–10 images, save & share), features (6),
  shots_alt (3: 1 home screen with Add Your Photo / styles / personas / number of images, 2 result screen "Your Cartoon
  Transformations" with Save/Share, 3 "Select Cartoon Style" grid), faq (6-8: styles, personas, how many images, saving,
  premium, privacy wording only "your photo is processed to create the cartoon" — do not claim on-device), cta_*,
  footer_* (footer_k1 "Styles", footer_more "Ideas & guides"), privacy, terms, support ("Support"), sticky ("Cartoonify my
  photo"), consent, disclaimer (AI results vary; styles are the app's own, not affiliated with any studio or brand),
  not_found, hub dict k1/k2/k3 → (title, desc, h1, intro). compat for non-English ends with " · app in English" localized.
  Remove t1 size-converter-specific and t2 checklist-specific keys (cats, levels, yes/no, etc.).

## pages_<lang>.py
dict(key="anime", kind="k1", lang="en", path="/styles/anime/",
     title="<=65 chars, no site name", desc="140-160 chars", h1="...", intro="2 sentences, plain text",
     img="anime",   # k1: the page's own key; k2/k3: any style key that fits
     body="""HTML 450-650 words: <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks"> (<li><b>Title</b> text</li>)
             and <div class="table-scroll"><table>…</table></div>. Practical: what the style looks like, best uses, which
             photos work best, persona combos, how to create it in the app (pick the style in Cartoon Style, tap Create Cartoon).
             Mention the app 1-2 times.""",
     faq=[("Q?", "A"), ("Q?", "A"), ("Q?", "A")],
     related=["key", "key", "key"])

Keys (all 24, this order):
k1 styles (15): anime, cartoon, clay, gothic, graphic-novel, block-style, emoji-style, voxel-art, minimalist, pixel-art,
                yellow-family, sketch, paper-cutout, toy, watercolor
k2 ideas (5): profile-picture, gaming-avatar, cartoon-portrait-gift, social-media-content, character-personas
k3 guides (4): how-to-cartoonify-yourself, best-photo-for-cartoon, anime-vs-cartoon, ai-cartoon-privacy-tips

Paths: EN hubs /styles/ /ideas/ /guides/ tools /cartoon-filter/ /cartoon-style-quiz/
       DE /de/stile/ /de/ideen/ /de/ratgeber/ tools /de/cartoon-filter/ /de/cartoon-stil-test/
       ES /es/estilos/ /es/ideas/ /es/guias/ tools /es/filtro-caricatura/ /es/test-estilo-caricatura/
       FR /fr/styles/ /fr/idees/ /fr/guides/ tools /fr/filtre-cartoon/ /fr/quiz-style-cartoon/
       pages under the hubs; slug lowercase ASCII with hyphens, local search phrase (e.g. DE "anime-stil", ES "estilo-anime").

Verify: python3 -c "import sys;sys.path.insert(0,'/Users/asilarslan/cartoonify.me');from content.home_XX import HOME;from content.pages_XX import PAGES;print(len(PAGES))"
