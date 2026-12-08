"""Build the local static Essell Global preview from the supplied export assets."""
from pathlib import Path
from html import escape
from urllib.parse import quote

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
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
    ("Small appliances", "appliances"),
]
GROUPS = {
    "drinkware": "home", "cookware": "home", "bedding": "home",
    "serveware": "home", "bath": "home", "dinnerware": "home", "appliances": "home",
    "bags": "travel", "luggage": "travel", "outdoor": "travel",
    "handbags": "lifestyle", "electronics": "lifestyle", "apparel": "lifestyle",
}


CATEGORIES.sort(key=lambda c: ['handbags','bedding','bath','cookware','dinnerware','serveware','drinkware','bags','luggage','appliances','apparel','outdoor','electronics'].index(c[1]))

CATEGORIES.sort(key=lambda c: ['handbags','bedding','bath','cookware','dinnerware','serveware','drinkware','bags','luggage','appliances','apparel','outdoor','electronics'].index(c[1]))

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
<link rel="stylesheet" href="/site-v5.css?v=6"><script src="/site.js?v=6" defer></script>
{extra_head}
</head><body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="header-inner wrap">
<a class="brand" href="/" aria-label="Essell Global home"><img src="/assets/essell/essell-wordmark.png" alt="Essell Global" width="192" height="64"></a>
<nav class="desktop-nav" aria-label="Main navigation">{nav}</nav>
<a class="header-cta" href="/contact-us/">Let’s talk <span aria-hidden="true">↗</span></a>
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
    return '<div class="category-grid">' + ''.join(f'<a class="category-card" id="category-{key}" href="/products/{key}/"><div class="category-image">{image(key, label + " product example")}</div><div class="category-label"><h3>{label}</h3><span aria-hidden="true">↗</span></div></a>' for label, key in use) + '</div>'


def split_intro(kicker, title, copy, image_key, alt, cta_label="Discuss a project", reverse=False):
    return f'<section class="interior-hero {"interior-hero-reverse" if reverse else ""}"><div class="wrap interior-grid"><div class="interior-copy">{eyebrow(kicker)}<h1>{title}</h1><p class="lead">{copy}</p><div class="hero-actions">{button(cta_label,"/contact-us/")}</div></div><div class="interior-image">{image(image_key, alt, loading="eager")}</div></div></section>'


