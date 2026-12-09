"""Build the local static Essell Global preview from the supplied export assets."""
from pathlib import Path
from os import environ
from html import escape
from urllib.parse import quote

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
CONTACT_ENDPOINT = environ.get("ESSELL_CONTACT_ENDPOINT", "")
BASE = "https://www.essellglobal.com"


def asset(needle):
    found = [p for p in ASSETS.rglob("*") if p.is_file() and needle in p.name]
    if not found:
        raise FileNotFoundError(needle)
    # Quote spaces and other URL-sensitive characters, retaining path separators.
    return "/" + quote(found[0].relative_to(ROOT).as_posix(), safe="/")


IMG = {
    "hero": asset("hero-v4.png"),
    "drinkware": asset("drinkware-v4.png"),
    "cookware": asset("cookware-ceramic.jpeg"),
    "bags": asset("67d38c478a25fec8439f6dcf_"),
    "bedding": asset("bedding-v4.png"),
    "bedding_hero": asset("bedding-hero.jpg"),
    "luggage": asset("luggage-v4.png"),
    "electronics": asset("electronics-v4.png"),
    "serveware": asset("serveware-v4.png"),
    "outdoor": asset("outdoor-v4.png"),
    "handbags": asset("handbags.jpeg"),
    "bath": asset("bath-v4.png"),
    "apparel": asset("apparel-v4.png"),
    "dinnerware": asset("dinnerware-v4.png"),
    "appliances": asset("appliances-v4.png"),
    "ship": asset("6769ea7a771575c50f39c3e2_iStock-1066764576 (1) (1).jpg"),
    "sourcing": asset("67518c5dfb61e56d39bf847e_Copy of product-sourcing-1 (1).jpg"),
    "contact": asset("67440eb4e46d49aeda828150_Contact Image.webp"),
    "design": asset("development-v4.png"),
    "brand_product": asset("handbags.jpeg"),
    "tools": asset("development-v4.png"),
}


COLLECTIONS = {'handbags': [], 'bedding': [], 'bath': [], 'cookware': []}
IMG.update({k: v[0][1] for k,v in COLLECTIONS.items() if v})

CATEGORIES = [
    ("Drinkware", "drinkware"), ("Cookware", "cookware"),
    ("Sport & travel bags", "bags"), ("Bedding", "bedding"),
    ("Luggage", "luggage"), ("Electronics · developing", "electronics"),
    ("Serveware", "serveware"), ("Outdoor equipment", "outdoor"),
    ("Bags & accessories", "handbags"), ("Bath", "bath"),
    ("Apparel", "apparel"), ("Dinnerware", "dinnerware"),
    ("Kitchen appliances", "appliances"),
]
GROUPS = {
    "drinkware": "home", "cookware": "home", "bedding": "home",
    "serveware": "home", "bath": "home", "dinnerware": "home", "appliances": "home",
    "bags": "travel", "luggage": "travel", "outdoor": "travel",
    "handbags": "lifestyle", "electronics": "lifestyle", "apparel": "lifestyle",
}


CATEGORIES.sort(key=lambda c: [
    'handbags','bedding','bath','cookware','appliances','dinnerware','serveware',
    'drinkware','bags','luggage','apparel','outdoor','electronics'
].index(c[1]))

def image(key, alt, cls="", loading="lazy"):
    return f'<img class="{cls}" src="{IMG[key]}" alt="{escape(alt)}" loading="{loading}" decoding="async">'


def button(label, href, kind="dark"):
    return f'<a class="button button-{kind}" href="{href}">{escape(label)}</a>'


def eyebrow(text):
    return f'<p class="eyebrow"><span class="eyebrow-line"></span>{escape(text)}</p>'


def page(path, title, description, content, active="", extra_head="", robots="index,follow"):
    navs = [("Home", "/"), ("Services", "/services/"), ("Products", "/products/"),
            ("Licensed Brands", "/license-exclusive-brands/"), ("About", "/about-us/")]
    nav = "".join(f'<a href="{href}" {"aria-current=page" if active == href else ""}>{label}</a>' for label, href in navs)
    canonical = BASE + path
    html = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}"><meta name="robots" content="{robots}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{BASE}{IMG['hero']}">
