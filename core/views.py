import json
import urllib.parse

from django.conf import settings
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.templatetags.static import static
from django.utils.safestring import mark_safe
from django.views.decorators.cache import cache_control

from . import art
from .models import BlogPost, Category, Product

NAME = settings.SITE_NAME
META = {
    "home": ("%s | Rice, Spices and Peanuts Exporters, Gujarat" % NAME,
             "%s exports rice, whole spices and powders, makhana, millet and peanuts from Gujarat, India. Build your enquiry and send it on WhatsApp or email." % NAME),
    "about": ("About Us | %s" % NAME, "About %s, our leadership and how we work with farms, mills and processors." % NAME),
    "products": ("Products | %s" % NAME, "Rice, chilli, cumin, fennel, turmeric, fenugreek, makhana, black pepper, coriander, mustard seed, millet and peanuts for export."),
    "gallery": ("Gallery | %s" % NAME, "Photos of our products and trade exhibitions."),
    "blog": ("Blog | %s" % NAME, "Guides and news on exporting spices, rice, makhana and peanuts."),
    "contact": ("Contact Us | %s" % NAME, "Contact %s on WhatsApp or email, and find our offices on Google Maps." % NAME),
    "privacy": ("Privacy Policy | %s" % NAME, "How %s handles your enquiry details." % NAME),
    "terms": ("Terms and Conditions | %s" % NAME, "Terms and conditions for enquiries and orders with %s." % NAME),
}
STATIC_META = {k: {"title": v[0], "description": v[1]} for k, v in META.items()}
DEFAULT_IMAGE = "img/022f3596ce.jpg"   # spice bowls photo, used for social sharing when a page has none


def _ld(data):
    return mark_safe(json.dumps(data).replace("</", "<\\/"))


def _page(request, page, title=None, description=None, image=None, ld=None, **extra):
    t, d = META.get(page, (None, None))
    products = list(Product.objects.filter(is_active=True).select_related("category"))
    used = {p.category_id for p in products}
    cats = [c.name for c in Category.objects.all() if c.pk in used]
    posts = list(BlogPost.objects.filter(is_published=True))
    if image is None:
        image = request.build_absolute_uri(static(DEFAULT_IMAGE))
    ctx = {
        "page": page,
        "meta": {"title": title or t, "description": description or d, "image": image},
        "canonical": settings.SITE_URL + request.path,
        "products": products, "cat_names": cats, "posts": posts,
        "ld_json": [_ld({"@context": "https://schema.org", "@type": "WebSite",
                         "name": NAME, "url": settings.SITE_URL})] + [_ld(x) for x in (ld or [])],
    }
    ctx.update(extra)
    return render(request, "core/site.html", ctx)


def home(request): return _page(request, "home")
def about(request): return _page(request, "about")
def products(request): return _page(request, "products")
def gallery(request): return _page(request, "gallery")
def blog(request): return _page(request, "blog")


def contact(request):
    faq = [
        ("How do I get a quote?", "Add products in the enquiry builder and send it on WhatsApp or email. We will reply with pricing."),
        ("Which rice types do you export?", "All types, both basmati and non-basmati. Tell us the variety, grade and packing you need."),
        ("Can I get samples first?", "Yes, we can arrange samples for most products before you place an order. Ask us when you send your enquiry."),
        ("Who prepares the export documents?", "We do. Invoice, packing list and any certificates your destination needs are prepared by our team."),
        ("What if I need something not listed?", "Send us the product details. We will look for a supplier and tell you what is possible."),
    ]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return _page(request, "contact", ld=[ld])


def privacy(request): return _page(request, "privacy")
def terms(request): return _page(request, "terms")


def _crumb(*items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": settings.SITE_URL + u}
        for i, (n, u) in enumerate(items)]}


def product_detail(request, slug):
    if slug == "rice" and not Product.objects.filter(slug="rice", is_active=True).exists():
        from django.shortcuts import redirect
        return redirect("product_detail", slug="basmati-rice", permanent=True)
    p = get_object_or_404(Product.objects.select_related("category"), slug=slug, is_active=True)
    wa_extra = " (HS: %s)" % p.hs_code if p.hs_code else ""
    wa_text = urllib.parse.quote("Hello %s, I would like a quote for %s%s" % (NAME, p.name, wa_extra))
    img = request.build_absolute_uri(p.image_url)
    desc = (p.description or p.name)[:160]
    url = settings.SITE_URL + p.get_absolute_url()
    ld = [
        {"@context": "https://schema.org", "@type": "Product", "name": p.name,
         "description": desc, "image": img, "url": url, "category": p.category.name,
         "brand": {"@type": "Brand", "name": NAME},
         "manufacturer": {"@type": "Organization", "name": NAME}},
        _crumb(("Home", "/"), ("Products", "/products/"), (p.name, p.get_absolute_url())),
    ]
    return _page(request, "product", title="%s | %s" % (p.name, NAME), description=desc, image=img,
                 ld=ld, product=p, wa_text=wa_text)


def post_detail(request, slug):
    b = get_object_or_404(BlogPost, slug=slug, is_published=True)
    img = request.build_absolute_uri(b.image_url) if b.image_url else None
    ld = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": b.title,
         "description": b.summary, "image": img, "datePublished": b.date.isoformat(),
         "author": {"@type": "Organization", "name": NAME}, "publisher": {"@type": "Organization", "name": NAME},
         "mainEntityOfPage": settings.SITE_URL + b.get_absolute_url()},
        _crumb(("Home", "/"), ("Blog", "/blog/"), (b.title, b.get_absolute_url())),
    ]
    return _page(request, "post", title="%s | %s" % (b.title, NAME), description=b.summary, image=img,
                 ld=ld, post=b)


@cache_control(max_age=86400, public=True)
def product_art(request, slug):
    p = get_object_or_404(Product, slug=slug)
    return HttpResponse(art.product_svg(p.name), content_type="image/svg+xml")


def robots(request):
    admin_path = "/" + settings.ADMIN_URL
    body = "User-agent: *\nDisallow: %s\nSitemap: %s/sitemap.xml\n" % (admin_path, settings.SITE_URL)
    return HttpResponse(body, content_type="text/plain")