def home():
    featured = [(label,key,label) for label,key in CATEGORIES[:6]]
    gallery = ''.join(
        f'<a class="v5-product" href="/products/{key}/"><div class="v5-product-image">{image(key, f"Illustrative {alt} concept")}</div><div class="v5-product-caption"><span>{label}</span><span aria-hidden="true">↗</span></div></a>'
        for label, key, alt in featured
    )
    content = f'''<section class="v5-hero"><div class="v5-hero-image">{image('handbags','Handbag collection',loading='eager')}{image('bedding','Bedding collection')}{image('cookware','Cookware collection')}</div><div class="v5-hero-shade"></div><div class="wrap v5-hero-inner"><div class="v5-hero-copy">{eyebrow('Custom product development / Private label / Brand programs')}<h1>Your one-stop partner for <em>custom products.</em></h1><p>Custom development, private label, global sourcing and brand programs. From your first idea to a collection ready for your audience.</p><div class="hero-actions">{button('Discuss your project','/contact-us/')}{button('Explore products','/products/','text')}</div></div><div class="hero-controls" aria-label="Slideshow controls"><button type="button" data-hero-prev aria-label="Previous collection">Previous</button><span data-hero-label>Bags</span><button type="button" data-hero-next aria-label="Next collection">Next</button><button type="button" data-hero-pause aria-label="Pause slideshow">Pause</button></div></div></section>
<section class="v5-credibility"><div class="wrap"><span>ONE PRODUCT PARTNER</span><p>Ideas. Products. Brands. Delivery.</p><a href="/services/">See how we work <span aria-hidden="true">↗</span></a></div></section>
<section class="v5-section wrap v5-offerings" id="capabilities"><div class="v5-section-intro"><div>{eyebrow('What we do')}<h2>Your brief can start anywhere.</h2></div><p>Bring us a new idea, a product you want to improve, or a range you want to build. We connect product development, presentation and delivery around your commercial goals.</p></div><div class="v5-offering-list"><a href="/services/"><span>01</span><h3>Custom product development</h3><p>Products shaped around your audience, specifications and price point.</p><b aria-hidden="true">↗</b></a><a href="/private-label/"><span>02</span><h3>Private label & branded merchandise</h3><p>Distinctive products and packaging with your own brand identity.</p><b aria-hidden="true">↗</b></a><a href="/license-exclusive-brands/"><span>03</span><h3>Licensed & exclusive brands</h3><p>Brand-led opportunities tailored to the category and market.</p><b aria-hidden="true">↗</b></a><a href="/services/"><span>04</span><h3>Global sourcing & logistics</h3><p>Connect product sourcing, production planning and delivery around your brief.</p><b aria-hidden="true">↗</b></a><a href="/services/#continuity"><span>05</span><h3>Continuity programs</h3><p>Coordinated collections and scheduled releases that give customers a reason to return.</p><b aria-hidden="true">↗</b></a><a href="/services/#continuity"><span>05</span><h3>Continuity programs</h3><p>Coordinated collections and scheduled releases that give customers a reason to return.</p><b aria-hidden="true">↗</b></a></div></section>
<section class="v5-section v5-gallery-section"><div class="wrap"><div class="v5-section-intro"><div>{eyebrow('Product range')}<h2>Built across categories.</h2></div><div><p>Explore a selection of directions. The product you need may be in a category you have not considered yet.</p>{button('See all 13 categories','/products/','text')}</div></div><div class="v5-product-grid">{gallery}</div></div></section>
<section class="v5-section v5-process"><div class="wrap"><div class="v5-section-intro"><div>{eyebrow('How it works')}<h2>One clear path from idea to arrival.</h2></div><p>We keep the conversation focused on decisions your team can make and the finished product you need.</p></div><div class="v5-process-grid"><div><span>01 / DISCOVER</span><h3>Share the brief</h3><p>Audience, product, quantity, budget and timing.</p></div><div><span>02 / DEVELOP</span><h3>Shape the product</h3><p>Options, materials, branding and samples.</p></div><div><span>03 / APPROVE</span><h3>Confirm the details</h3><p>Review the product and packaging before final approval.</p></div><div><span>04 / DELIVER</span><h3>Move it forward</h3><p>Coordinate completion and delivery.</p></div></div></div></section>
<section class="v5-brand-block"><div class="v5-brand-photo">{image('handbags','Illustrative Essell handbag collection')}</div><div class="v5-brand-copy">{eyebrow('Licensed & exclusive brands')}<h2>A stronger story on the product.</h2><p>Explore recognized brand opportunities, exclusive concepts and private label programs for retail, gifting and incentives. Rights and availability are discussed for each brief.</p>{button('Explore brand programs','/license-exclusive-brands/')}</div></section>
<section class="v5-section wrap faq-section">{section_intro('Questions','Start with a conversation.')}<div class="faq-grid"><details><summary>Can you develop a product from an idea?</summary><p>Yes. Share your concept, audience, quantity and target price point so we can discuss the right development route.</p></details><details><summary>Can the product carry our brand?</summary><p>Yes. Private label and branded merchandise programs can include product decoration, packaging and presentation.</p></details><details><summary>What categories do you cover?</summary><p>Our current range includes home, kitchen, travel, bath, drinkware, apparel, electronics and more. The category list is a starting point, not a limit.</p></details><details><summary>Can you support delivery?</summary><p>Yes. We can coordinate logistics and delivery planning as part of a product program.</p></details></div></section>'''
    schema = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Essell Global","url":"https://www.essellglobal.com/","email":"info@essellglobal.com","description":"Custom product development, private label collections, licensed brand opportunities and branded merchandise for business clients."}</script>'
    page('/', 'Essell Global | Custom Product Development & Private Label', 'Essell Global develops custom products, private label collections and branded merchandise for business clients across retail, corporate and incentive programs.', content, '/', extra_head=schema)