<link rel="icon" href="/assets/essell/essell-round-g2.png">
<link rel="stylesheet" href="/site-v5.css?v=17"><script src="/site.js?v=15" defer></script>
{extra_head}
</head><body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="header-inner wrap">
<a class="brand" href="/" aria-label="Essell Global home"><img src="/assets/essell/essell-wordmark.png" alt="Essell Global" width="192" height="64"></a>
<nav class="desktop-nav" aria-label="Main navigation">{nav}</nav>
<a class="header-cta" href="/contact-us/">Start a project</a>
<button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-nav"><span></span><span></span></button>
</div><nav class="mobile-nav" id="mobile-nav" aria-label="Mobile navigation" hidden>{nav}<a href="/private-label/">Private label</a><a href="/corporate-gifting/">Corporate gifting</a><a href="/contact-us/">Start a project</a></nav></header>
<main id="main">{content}</main>
<section class="site-cta"><div class="wrap site-cta-inner"><div>{eyebrow('Your next product starts here')}<h2>Have an idea? Let’s build on it.</h2><p>Tell us what you want to make, who it is for and when you need it.</p></div>{button('Start a conversation', '/contact-us/')}</div></section>
<footer class="footer"><div class="wrap footer-main"><div class="footer-brand"><a href="/"><img src="/assets/essell/essell-wordmark-white.png" alt="Essell Global" width="154" height="52"></a><p>Custom products, private label collections and branded merchandise for business clients.</p></div><div class="footer-links"><div><h3>Explore</h3><a href="/">Home</a><a href="/services/">Services</a><a href="/products/">Products</a><a href="/private-label/">Private label</a><a href="/corporate-gifting/">Corporate gifting</a><a href="/license-exclusive-brands/">Licensed brands</a></div><div><h3>Company</h3><a href="/about-us/">About us</a><a href="/contact-us/">Contact</a><a href="mailto:info@essellglobal.com">info@essellglobal.com</a></div></div></div><div class="wrap footer-bottom"><span>© Essell Global</span><span>Built around your product. Delivered for your business.</span><a href="/privacy-policy-and-legal-disclaimer/">Privacy & legal</a></div></footer>
</body></html>'''
    target = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html)


def section_intro(kicker, title, copy="", link=""):
    return f'<div class="section-heading">{eyebrow(kicker)}<div class="section-heading-row"><h2>{title}</h2><div>{f"<p>{copy}</p>" if copy else ""}{link}</div></div></div>'


def cards(items, cls="service-grid"):
    return '<div class="' + cls + '">' + ''.join(f'<article class="service-card"><span class="number">0{i}</span><h3>{title}</h3><p>{copy}</p></article>' for i, (title, copy) in enumerate(items, 1)) + '</div>'


def photo_cards(items, cls="photo-card-grid"):
    return '<div class="' + cls + '">' + ''.join(
        f'<article class="photo-card"><div class="photo-card-image">{image(key, alt)}</div><div class="photo-card-body"><span class="number">0{i}</span><h3>{title}</h3><p>{copy}</p></div></article>'
        for i, (title, copy, key, alt) in enumerate(items, 1)
    ) + '</div>'


def category_cards(items, limit=None):
    use = items[:limit] if limit else items
    return '<div class="category-grid">' + ''.join(f'<a class="category-card" id="category-{key}" href="/products/{key}/"><div class="category-image">{image(key, label + " product example")}</div><div class="category-label"><h3>{label}</h3></div></a>' for label, key in use) + '</div>'


def split_intro(kicker, title, copy, image_key, alt, cta_label="Discuss a project", reverse=False):
    return f'<section class="interior-hero {"interior-hero-reverse" if reverse else ""}"><div class="wrap interior-grid"><div class="interior-copy">{eyebrow(kicker)}<h1>{title}</h1><p class="lead">{copy}</p><div class="hero-actions">{button(cta_label,"/contact-us/")}</div></div><div class="interior-image">{image(image_key, alt, loading="eager")}</div></div></section>'


ICON_PATHS = {
    "idea": '<path d="M9 18h6m-5 4h4M8 15a6 6 0 1 1 8 0c-.7.6-1 1.2-1 2H9c0-.8-.3-1.4-1-2Z"/>',
    "tag": '<path d="M3 4h8l10 10-7 7L3 10V4Z"/><circle cx="7.5" cy="8.5" r="1.2"/>',
    "award": '<circle cx="12" cy="8" r="5"/><path d="m8 12-2 9 6-3 6 3-2-9"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18m-13 5h3m2 0h3"/>',
    "brief": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2h6v2m-6 5h6m-6 4h6m-6 4h4"/>',
    "sample": '<path d="m12 3 9 5v8l-9 5-9-5V8l9-5Zm-9 5 9 5 9-5m-9 5v8M8 5.2l9 5"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    "truck": '<path d="M3 6h12v11H3V6Zm12 5h4l3 3v3h-7M6 17h3m8 0h3"/><circle cx="7.5" cy="18" r="1.5"/><circle cx="18.5" cy="18" r="1.5"/>',
    "play": '<path d="m9 5 11 7-11 7Z" fill="currentColor" stroke="none"/>',
    "pause": '<path d="M8 5v14m8-14v14" stroke-width="3"/>',
}


def symbol(name):
    return f'<svg class="symbol symbol-{name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICON_PATHS[name]}</svg>'


def home():
    featured = [(label,key,label) for label,key in CATEGORIES[:6]]
    gallery = ''.join(
        f'<a class="v5-product" href="/products/{key}/"><div class="v5-product-image">{image(key, f"Illustrative {alt} concept")}</div><div class="v5-product-caption"><span>{label}</span></div></a>'
        for label, key, alt in featured
    )
    slides = [
        ("Custom product development", "From concept to collection.",
         "Custom product development, private label and branded merchandise for businesses worldwide.", "hero"),
        ("Continuity programs", "Make every reward memorable.",
         "Bring customers back with a series of gifts designed to be collected.", "bedding_hero"),
        ("Licensed and exclusive brands", "Bring the right brands to your audience.",
         "Explore brand opportunities for the audience, category and market you serve.", "cookware"),
        ("Global sourcing & logistics", "From first sample to final delivery.",
         "Coordinate sourcing, production, warehousing and shipment around your timeline.", "ship"),
    ]
    photos = ''.join(image(key, "", "is-active" if i == 0 else "", "eager" if i == 0 else "lazy")
                     for i, (_, _, _, key) in enumerate(slides))
    dots = ''.join(
        f'<button type="button" data-hero-dot data-kicker="{escape(label)}" data-headline="{escape(title)}" '
        f'data-description="{escape(copy)}" aria-label="Show {escape(label)}" '
        f'aria-pressed="{str(i == 0).lower()}"></button>'
        for i, (label,title,copy,_) in enumerate(slides)
    )
    content = f'''<section class="v5-hero" aria-label="Featured capabilities">
