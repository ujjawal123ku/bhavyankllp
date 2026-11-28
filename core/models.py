from io import BytesIO

from django.core.files.base import ContentFile
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify
from PIL import Image

# Real product photos kept in static/img/products/, used until an image is uploaded in the admin.
STATIC_PHOTOS = {s: "img/products/%s.jpg" % s for s in (
    "rice", "basmati-rice", "non-basmati-rice", "chilli", "cumin", "fennel",
    "turmeric", "fenugreek", "black-pepper", "coriander", "mustard-seed",
    "millet", "sorghum", "barley", "quinoa", "peanuts", "pulses",
    "makhana", "maize", "jute-bag", "pp-bag")}


def shrink(field, max_side=1400):
    """Resize an uploaded image so pages stay fast. Called when a new file is saved."""
    if not field or getattr(field, "_committed", True):
        return
    try:
        img = Image.open(field)
        img.load()
    except Exception:
        return
    img.thumbnail((max_side, max_side))
    buf = BytesIO()
    if img.mode in ("RGBA", "P", "LA"):
        bg = Image.new("RGB", img.size, "white")
        bg.paste(img.convert("RGBA"), mask=img.convert("RGBA").split()[-1])
        img = bg
    else:
        img = img.convert("RGB")
    img.save(buf, "JPEG", quality=85, optimize=True)
    name = field.name.rsplit(".", 1)[0].rsplit("/", 1)[-1] + ".jpg"
    field.save(name, ContentFile(buf.getvalue()), save=False)


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers are listed first.")

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    description = models.TextField(blank=True)
    specification = models.CharField(max_length=600, blank=True, default="Specifications shared on request.")
    hs_code = models.CharField("HS code", max_length=30, blank=True, help_text="e.g. 1006, 0904, 6305")
    varieties = models.CharField(max_length=255, blank=True, help_text="Forms and varieties available.")
    packing = models.CharField(max_length=255, blank=True, default="Bulk bags or retail packs")
    loading = models.CharField(max_length=255, blank=True, default="20 ft or 40 ft container, or part load")
    trade_terms = models.CharField(max_length=120, blank=True, default="EXW, FOB or CIF")
    image = models.ImageField(upload_to="products/", blank=True, help_text="Optional. A drawing is shown if empty.")
    order = models.PositiveIntegerField(default=0, help_text="Position in the product list. Lower numbers first.")
    is_active = models.BooleanField("show on site", default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:140] or "product"
        shrink(self.image)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("product_detail", args=[self.slug])

    @property
    def image_url(self):
        from django.templatetags.static import static
        if self.image:
            return self.image.url
        if self.slug in STATIC_PHOTOS:
            return static(STATIC_PHOTOS[self.slug])
        return reverse("product_art", args=[self.slug])

    @property
    def search_text(self):
        parts = [self.name, self.category.name, self.description, self.specification, self.hs_code, self.varieties]
        return " ".join(p for p in parts if p).lower()


class BlogPost(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    date = models.DateField(default=timezone.localdate)
    body = models.TextField()
    image = models.ImageField(upload_to="blog/", blank=True)
    is_published = models.BooleanField("published", default=True)

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:170] or "post"
            slug, n = base, 2
            while BlogPost.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug, n = "%s-%d" % (base, n), n + 1
            self.slug = slug
        shrink(self.image)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("post_detail", args=[self.slug])

    @property
    def summary(self):
        t = " ".join(self.body.split())
        return t if len(t) <= 170 else t[:170].rsplit(" ", 1)[0] + "…"

    @property
    def image_url(self):
        from django.templatetags.static import static
        if self.image:
            try:
                if self.image.storage.exists(self.image.name):
                    return self.image.url
            except Exception:
                pass
        static_rel = "img/blog/%s.jpg" % self.slug
        from django.conf import settings
        if (settings.BASE_DIR / "static" / static_rel).exists():
            return static(static_rel)
        return ""