def services():
    content = split_intro('What we do','The right product, made for your business.','From custom product ideas to private label collections and branded programs, Essell helps clients turn a brief into something tangible, distinctive and ready to deliver.','design','Illustrative product development worktable')
    content += f'<section class="section wrap">{section_intro("Our services","One partner. More possibilities.","Start with a product, a brand idea or an audience. We will help shape the right program for your goals and price point.")}{photo_cards([("Custom product development","Create a product around your idea, reference or specific requirements.","design","Illustrative product concept work"),("Private label collections","Build products and packaging with your own brand identity.","brand_product","Illustrative branded handbag"),("Licensed brand opportunities","Discuss brand-led products suited to your audience, subject to rights and availability.","handbags","Illustrative handbag collection"),("Corporate & promotional merchandise","Choose products that make client relationships, events and recognition memorable.","drinkware","Illustrative drinkware products"),("Product collections","Bring several categories together into a cohesive retail or incentive range.","bedding","Illustrative bedding collection"),("Logistics & delivery","Coordinate the practical route from approved product to the final destination.","luggage","Illustrative travel luggage")],"photo-card-grid photo-card-grid-three")}</section>'
    content += f'<section class="section private-label-feature"><div class="wrap private-label-grid"><div>{image("apparel","Apparel example for a private label program")}</div><div>{eyebrow("Custom & private label")}<h2>Make it unmistakably yours.</h2><p>Develop the product, presentation and packaging around your customer. We can help you choose the right level of customization for your category, quantity and budget.</p><ul class="check-list"><li>Original concepts or adapted products</li><li>Branding and packaging options</li><li>Samples before final approval</li></ul>{button("Explore private label","/private-label/")}</div></div></section>'
    content += f'<section class="section process-section"><div class="wrap process-grid"><div>{eyebrow("A simple path")}<h2>See the idea take shape.</h2><p>We make it easy to begin and give your team clear decisions at each stage.</p>{button("Tell us your idea","/contact-us/")}</div><div class="process-list"><div><span>01</span><strong>Share your brief</strong><p>Tell us about the audience, product, quantity, budget and timing.</p></div><div><span>02</span><strong>Review directions</strong><p>Explore product ideas, materials and branding options.</p></div><div><span>03</span><strong>Approve your product</strong><p>Review samples and confirm the final details.</p></div><div><span>04</span><strong>Plan delivery</strong><p>Agree on timing and the route to your destination.</p></div></div></div></section>'
    content += f'<section class="section wrap" id="continuity">{section_intro("Continuity programs","Give customers something to come back for.","Build a coordinated series of products for loyalty, incentives and repeat engagement. Plan the assortment, presentation and release schedule around your audience.")}<div class="logistics-feature"><div>{image("ship","Container ship transporting goods")}</div><div><h2>Global sourcing. Coordinated delivery.</h2><p>Bring product selection, sourcing, production planning and shipping together with one partner. Share your destination and program schedule so delivery can be planned from the start.</p>{button("Plan your program","/contact-us/?interest=Continuity%20programs")}</div></div></section>'
    page('/services/','Custom Product & Private Label Services | Essell Global','Explore custom product development, private label, licensed brand opportunities, branded merchandise and logistics support with Essell Global.',content,'/services/')


def products():
    content = split_intro('Product categories','Products for the people you serve.','Explore merchandise for retail, private label, corporate, loyalty and promotional programs. Start with any category and shape the finished product around your brief.','hero','Illustrative range of product categories','Discuss a product')
    content += f'<section class="section wrap product-gallery" id="categories">{section_intro("Explore all categories","Thirteen starting points. No limits on the conversation.","See every category at a glance. Each one can lead to custom products, private label collections or branded merchandise.")}{category_cards(CATEGORIES)}</section>'
    page('/products/','Product Categories & Private Label Solutions | Essell Global','Explore 13 product categories including home, travel, apparel, drinkware and electronics for custom products, private label and branded merchandise.',content,'/products/')


COLLECTIONS.update({'handbags': [('handbags', '/assets/essell-current/handbags.jpeg')], 'bedding': [('bedding', '/assets/essell-current/bedding-v4.png'), ('bedding christmas', '/assets/essell-current/bedding-christmas.jpeg')], 'bath': [('bath', '/assets/essell-current/bath-v4.png'), ('bath spa', '/assets/essell-current/bath-spa.jpeg')], 'dinnerware': [('dinnerware', '/assets/essell-current/dinnerware-v4.png')], 'serveware': [('serveware', '/assets/essell-current/serveware-v4.png'), ('kitchen linen', '/assets/essell-current/kitchen-linen.jpeg')]})

def category_pages():
    for label,key in CATEGORIES:
        examples=COLLECTIONS.get(key) or [(label,IMG[key])]
        if key == 'cookware': examples=[('Ceramic cookware','/assets/essell-current/cookware-ceramic.jpeg'),('Cookware collection','/assets/essell-current/cookware-sizzle.jpeg')]+examples
        cards=''.join(f'<figure><a href="{src}" target="_blank" rel="noopener" aria-label="View {escape(name)} image full size"><img src="{src}" alt="{escape(name)} product example" loading="lazy"></a><figcaption>{escape(name.replace("-"," ").title())}</figcaption></figure>' for name,src in examples)
        content=f'<section class="page-banner compact"><div class="wrap"><a href="/products/">All product categories</a>{eyebrow("The Essell collection")}<h1>{escape(label)}</h1><p class="lead">Explore product directions for your next collection, gifting program or private label brief.</p>{button("Discuss this collection","/contact-us/?interest="+quote(label))}</div></section><section class="section wrap"><div class="collection-gallery">{cards}</div><p class="gallery-note">Product imagery presents collection concepts. Materials, specifications, colors and availability are confirmed for your brief. Select an image to view it full size.</p></section><section class="section wrap">{section_intro("Made around your brief","Let’s shape your collection.","Tell us the quantity, target price, branding and delivery date you have in mind.",button("Start a conversation","/contact-us/?interest="+quote(label)))}</section>'
        page('/products/'+key+'/',label+' | Essell Global','Explore '+label+' collections and custom product possibilities with Essell Global.',content,'/products/')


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
    content = f'<section class="page-banner compact"><div class="wrap">{eyebrow("Explore Essell Global")}<h1>Find your next product opportunity.</h1><p class="lead">See our products, services and licensed brand opportunities.</p><div class="hero-actions">{button("Browse products","/products/")}{button("Explore brands","/license-exclusive-brands/","text")}</div></div></section>'
    page('/markets/','Programs | Essell Global','Explore Essell Global product programs.',content,robots='noindex,follow')


