from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost, Category, Product


class SiteTests(TestCase):
    def test_seed_data(self):
        self.assertEqual(Category.objects.count(), 5)
        self.assertEqual(Product.objects.count(), 20)
        self.assertEqual(BlogPost.objects.count(), 6)

    def test_pages_render(self):
        for name in ["home", "about", "products", "gallery", "blog", "contact", "privacy", "terms"]:
            r = self.client.get(reverse(name))
            self.assertEqual(r.status_code, 200, name)
            self.assertContains(r, 'data-page="%s"' % name)
            self.assertContains(r, "Bhavyank Global Exim LLP")

    def test_product_and_blog_detail(self):
        p = Product.objects.get(name="Turmeric")
        r = self.client.get(p.get_absolute_url())
        self.assertContains(r, "<h1>Turmeric</h1>", html=False)
        self.assertContains(r, "HS Heading 0910")
        b = BlogPost.objects.first()
        self.assertContains(self.client.get(b.get_absolute_url()), b.title)

    def test_legacy_rice_redirect(self):
        r = self.client.get("/products/rice/")
        self.assertRedirects(r, "/products/basmati-rice/", status_code=301)

    def test_bag_department_products(self):
        jute = Product.objects.get(name="Jute bag")
        self.assertEqual(jute.category.name, "Bag department")
        self.assertEqual(jute.hs_code, "6305")
        r = self.client.get(jute.get_absolute_url())
        self.assertEqual(r.status_code, 200)

    def test_inactive_product_hidden(self):
        p = Product.objects.get(name="Basmati rice")
        p.is_active = False
        p.save()
        self.assertEqual(self.client.get(p.get_absolute_url()).status_code, 404)
        self.assertNotContains(self.client.get(reverse("products")), 'data-name="Basmati rice"')

    def test_dynamic_product_and_order(self):
        c = Category.objects.first()
        Product.objects.create(name="Test Item", category=c, description="x", order=1)
        Product.objects.filter(name="Basmati rice").update(order=30)
        html = self.client.get(reverse("products")).content.decode()
        self.assertLess(html.index('data-name="Test Item"'), html.index('data-name="Basmati rice"'))
        self.assertLess(html.index('data-name="Chilli"'), html.index('data-name="Basmati rice"'))

    def test_art_svg_and_seo(self):
        r = self.client.get(reverse("product_art", args=["chilli"]))
        self.assertEqual(r["Content-Type"], "image/svg+xml")
        self.assertIn(b"<svg", r.content)
        self.assertContains(self.client.get(reverse("robots")), "Sitemap:")
        self.assertContains(self.client.get(reverse("sitemap")), "/products/turmeric/")

    def test_qr_and_leaders_in_page(self):
        r = self.client.get(reverse("home"))
        self.assertContains(r, "QR code with contact details")
        self.assertContains(r, "Nirali B. Brahmbhatt")
        self.assertContains(r, "Bhupendra Thakor")

    def test_admin_requires_login(self):
        r = self.client.get("/admin/")
        self.assertEqual(r.status_code, 302)
        User = get_user_model()
        User.objects.create_superuser("boss", "b@x.com", "a-long-secret-123")
        self.client.login(username="boss", password="a-long-secret-123")
        for m in ["category", "product", "blogpost"]:
            self.assertEqual(self.client.get("/admin/core/%s/" % m).status_code, 200)

    def test_move_to_top_action(self):
        from django.contrib.admin.sites import site
        ma = site._registry[Product]
        ma.move_to_top(None, Product.objects.filter(name__in=["Peanuts", "Millet"]))
        names = list(Product.objects.values_list("name", flat=True))
        self.assertEqual(set(names[:2]), {"Peanuts", "Millet"})

    def test_every_product_has_a_picture_file(self):
        import os
        from django.conf import settings
        for p in Product.objects.all():
            self.assertTrue(p.image_url.startswith("/static/img/"), p.name)
            rel = p.image_url.replace("/static/", "")
            self.assertTrue(os.path.exists(os.path.join(settings.BASE_DIR, "static", rel)), p.name)

    def test_all_20_products_detail_and_art(self):
        prods = list(Product.objects.filter(is_active=True))
        self.assertEqual(len(prods), 20)
        for p in prods:
            r = self.client.get(p.get_absolute_url())
            self.assertEqual(r.status_code, 200, f"Failed on product: {p.slug}")
            self.assertContains(r, p.name)
            self.assertContains(r, p.category.name)
            if p.hs_code:
                self.assertContains(r, f"HS Heading {p.hs_code}")
            # Test art endpoint
            r_art = self.client.get(reverse("product_art", args=[p.slug]))
            self.assertEqual(r_art.status_code, 200, f"Art failed on: {p.slug}")
            self.assertEqual(r_art["Content-Type"], "image/svg+xml")
            self.assertIn(b"<svg", r_art.content)

    def test_all_6_blog_posts_detail(self):
        posts = list(BlogPost.objects.filter(is_published=True))
        self.assertEqual(len(posts), 6)
        for b in posts:
            r = self.client.get(b.get_absolute_url())
            self.assertEqual(r.status_code, 200, f"Failed on blog post: {b.slug}")
            self.assertContains(r, b.title)

    def test_all_products_and_posts_in_sitemap(self):
        r = self.client.get(reverse("sitemap"))
        self.assertEqual(r.status_code, 200)
        content = r.content.decode("utf-8")
        for p in Product.objects.filter(is_active=True):
            self.assertIn(p.get_absolute_url(), content, f"Missing in sitemap: {p.slug}")
        for b in BlogPost.objects.filter(is_published=True):
            self.assertIn(b.get_absolute_url(), content, f"Missing in sitemap: {b.slug}")

    def test_search_text_properties(self):
        for p in Product.objects.all():
            st = p.search_text
            self.assertIn(p.name.lower(), st)
            self.assertIn(p.category.name.lower(), st)
            if p.hs_code:
                self.assertIn(p.hs_code.lower(), st)
            if p.varieties:
                self.assertIn(p.varieties.lower(), st)

    def test_product_spec_pdf_downloads_all_20_products(self):
        for p in Product.objects.filter(is_active=True):
            r = self.client.get(reverse("product_spec_sheet", args=[p.slug]))
            self.assertEqual(r.status_code, 200, f"Spec sheet failed for {p.slug}")
            self.assertEqual(r["Content-Type"], "application/pdf")
            self.assertGreater(len(r.content), 1000, f"Spec sheet empty for {p.slug}")
            self.assertTrue(r.content.startswith(b"%PDF"), f"Not valid PDF for {p.slug}")

    def test_product_spec_page_layout_elements(self):
        p = Product.objects.get(slug="basmati-rice")
        r = self.client.get(p.get_absolute_url())
        self.assertContains(r, "Technical Specifications")
        self.assertContains(r, "Packing &amp; Container Loading")
        self.assertContains(r, "Quality Testing &amp; Export Compliance")
        self.assertContains(r, "Download spec sheet (PDF)")
        self.assertContains(r, "Average raw grain length")
        self.assertContains(r, "8.3 mm and above")
        self.assertContains(r, "1006.30.20")
        self.assertContains(r, '"@type": "Product"')

    def test_makhana_and_quinoa_hs_specifications(self):
        from core.specs import get_specs
        makhana = Product.objects.get(slug="makhana")
        self.assertNotEqual(makhana.hs_code.lower(), "on request")
        self.assertIn("1904", makhana.hs_code)
        m_spec = get_specs("makhana")
        self.assertEqual(m_spec["hs"], "1904.10.20")

        q_spec = get_specs("quinoa")
        millet_spec = get_specs("millet")
        self.assertNotEqual(q_spec["hs"], millet_spec["hs"])
        self.assertEqual(q_spec["hs"], "1008.50.00")
        self.assertEqual(millet_spec["hs"], "1008.21.00")