<div class="v5-hero-image">{photos}</div>
<div class="wrap v5-hero-inner"><div class="v5-hero-copy">
<p class="eyebrow"><span class="eyebrow-line"></span><span data-hero-kicker>{escape(slides[0][0])}</span></p>
<h1 data-hero-title>{escape(slides[0][1])}</h1>
<p data-hero-description>{escape(slides[0][2])}</p>
<div class="hero-actions">{button("Discuss your project", "/contact-us/")}{button("Explore products", "/products/", "outline")}</div>
</div><div class="hero-controls" aria-label="Choose a featured capability" hidden><div class="hero-dots" hidden aria-hidden="true">{dots}</div><button type="button" class="hero-arrow hero-prev" aria-label="Previous slide" data-hero-prev>‹</button><button type="button" class="hero-arrow hero-next" aria-label="Next slide" data-hero-next>›</button></div></div></section>

<section class="v5-section v5-offerings" id="capabilities"><div class="wrap"><div class="v5-section-intro"><div><p class="eyebrow">Our expertise</p><h2>How can we help?</h2></div><p>From product development to global delivery, we help businesses create merchandise that connects with their customers. Explore the solutions that fit your next project.</p></div><div class="v5-offering-list"><a href="/services/"><img src="/assets/essell-current/development-v4.png" alt="" loading="lazy"><div class="service-tile-copy"><h3>Product development</h3><p>From initial concepts and material selection to samples and finished products.</p><span class="service-arrow" aria-hidden="true">↗</span></div></a><a href="/private-label/"><img src="/assets/essell-current/handbags.jpeg" alt="" loading="lazy"><div class="service-tile-copy"><h3>Private label &amp; branded merchandise</h3><p>Develop distinctive products and packaging that reflect your brand.</p><span class="service-arrow" aria-hidden="true">↗</span></div></a><a href="/services/#continuity"><img src="/assets/essell-current/bedding-hero.jpg" alt="" loading="lazy"><div class="service-tile-copy"><h3>Loyalty &amp; continuity programs</h3><p>Build coordinated merchandise programs that encourage repeat engagement.</p><span class="service-arrow" aria-hidden="true">↗</span></div></a><a href="/license-exclusive-brands/"><img src="/assets/essell-current/cookware-ceramic.jpeg" alt="" loading="lazy"><div class="service-tile-copy"><h3>Licensed &amp; exclusive brands</h3><p>Explore relevant brand opportunities for your market and audience.</p><span class="service-arrow" aria-hidden="true">↗</span></div></a><a href="/corporate-gifting/"><img src="/assets/essell-current/drinkware-v4.png" alt="" loading="lazy"><div class="service-tile-copy"><h3>Corporate &amp; promotional gifting</h3><p>Create meaningful merchandise for recognition, campaigns and events.</p><span class="service-arrow" aria-hidden="true">↗</span></div></a><a href="/services/#sourcing"><img src="/assets/essell-current/luggage-v4.png" alt="" loading="lazy"><div class="service-tile-copy"><h3>Global sourcing &amp; logistics</h3><p>Coordinate sourcing, production, quality requirements and delivery.</p><span class="service-arrow" aria-hidden="true">↗</span></div></a></div></div></section>
<section class="v5-section v5-gallery-section"><div class="wrap"><div class="catalog-heading"><div><p class="eyebrow">Our product categories</p><h2>Explore products.</h2><p class="catalog-intro">Discover a versatile range of collections for retail, gifting and loyalty programs.</p></div>{button('Browse all products','/products/','text')}</div><div class="v5-product-grid">{gallery}</div></div></section>
<section class="textile-film editorial-film" id="collection-film" aria-label="Home textiles collection film"><div class="wrap film-heading"><p class="eyebrow">A closer look</p><h2>Designed for everyday living.</h2><p>Explore our home textile collection in motion.</p></div><video autoplay muted loop playsinline preload="metadata" poster="/assets/essell-current/bedding-hero.jpg" aria-label="Home textiles collection film" src="/assets/essell-current/home-textile-commercial.mp4"></video></section>
{brand_portfolio(moving=True)}
<section class="editorial-more"><div class="wrap"><div class="catalog-heading"><div><p class="eyebrow">Beyond the everyday</p><h2>More ways to build your collection.</h2></div><a class="button button-text" href="/products/">View all categories</a></div><div class="editorial-more-grid"><a href="/products/luggage/"><img src="/assets/essell-current/luggage-v4.png" alt="Travel &amp; luggage" loading="lazy"><h3>Travel &amp; luggage <span aria-hidden="true">↗</span></h3></a><a href="/products/electronics/"><img src="/assets/essell-current/electronics-v4.png" alt="Electronics" loading="lazy"><h3>Electronics <span aria-hidden="true">↗</span></h3></a><a href="/products/outdoor/"><img src="/assets/essell-current/outdoor-v4.png" alt="Outdoor &amp; lifestyle" loading="lazy"><h3>Outdoor &amp; lifestyle <span aria-hidden="true">↗</span></h3></a><a href="/products/drinkware/"><img src="/assets/essell-current/drinkware-v4.png" alt="Drinkware" loading="lazy"><h3>Drinkware <span aria-hidden="true">↗</span></h3></a></div></div></section>
<section class="editorial-markets"><div class="wrap"><p class="eyebrow">Who we work with</p><h2>Different markets. One creative partner.</h2><div class="market-links"><a href="/private-label/">Retail &amp; private label <span>↗</span></a><a href="/services/#continuity">Casino loyalty &amp; incentives <span>↗</span></a><a href="/corporate-gifting/">Corporate gifting &amp; promotional programs <span>↗</span></a></div></div></section>
<section class="v5-section v5-process"><div class="wrap"><h2>How it works</h2><div class="v5-process-grid"><div><span class="section-symbol">{symbol("brief")}</span><h3>Share the brief</h3><p>Audience, product, quantity, budget and timing.</p></div><div><span class="section-symbol">{symbol("sample")}</span><h3>Shape the product</h3><p>Options, materials, branding and samples.</p></div><div><span class="section-symbol">{symbol("check")}</span><h3>Confirm the details</h3><p>Review the product and packaging before final approval.</p></div><div><span class="section-symbol">{symbol("truck")}</span><h3>Plan delivery</h3><p>Confirm destinations and delivery timing.</p></div></div></div></section>
'''
    schema = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Essell Global","url":"https://www.essellglobal.com/","email":"info@essellglobal.com","description":"Custom product development, private label collections, licensed brand opportunities and branded merchandise for business clients."}</script>'
    page('/', 'Essell Global | Custom Product Development & Private Label', 'Essell Global develops custom products, private label collections and branded merchandise for business clients across retail, corporate and incentive programs.', content, '/', extra_head=schema)


def services():
    content = split_intro('What we do','The right product, made for your business.','From custom product ideas to private label collections and branded programs, Essell helps clients turn a brief into something tangible, distinctive and ready to deliver.','design','Illustrative product development worktable')
    content += f'<section class="section wrap">{section_intro("Our services","One partner. More possibilities.","Start with a product, a brand idea or an audience. We will help shape the right program for your goals and price point.")}{photo_cards([("Custom product development","Create a product around your idea, reference or specific requirements.","design","Illustrative product concept work"),("Private label collections","Build products and packaging with your own brand identity.","brand_product","Illustrative branded handbag"),("Licensed brand opportunities","Discuss brand-led products suited to your audience, subject to rights and availability.","handbags","Illustrative handbag collection"),("Corporate & promotional merchandise","Choose products that make client relationships, events and recognition memorable.","drinkware","Illustrative drinkware products"),("Product collections","Bring several categories together into a cohesive retail or incentive range.","bedding","Illustrative bedding collection"),("Logistics & delivery","Coordinate the practical route from approved product to the final destination.","luggage","Illustrative travel luggage")],"photo-card-grid photo-card-grid-three")}</section>'
    content += f'<section class="section private-label-feature"><div class="wrap private-label-grid"><div>{image("apparel","Apparel example for a private label program")}</div><div>{eyebrow("Custom & private label")}<h2>Make it unmistakably yours.</h2><p>Develop the product, presentation and packaging around your customer. We can help you choose the right level of customization for your category, quantity and budget.</p><ul class="check-list"><li>Original concepts or adapted products</li><li>Branding and packaging options</li><li>Samples before final approval</li></ul>{button("Explore private label","/private-label/")}</div></div></section>'
    content += f'<section class="section process-section"><div class="wrap process-grid"><div>{eyebrow("A simple path")}<h2>See the idea take shape.</h2><p>We make it easy to begin and give your team clear decisions at each stage.</p>{button("Tell us your idea","/contact-us/")}</div><div class="process-list"><div><span>01</span><strong>Share your brief</strong><p>Tell us about the audience, product, quantity, budget and timing.</p></div><div><span>02</span><strong>Review directions</strong><p>Explore product ideas, materials and branding options.</p></div><div><span>03</span><strong>Approve your product</strong><p>Review samples and confirm the final details.</p></div><div><span>04</span><strong>Plan delivery</strong><p>Agree on timing and the route to your destination.</p></div></div></div></section>'
    content += f'<section class="section wrap" id="continuity">{section_intro("Continuity programs","Give customers something to come back for.","Build a coordinated series of products for loyalty, incentives and repeat engagement. For example, a four-week gifting program can release one coordinated item each week. We can help plan the assortment, packaging, and delivery schedule.")}<div class="logistics-feature" id="sourcing"><div>{image("ship","Container ship transporting goods")}</div><div><h2>Global sourcing &amp; warehousing</h2><p>We coordinate product sourcing, production schedules, warehousing and shipping. Share your delivery locations and dates so we can plan storage and distribution around your rollout.</p>{button("Plan your program","/contact-us/?interest=Continuity%20programs")}</div></div></section>'
    page('/services/','Custom Product & Private Label Services | Essell Global','Explore custom product development, private label, licensed brand opportunities, branded merchandise and logistics support with Essell Global.',content,'/services/')


def products():
    content = f'<section class="page-banner products-intro"><div class="wrap"><h1>Product categories</h1><p class="lead">Explore products for private label, retail and gifting programs.</p></div></section>'
    content += f'<section class="wrap product-gallery products-grid" id="categories" aria-label="Browse product categories">{category_cards(CATEGORIES)}<div class="catalog-brief"><div><h2>Looking for something else?</h2><p>Tell us what you want to make, source or customize.</p></div>{button("Start a project","/contact-us/")}</div></section>'
    page('/products/','Product Categories & Private Label Solutions | Essell Global','Explore custom products across categories including home, travel, apparel, drinkware and electronics for custom products, private label and branded merchandise.',content,'/products/')


COLLECTIONS.update({'handbags': [('handbags', '/assets/essell-current/handbags.jpeg')], 'bedding': [('bedding', '/assets/essell-current/bedding-v4.png'), ('bedding christmas', '/assets/essell-current/bedding-christmas.jpeg')], 'bath': [('bath', '/assets/essell-current/bath-v4.png'), ('bath spa', '/assets/essell-current/bath-spa.jpeg')], 'dinnerware': [('Dinnerware collection', '/assets/essell-current/dinnerware-v4.png'), ('Golden dinnerware collection', '/assets/essell-current/dinnerware-golden.jpeg')], 'serveware': [('serveware', '/assets/essell-current/serveware-v4.png'), ('kitchen linen', '/assets/essell-current/kitchen-linen.jpeg')]})

def category_pages():
    for label,key in CATEGORIES:
        examples=COLLECTIONS.get(key) or [(label,IMG[key])]
        if key == 'cookware': examples=[('Ceramic cookware','/assets/essell-current/cookware-ceramic.jpeg'),('Cookware collection','/assets/essell-current/cookware-sizzle.jpeg')]
        cards=''.join(f'<figure><a href="{src}" data-gallery-image aria-label="View {escape(name)} image full size"><img src="{src}" alt="{escape(name)} product example" loading="lazy"></a><figcaption>{escape(name.replace("-"," ").title())}</figcaption></figure>' for name,src in examples)
        content=f'<section class="page-banner products-intro"><div class="wrap"><a href="/products/#categories">All product categories</a>{eyebrow("The Essell collection")}<h1>{escape(label)}</h1><p class="lead">Explore product directions for your next collection, gifting program or private label brief.</p>{button("Discuss this collection","/contact-us/?interest="+quote(label))}</div></section><section class="wrap collection-section"><div class="collection-gallery">{cards}</div><p class="gallery-note">Product imagery presents collection concepts. Materials, specifications, colors and availability are confirmed for your brief. Select an image to view it full size.</p><dialog class="gallery-dialog" aria-label="Product image"><button type="button" data-gallery-close>Close</button><img alt=""></dialog></section><section class="section wrap">{section_intro("Made around your brief","Let’s shape your collection.","Tell us the quantity, target price, branding and delivery date you have in mind.",button("Start a conversation","/contact-us/?interest="+quote(label)))}</section>'
        related = [c for c in CATEGORIES if c[1] != key and GROUPS[c[1]] == GROUPS[key]][:3]
        if related:
            content += f'<section class="section wrap"><h2>Related categories</h2>{category_cards(related)}</section>'
        page('/products/'+key+'/' ,label+' | Essell Global','Explore '+label+' collections and custom product possibilities with Essell Global.',content,'/products/')


def private_label():
    content = split_intro('Custom OEM & private label','A product that looks, feels and sells like yours.','Develop a new product or shape an existing direction around your specifications, customer and brand. From concept to samples and final delivery, we help make the details work together.','apparel','Illustrative customized apparel product','Discuss private label')
    content += f'<section class="section wrap">{section_intro("What we can shape","More than a logo on a product.","The right level of customization depends on the category, quantity and product brief.")}{photo_cards([("Custom product development","Develop specifications, materials and form around a product idea or reference.","design","Illustrative product design review"),("Brand & packaging","Plan labels, decoration, packaging and presentation for the way you sell.","brand_product","Illustrative branded product"),("Coordinated collections","Build a related group of products across one or more categories.","bedding","Illustrative home textile collection")],"photo-card-grid photo-card-grid-three")}</section>'
    content += f'<section class="section private-label-feature"><div class="wrap private-label-grid"><div>{image("hero","Illustrative range of consumer products")}</div><div>{eyebrow("From idea to approval")}<h2>A clear route to your collection.</h2><p>Bring us your product concept, reference image or target category. We can help define the details, review samples and prepare the finished product for your clients.</p><ul class="check-list"><li>Define audience, price point and intended channel</li><li>Review product details and samples</li><li>Agree packaging and presentation</li><li>Plan final delivery</li></ul>{button("See product categories","/products/")}</div></div></section>'
    content += f'<section class="section wrap related-section">{section_intro("More possibilities","Build on your private label idea.","Explore other ways to create a product program with Essell.")}<div class="related-links"><a href="/products/"><span>All categories</span><strong>Explore products</strong></a><a href="/license-exclusive-brands/"><span>Brand programs</span><strong>Explore licensed options</strong></a></div></section>'
    page('/private-label/','Custom OEM & Private Label Product Development | Essell Global','Develop custom OEM and private label products with Essell Global, from product concept and samples to branding, packaging and delivery.',content)


def gifting():
    content = split_intro('Corporate gifting','Gifts that move people. Programs that move smoothly.','Create a branded product experience for employees, clients, guests and loyalty members. We shape the product and delivery plan around your goals.','drinkware','Drinkware product example for corporate gifting','Plan a gifting program')
    content += f'<section class="section wrap">{section_intro("Built for your moment","More meaning in every detail.","A memorable gift starts with knowing who it is for and what you want it to say.")}{cards([("Employee recognition","Mark milestones and show appreciation with products selected for your team."),("Customer & client gifting","Create a considered touchpoint for relationships that matter."),("Loyalty & incentives","Build a product program that gives people a reason to engage."),("Events & promotions","Make your campaign or event memorable with products tailored to the moment.")])}</section>'
    content += f'<section class="section showcase-section"><div class="wrap">{section_intro("Product inspiration","A starting point for your brief.","Your program can span one product or a coordinated collection.",button("Browse all products","/products/","text"))}{category_cards([CATEGORIES[i] for i in (0,2,4,5,6,8)],6)}</div></section>'
    content += f'<section class="section wrap related-section">{section_intro("More ways to work together","Go beyond a single gifting brief.","Essell also supports private label collections and licensed brand opportunities.")}<div class="related-links"><a href="/license-exclusive-brands/"><span>Licensed & exclusive brands</span><strong>Explore brand programs</strong></a><a href="/private-label/"><span>Your brand</span><strong>Explore private label</strong></a></div></section>'
    page('/corporate-gifting/','Corporate Gifting & Promotional Products | Essell Global','Develop branded corporate gifts, employee recognition products, loyalty incentives and promotional programs with Essell Global.',content,'/corporate-gifting/')


def markets():
    content = f'<section class="page-banner compact"><div class="wrap">{eyebrow("Explore Essell Global")}<h1>Products for your market</h1><p class="lead">Explore routes for retail, corporate gifting and loyalty programs.</p><div class="hero-actions">{button("Browse products","/products/")}{button("Explore brands","/license-exclusive-brands/","text")}</div></div></section>'
    content += f'<section class="section wrap"><div class="market-paths"><article><h2>Retail</h2><p>Develop custom products and packaging for your own assortment.</p>{button("Explore private label","/private-label/","text")}</article><article><h2>Corporate gifting</h2><p>Plan branded gifts for events, teams and customers.</p>{button("Explore corporate gifting","/corporate-gifting/","text")}</article><article><h2>Loyalty and incentives</h2><p>Build a collection that can be released over several dates.</p>{button("Explore continuity programs","/services/#continuity","text")}</article></div></section>'
    page('/markets/','Programs | Essell Global','Explore Essell Global product programs.',content,robots='noindex,follow')


def about():
    content = split_intro('About Essell','A product partner built for business.','Essell Global works with business clients to create custom merchandise, private label collections and branded product programs. We bring product thinking and practical delivery together.','design','Designer reviewing a product concept')
    content += f'<section class="section wrap about-story"><div>{eyebrow("Our approach")}<h2>Start with what the product needs to do.</h2></div><div><p>Who will use it? What should it say about your brand? What price point and timing matter? These questions shape every product direction we bring to the table.</p><p>We support focused product requests and broader collections across retail, corporate, hospitality and incentive programs.</p>{button("Explore our services","/services/","text")}</div></section>'
    content += f'<section class="section value-section"><div class="wrap">{section_intro("What you can expect","A partner who understands the whole brief.")}{photo_cards([("Product imagination","Ideas shaped by your audience, brand and price point.","serveware","Illustrative serveware product"),("Room to customize","Choose the details that make a product work for your business.","brand_product","Illustrative branded product"),("A clear route forward","Review options and samples before the finished product is delivered.","luggage","Illustrative travel products")],"photo-card-grid photo-card-grid-three")}</div></section>'
    content += f'<section class="section wrap about-markets"><div>{eyebrow("Who we work with")}<h2>Made for ambitious clients and their audiences.</h2><p>Retail teams, private label brands, corporate merchandise groups, hospitality businesses and incentive providers each need products that fit a different moment. We tailor the brief to that moment.</p>{button("Explore products","/products/")}</div><div>{image("bags","Travel bag products for business merchandise programs")}</div></section>'
    page('/about-us/','About Essell Global | B2B Product Development Partner','Essell Global helps business clients create custom products, private label collections, licensed opportunities and branded merchandise.',content,'/about-us/')


BRANDS = [
    ("Jessica Moore", None), ("kathy ireland", None), ("London Skye", None),
    ("Hell’s Kitchen", None), ("Guy Fieri", None), ("Chef Line", None),
    ("Cuisinart", None), ("Sevenfold", None),
    ("Essell 24/7", "/assets/essell/essell-wordmark.png"),
    ("Bella", None), ("Jim Beam", None), ("Serenity Home", None),
    ("Vanessa Williams", None), ("Auto Fads", None),
]


def brand_portfolio(moving=False):
    cards = ''.join(
        f'<li class="brand-mark"><img src="{logo}" alt="{escape(name)}" loading="lazy"></li>'
        if logo else f'<li class="brand-mark"><span>{escape(name)}</span></li>'
        for name, logo in BRANDS
    )
    track = f'<ul class="brand-mark-list">{cards}</ul>'
    if moving:
        track += f'<ul class="brand-mark-list brand-mark-copy" aria-hidden="true">{cards}</ul>'
    action = button("Explore brand programs", "/license-exclusive-brands/", "text") if moving else ''
    motion = ' brand-marquee' if moving else ''
    return f'<section class="brand-portfolio"><div class="wrap"><div class="brand-portfolio-heading"><div><h2>{"Licensed and exclusive brands" if moving else "Brand portfolio"}</h2><p>Explore brand opportunities for retail, gifting and incentives. Availability depends on product, market and program.</p></div></div><div class="brand-mark-viewport{motion}"><div class="brand-mark-track">{track}</div></div>{action}</div></section>'


def brands():
    content = f'<nav class="breadcrumb wrap" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span>Licensed & exclusive brands</span></nav>'
    content += f'<section class="page-banner products-intro"><div class="wrap"><h1>Licensed and exclusive brands</h1><p class="lead">Develop branded merchandise and exclusive collections for retail, gifting and incentives.</p>{button("Discuss brand opportunities","/contact-us/?interest=Licensed%20brands")}</div></section>'
    content += brand_portfolio()
    content += f'<section class="section brand-offerings"><div class="wrap">{section_intro("Three ways to build","Choose the brand route that fits your program.","Start with a name people know, a product unique to your channel, or a brand of your own.")}{photo_cards([("Licensed brand merchandise","Explore suitable branded products and collections for your audience and channel.","brand_product","Illustrative branded handbag product"),("Exclusive product programs","Develop a distinctive product or range for your clients, campaign or retail space.","cookware","Illustrative cookware collection"),("Private label development","Create products and packaging that carry your own name and identity.","apparel","Illustrative apparel collection")],"photo-card-grid photo-card-grid-three")}</div></section>'
    content += f'<section class="section brand-process"><div class="wrap brand-process-grid"><div>{eyebrow("Make the right match")}<h2>Tell us the audience. We’ll explore the product.</h2><p>Share the market, category, quantity and price point you have in mind. We can then discuss suitable brand and product routes, including the approvals needed for a licensed program.</p>{button("Start a brand conversation","/contact-us/?interest=Licensed%20brands")}</div><div class="brand-process-image">{image("luggage","Illustrative travel product collection")}</div></div></section>'
    content += f'<section class="section wrap faq-section">{section_intro("Brand program questions","A useful place to begin.")}<div class="faq-grid"><details><summary>What is a licensed brand product program?</summary><p>It is a merchandise program that uses a brand name or identity with the appropriate rights and approvals for the product and market.</p></details><details><summary>Can Essell develop an exclusive collection?</summary><p>We can discuss product concepts and collections developed for a particular client, audience or sales channel.</p></details><details><summary>Which brands are available?</summary><p>Availability depends on the product category, territory and program. Tell us your brief and we can discuss relevant opportunities.</p></details><details><summary>Can we use our own brand instead?</summary><p>Yes. Our private label service can develop products and packaging around your own name and identity.</p></details></div></section>'
    schema = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://www.essellglobal.com/"},{"@type":"ListItem","position":2,"name":"Licensed & exclusive brands","item":"https://www.essellglobal.com/license-exclusive-brands/"}]}</script>'
    page('/license-exclusive-brands/','Licensed Brands & Exclusive Product Programs | Essell Global','Explore licensed brand merchandise, exclusive product programs and private label collections for retail, corporate gifting and incentives with Essell Global.',content,'/license-exclusive-brands/',extra_head=schema)


def contact():
    form_hint = "Send the project details directly to Essell." if CONTACT_ENDPOINT else "Prepare your project details in your email app, then send them to our team."
    submit_label = "Send enquiry" if CONTACT_ENDPOINT else "Open email draft"
    content = f'<section class="contact-section"><div class="wrap contact-grid"><div class="contact-copy">{eyebrow("Contact us")}<h1>Let’s make your next idea real.</h1><p class="lead">Tell us what you want to create. A useful first brief includes the product, audience, quantity, budget and target date.</p><div class="contact-details"><div><span>Email</span><a href="mailto:info@essellglobal.com">info@essellglobal.com</a></div><div><span>Based in</span><strong>Newark, California</strong></div></div></div><div class="contact-card"><h2>Start a conversation</h2><p>{form_hint}</p><form id="contact-form" data-endpoint="{escape(CONTACT_ENDPOINT)}"><div class="field-row"><label>Full name<input name="name" autocomplete="name" required></label><label>Work email<input name="email" type="email" autocomplete="email" required></label></div><label>Company<input name="company" autocomplete="organization"></label><label>What are you interested in?<select name="interest"><option value="">Select an area</option><option>Custom product development</option><option>Private labeling</option><option>Licensed brands</option><option>Corporate gifting</option><option>Product collections</option><option>Global sourcing & warehousing</option><option>Continuity programs</option><option>Other</option></select></label><label>Tell us about your project<textarea name="message" rows="5" placeholder="Product ideas, quantities, timeline and any details that would help us understand your brief" required></textarea></label><button class="button button-dark" type="submit">{submit_label}</button><p class="form-status" id="form-status" role="status"></p></form></div></div></section>'
    page('/contact-us/','Contact Essell Global | Start a Custom Product Project','Contact Essell Global to discuss custom product development, private label programs, licensed brands and corporate merchandise.',content)


def privacy():
    content = f'<section class="page-banner compact"><div class="wrap">{eyebrow("Website information")}<h1>Privacy & legal</h1><p class="lead">This local preview is under review before publication.</p></div></section><section class="section wrap legal-copy"><h2>Privacy notice in preparation</h2><p>The previous exported page contained placeholder legal text. A complete privacy policy must be approved and added before these changes are published.</p><p>For questions about this website or your information, contact <a href="mailto:info@essellglobal.com">info@essellglobal.com</a>.</p></section>'
    page('/privacy-policy-and-legal-disclaimer/','Privacy & Legal | Essell Global','Information about the Essell Global website and contact details for privacy questions.',content,robots='noindex,follow')


if __name__ == '__main__':
    for fn in (home, services, products, private_label, gifting, markets, about, brands, contact, privacy, category_pages):
        fn()
    urls = ['/', '/services/', '/products/', '/private-label/', '/corporate-gifting/', '/about-us/', '/license-exclusive-brands/', '/contact-us/']
    urls += [f'/products/{key}/' for _,key in CATEGORIES]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += ''.join(f'  <url><loc>{BASE}{path}</loc></url>\n' for path in urls)
    (ROOT / 'sitemap.xml').write_text(sitemap + '</urlset>\n')
    print('Built 23 local pages')