def about():
    content = split_intro('About Essell','A product partner built for business.','Essell Global works with business clients to create custom merchandise, private label collections and branded product programs. We bring product thinking and practical delivery together.','design','Designer reviewing a product concept')
    content += f'<section class="section wrap about-story"><div>{eyebrow("Our approach")}<h2>Start with what the product needs to do.</h2></div><div><p>Who will use it? What should it say about your brand? What price point and timing matter? These questions shape every product direction we bring to the table.</p><p>We support focused product requests and broader collections across retail, corporate, hospitality and incentive programs.</p>{button("Explore our services","/services/","text")}</div></section>'
    content += f'<section class="section value-section"><div class="wrap">{section_intro("What you can expect","A partner who understands the whole brief.")}{photo_cards([("Product imagination","Ideas shaped by your audience, brand and price point.","serveware","Illustrative serveware product"),("Room to customize","Choose the details that make a product work for your business.","brand_product","Illustrative branded product"),("A clear route forward","Review options and samples before the finished product is delivered.","luggage","Illustrative travel products")],"photo-card-grid photo-card-grid-three")}</div></section>'
    content += f'<section class="section wrap about-markets"><div>{eyebrow("Who we work with")}<h2>Made for ambitious clients and their audiences.</h2><p>Retail teams, private label brands, corporate merchandise groups, hospitality businesses and incentive providers each need products that fit a different moment. We tailor the brief to that moment.</p>{button("Explore products","/products/")}</div><div>{image("bags","Travel bag products for business merchandise programs")}</div></section>'
    page('/about-us/','About Essell Global | B2B Product Development Partner','Essell Global helps business clients create custom products, private label collections, licensed opportunities and branded merchandise.',content,'/about-us/')


