import urllib.parse

from django.conf import settings
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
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


def _page(request, page, title=None, description=None, image=None, **extra):
    t, d = META.get(page, (None, None))
    products = list(Product.objects.filter(is_active=True).select_related("category"))
    used = {p.category_id for p in products}
    cats = [c.name for c in Category.objects.all() if c.pk in used]
    posts = list(BlogPost.objects.filter(is_published=True))
    ctx = {
        "page": page,
        "meta": {"title": title or t, "description": description or d, "image": image},
        "canonical": settings.SITE_URL + request.path,
        "products": products, "cat_names": cats, "posts": posts, "page_meta": STATIC_META,
    }
    ctx.update(extra)
    return render(request, "core/site.html", ctx)


def home(request): return _page(request, "home")
def about(request): return _page(request, "about")
def products(request): return _page(request, "products")
def gallery(request): return _page(request, "gallery")
def blog(request): return _page(request, "blog")
def contact(request): return _page(request, "contact")
def privacy(request): return _page(request, "privacy")
def terms(request): return _page(request, "terms")


def product_detail(request, slug):
    p = get_object_or_404(Product.objects.select_related("category"), slug=slug, is_active=True)
    wa_text = urllib.parse.quote("Hello %s, I would like a quote for %s" % (NAME, p.name))
    img = request.build_absolute_uri(p.image_url)
    desc = (p.description or p.name)[:160]
    return _page(request, "product", title="%s | %s" % (p.name, NAME), description=desc, image=img,
                 product=p, wa_text=wa_text)


def post_detail(request, slug):
    b = get_object_or_404(BlogPost, slug=slug, is_published=True)
    img = request.build_absolute_uri(b.image.url) if b.image else None
    return _page(request, "post", title="%s | %s" % (b.title, NAME), description=b.summary, image=img, post=b)


@cache_control(max_age=86400, public=True)
def product_art(request, slug):
    p = get_object_or_404(Product, slug=slug)
    return HttpResponse(art.product_svg(p.name), content_type="image/svg+xml")


def robots(request):
    admin_path = "/" + settings.ADMIN_URL
    body = "User-agent: *\nDisallow: %s\nSitemap: %s/sitemap.xml\n" % (admin_path, settings.SITE_URL)
    return HttpResponse(body, content_type="text/plain")
