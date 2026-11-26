from django.db import migrations
from django.utils.text import slugify

CATS = ["Rice", "Whole spices & powder", "Peanuts", "Makhana, millets & grains"]
RICE_SPEC = "Basmati: 1121, 1509, Pusa, Sella, Steam. Non-basmati: Sona Masoori, IR64, Parboiled, White raw, Broken."
PRODUCTS = [
    ("Rice", 0, "All types of rice, packed in bulk bags or retail packs.", RICE_SPEC),
    ("Chilli", 1, "Whole chilli and chilli powder, graded for colour and heat.", ""),
    ("Cumin", 1, "Whole cumin seed and powder, cleaned and graded.", ""),
    ("Fennel", 1, "Green fennel seed and powder in export packing.", ""),
    ("Turmeric", 1, "Whole fingers and powder with strong colour.", ""),
    ("Fenugreek", 1, "Whole fenugreek seed and powder.", ""),
    ("Makhana", 3, "Fox nuts (lotus seed) in bulk or retail packs.", ""),
    ("Black pepper", 1, "Whole peppercorns and ground pepper.", ""),
    ("Coriander", 1, "Whole coriander seed and powder in bulk bags.", ""),
    ("Mustard seed", 1, "Whole mustard seed, cleaned and sorted.", ""),
    ("Millet", 3, "Whole millets for bulk orders.", ""),
    ("Peanuts", 2, "In-shell peanuts and kernels, bold and java types.", ""),
]
POSTS = [
    ("How to choose export-grade spices", "2026-01-10", "Check colour, aroma, moisture and cleanliness, and ask for a specification sheet before you order."),
    ("Why makhana is growing worldwide", "2026-01-05", "Light, high in protein and naturally gluten free, makhana suits the fast-growing healthy snack market."),
    ("Documents needed for an export shipment", "2025-12-28", "Commercial invoice, packing list, bill of lading, certificate of origin and phytosanitary certificate, depending on product and destination."),
]


def seed(apps, schema_editor):
    Category = apps.get_model("core", "Category")
    Product = apps.get_model("core", "Product")
    BlogPost = apps.get_model("core", "BlogPost")
    cats = [Category.objects.create(name=n, order=i) for i, n in enumerate(CATS)]
    for i, (name, c, desc, spec) in enumerate(PRODUCTS):
        Product.objects.create(name=name, slug=slugify(name), category=cats[c], description=desc,
                               specification=spec or "Specifications shared on request.", order=i)
    for title, date, body in POSTS:
        BlogPost.objects.create(title=title, slug=slugify(title), date=date, body=body)


class Migration(migrations.Migration):
    dependencies = [("core", "0001_initial")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