def brands():
    content = f'<nav class="breadcrumb wrap" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span>Licensed & exclusive brands</span></nav>'
    content += f'<section class="brand-hero"><div class="wrap brand-hero-grid"><div class="brand-hero-copy">{eyebrow("Licensed & exclusive brands")}<h1>Recognizable brands. <em>Remarkable products.</em></h1><p class="lead">Explore licensed brand merchandise and exclusive product programs for retail, gifting and incentives. Essell Global helps you find an approach that fits your clients, channel and commercial goals.</p><div class="hero-actions">{button("Discuss brand opportunities","/contact-us/?interest=Licensed%20brands")}{button("Explore products","/products/","text")}</div></div><div class="brand-hero-image">{image("handbags","Illustrative handbag collection for a brand-led program",loading="eager")}</div></div></section>'
    content += f'<section class="section wrap brand-intro">{section_intro("A stronger product story","The brand can be the reason people choose it.","A familiar name can bring recognition to a merchandise program. An exclusive collection can give clients something they cannot find everywhere else.")}<div class="brand-points"><p>We can discuss licensed brand opportunities from Essell’s portfolio, develop exclusive product ideas, or create a collection under your own private label.</p><p>Each conversation starts with the audience, product category, quantity and intended market. Brand use and product availability depend on rights, territory and approval.</p></div></section>'
    content += f'<section class="section brand-offerings"><div class="wrap">{section_intro("Three ways to build","Choose the brand route that fits your program.","Start with a name people know, a product unique to your channel, or a brand of your own.")}{photo_cards([("Licensed brand merchandise","Explore suitable branded products and collections for your audience and channel.","brand_product","Illustrative branded handbag product"),("Exclusive product programs","Develop a distinctive product or range for your clients, campaign or retail space.","cookware","Illustrative cookware collection"),("Private label development","Create products and packaging that carry your own name and identity.","apparel","Illustrative apparel collection")],"photo-card-grid photo-card-grid-three")}</div></section>'
    content += f'<section class="section wrap brand-categories">{section_intro("Across product categories","A brand program can go beyond one item.","Explore possibilities across home, travel, drinkware and lifestyle products. These images are illustrative; specific brands and products are discussed for each brief.",button("Browse all categories","/products/","text"))}{category_cards([CATEGORIES[i] for i in (0,1,2,4)],4)}</section>'
    content += f'<section class="section brand-process"><div class="wrap brand-process-grid"><div>{eyebrow("Make the right match")}<h2>Tell us the audience. We’ll explore the product.</h2><p>Share the market, category, quantity and price point you have in mind. We can then discuss suitable brand and product routes, including the approvals needed for a licensed program.</p>{button("Start a brand conversation","/contact-us/?interest=Licensed%20brands")}</div><div class="brand-process-image">{image("luggage","Illustrative travel product collection")}</div></div></section>'
    content += f'<section class="section wrap faq-section">{section_intro("Brand program questions","A useful place to begin.")}<div class="faq-grid"><details><summary>What is a licensed brand product program?</summary><p>It is a merchandise program that uses a brand name or identity with the appropriate rights and approvals for the product and market.</p></details><details><summary>Can Essell develop an exclusive collection?</summary><p>We can discuss product concepts and collections developed for a particular client, audience or sales channel.</p></details><details><summary>Which brands are available?</summary><p>Availability depends on the product category, territory and program. Tell us your brief and we can discuss relevant opportunities.</p></details><details><summary>Can we use our own brand instead?</summary><p>Yes. Our private label service can develop products and packaging around your own name and identity.</p></details></div></section>'
    schema = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://www.essellglobal.com/"},{"@type":"ListItem","position":2,"name":"Licensed & exclusive brands","item":"https://www.essellglobal.com/license-exclusive-brands/"}]}</script>'
    page('/license-exclusive-brands/','Licensed Brands & Exclusive Product Programs | Essell Global','Explore licensed brand merchandise, exclusive product programs and private label collections for retail, corporate gifting and incentives with Essell Global.',content,'/license-exclusive-brands/',extra_head=schema)


def contact():
    content = f'<section class="contact-section"><div class="wrap contact-grid"><div class="contact-copy">{eyebrow("Contact us")}<h1>Let’s make your next idea real.</h1><p class="lead">Tell us what you want to create. A useful first brief includes the product, audience, quantity, budget and target date.</p><div class="contact-details"><div><span>Email</span><a href="mailto:info@essellglobal.com">info@essellglobal.com</a></div><div><span>Based in</span><strong>California, USA</strong></div></div></div><div class="contact-card"><h2>Start a conversation</h2><p>Enter your details to prepare an email in your mail app. Please send it there to reach our team.</p><form id="contact-form"><div class="field-row"><label>Full name<input name="name" autocomplete="name" required></label><label>Work email<input name="email" type="email" autocomplete="email" required></label></div><label>Company<input name="company" autocomplete="organization"></label><label>What are you interested in?<select name="interest"><option value="">Select an area</option><option>Custom product development</option><option>Private labeling</option><option>Licensed brands</option><option>Corporate gifting</option><option>Product collections</option><option>Logistics & delivery</option><option>Other</option></select></label><label>Tell us about your project<textarea name="message" rows="5" placeholder="Product ideas, quantities, timeline and any details that would help us understand your brief" required></textarea></label><button class="button button-dark" type="submit">Prepare email</button><p class="form-status" id="form-status" role="status"></p></form></div></div></section>'
    page('/contact-us/','Contact Essell Global | Start a Custom Product Project','Contact Essell Global to discuss custom product development, private label programs, licensed brands and corporate merchandise.',content)


def privacy():
    content = f'<section class="page-banner compact"><div class="wrap">{eyebrow("Website information")}<h1>Privacy & legal</h1><p class="lead">This local preview is under review before publication.</p></div></section><section class="section wrap legal-copy"><h2>Privacy notice in preparation</h2><p>The previous exported page contained placeholder legal text. A complete privacy policy must be approved and added before these changes are published.</p><p>For questions about this website or your information, contact <a href="mailto:info@essellglobal.com">info@essellglobal.com</a>.</p></section>'
    page('/privacy-policy-and-legal-disclaimer/','Privacy & Legal | Essell Global','Information about the Essell Global website and contact details for privacy questions.',content,robots='noindex,follow')


if __name__ == '__main__':
    for fn in (home, services, products, private_label, gifting, markets, about, brands, contact, privacy, category_pages):
        fn()
    print('Built 23 local pages')
