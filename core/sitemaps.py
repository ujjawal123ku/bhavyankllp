from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import BlogPost, Product


class StaticSitemap(Sitemap):
    priority = 0.7

    def items(self):
        return ["home", "about", "products", "gallery", "blog", "contact", "privacy", "terms"]

    def location(self, item):
        return reverse(item)


class ProductSitemap(Sitemap):
    priority = 0.8

    def items(self):
        return Product.objects.filter(is_active=True)


class BlogSitemap(Sitemap):
    priority = 0.6

    def items(self):
        return BlogPost.objects.filter(is_published=True)

    def lastmod(self, obj):
        return obj.date


SITEMAPS = {"pages": StaticSitemap, "products": ProductSitemap, "blog": BlogSitemap}
