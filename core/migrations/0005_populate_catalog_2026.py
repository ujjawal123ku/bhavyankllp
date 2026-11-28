from django.db import migrations


CATEGORIES = [
    ("Rice", 0),
    ("Whole spices & powder", 1),
    ("Millets & grains", 2),
    ("Peanuts, pulses & agro", 3),
    ("Bag department", 4),
]

PRODUCTS = [
    (
        "Basmati rice", "basmati-rice", "Rice", "1006",
        "1121, 1509, Pusa, Sella, Steam",
        "Extra-long and long grain basmati rice varieties, aged and processed for distinct aroma and exceptional elongation.",
        "Grain length (up to 8.4 mm), grade, moisture (max 12.5%) and broken percentage shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        0
    ),
    (
        "Non-basmati rice", "non-basmati-rice", "Rice", "1006",
        "Sona Masoori, IR64, Parboiled, White raw, Broken",
        "High-demand non-basmati rice varieties for international markets, parboiled or white raw.",
        "Grain length, grade, packing size, sortex percentage and broken percentage (5%, 10%, 25%, 100%) shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        1
    ),
    (
        "Chilli", "chilli", "Whole spices & powder", "0904",
        "Whole or powder",
        "Whole dried red chilli and red chilli powder. Adds heat and rich deep red colour.",
        "Grade, colour value (ASTA 60 to 140+) and pungency (SHU heat levels) shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        2
    ),
    (
        "Cumin", "cumin", "Whole spices & powder", "0909",
        "Whole or powder",
        "Warm, earthy and aromatic seed, machine-cleaned and sortex-sorted for export.",
        "Purity (98% / 99% / 99.5% sortex), volatile oil and moisture shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        3
    ),
    (
        "Fennel", "fennel", "Whole spices & powder", "0909",
        "Whole or powder",
        "Sweet, mild anise flavour green fennel seeds and powder in export packaging.",
        "Size, vibrant green color grade, volatile oil and purity percentage shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        4
    ),
    (
        "Turmeric", "turmeric", "Whole spices & powder", "0910",
        "Whole or powder",
        "Golden-yellow colour and earthy taste. Whole turmeric fingers and finely milled powder.",
        "Curcumin content (2% to 5%+), moisture and grade requirements shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        5
    ),
    (
        "Fenugreek", "fenugreek", "Whole spices & powder", "0910",
        "Whole or powder",
        "Slightly bitter, nutty seed. Machine cleaned and graded for international export.",
        "Machine clean / sortex purity (99%), moisture and specifications shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        6
    ),
    (
        "Black pepper", "black-pepper", "Whole spices & powder", "0904",
        "Whole or powder",
        "Sharp, pungent everyday spice. High piperine content black peppercorns and ground pepper.",
        "Density (500 to 550+ g/l GL), pinheads percentage and moisture requirements shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        7
    ),
    (
        "Coriander", "coriander", "Whole spices & powder", "0909",
        "Whole or powder",
        "Citrusy, mild aromatic coriander seeds (whole or split) and ground powder in export bags.",
        "Whole / split percentage, purity (98% to 99.5%) and aroma grade shared on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        8
    ),
    (
        "Mustard seed", "mustard-seed", "Whole spices & powder", "1207",
        "Whole or powder",
        "Pungent seed for cooking, oil extraction and pickling. Cleaned and machine sorted.",
        "Small, medium and bold grain sizes (black/brown/yellow), purity and oil content on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        9
    ),
    (
        "Millet", "millet", "Millets & grains", "1008",
        "Whole millets",
        "Whole millets for bulk orders. High in nutritional value, dietary fibre, and naturally gluten-free.",
        "Varieties (Pearl / Bajra, Finger / Ragi, Foxtail), moisture and purity shared on request.",
        "Bulk bags",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        10
    ),
    (
        "Sorghum", "sorghum", "Millets & grains", "1007",
        "White sorghum",
        "White sorghum grain in bulk packing for food manufacturing and industrial trade.",
        "Colour, sortex purity, grain size and moisture shared on request.",
        "Bulk bags",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        11
    ),
    (
        "Barley", "barley", "Millets & grains", "1003",
        "Barley grain",
        "Barley grain for bulk orders, suitable for human nutrition, animal feed, and malting.",
        "Hulled, pearled or feed grade; test weight and moisture shared on request.",
        "Bulk bags",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        12
    ),
    (
        "Quinoa", "quinoa", "Millets & grains", "1008",
        "Quinoa seed",
        "Quinoa in bulk packing. Nutrient-dense, protein-rich whole superfood seeds.",
        "Sortex purity (99.9%), saponin-free washed, moisture and grade shared on request.",
        "Bulk bags",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        13
    ),
    (
        "Peanuts", "peanuts", "Peanuts, pulses & agro", "1202",
        "In shell and kernels, bold and java",
        "Peanuts available in shell and as shelled kernels, in premium bold and java types.",
        "Count per ounce (e.g. 38/42, 40/50, 50/60, 60/70), aflatoxin guarantee, oil and moisture levels on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        14
    ),
    (
        "Pulses", "pulses", "Peanuts, pulses & agro", "0713",
        "Bulk packing",
        "Packed in bulk for international buyers. Premium lentils, chickpeas, and split pulses.",
        "Variety (Chickpeas, Toor/Pigeon peas, Moong, Urad), caliber, sortex quality and moisture on request.",
        "Bulk bags or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        15
    ),
    (
        "Makhana", "makhana", "Peanuts, pulses & agro", "On request",
        "On request",
        "Fox nuts (popped lotus seed). Light, high protein and naturally gluten-free in bulk or retail packs.",
        "Grading by soot size (4+ soot, 5+ soot, 6+ soot), handpicked quality and moisture on request.",
        "Bulk or retail packs",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        16
    ),
    (
        "Maize", "maize", "Peanuts, pulses & agro", "1005",
        "Bulk packing",
        "Yellow and white maize for bulk trade, animal feed formulations and food processing.",
        "Moisture (max 14%), protein content, broken kernels and foreign matter shared on request.",
        "Bulk bags",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        17
    ),
    (
        "Jute bag", "jute-bag", "Bag department", "6305",
        "Jute bags",
        "Natural fibre jute bags for packing rice, grains, pulses, and peanuts. Biodegradable and heavy-duty.",
        "Dimensions, GSM, twill/hessian weave, and load capacity (25 kg, 50 kg, 100 kg) shared on request.",
        "Bales or bundles on request",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        18
    ),
    (
        "PP bag", "pp-bag", "Bag department", "6305",
        "Woven PP bags",
        "Woven polypropylene bags for bulk packing of rice, grains, and pulses. High tensile strength and moisture protection.",
        "Dimensions, GSM, custom color/printing, liner options and load capacity shared on request.",
        "Bales or bundles on request",
        "20 ft or 40 ft container, or part load",
        "EXW, FOB, CIF",
        19
    ),
]


def populate_catalog(apps, schema_editor):
    Category = apps.get_model("core", "Category")
    Product = apps.get_model("core", "Product")

    # Rename legacy categories if present
    cat_map = {}
    for name, order in CATEGORIES:
        # Check if legacy "Makhana, millets & grains" exists and needs renaming
        if name == "Millets & grains":
            legacy = Category.objects.filter(name="Makhana, millets & grains").first()
            if legacy:
                legacy.name = name
                legacy.order = order
                legacy.save()
                cat_map[name] = legacy
                continue
        cat, _ = Category.objects.get_or_create(name=name, defaults={"order": order})
        cat.order = order
        cat.save()
        cat_map[name] = cat

    # Handle legacy "Rice" product if it exists
    legacy_rice = Product.objects.filter(name="Rice").first()
    if legacy_rice:
        legacy_rice.name = "Basmati rice"
        legacy_rice.slug = "basmati-rice"
        legacy_rice.save()

    # Populate/update all 20 products
    for name, slug, cat_name, hs, varieties, desc, spec, pack, load, terms, order in PRODUCTS:
        cat = cat_map[cat_name]
        prod = Product.objects.filter(slug=slug).first() or Product.objects.filter(name=name).first()
        if prod:
            prod.name = name
            prod.slug = slug
            prod.category = cat
            prod.hs_code = hs
            prod.varieties = varieties
            prod.description = desc
            prod.specification = spec
            prod.packing = pack
            prod.loading = load
            prod.trade_terms = terms
            prod.order = order
            prod.is_active = True
            prod.save()
        else:
            Product.objects.create(
                name=name,
                slug=slug,
                category=cat,
                hs_code=hs,
                varieties=varieties,
                description=desc,
                specification=spec,
                packing=pack,
                loading=load,
                trade_terms=terms,
                order=order,
                is_active=True,
            )

    # Clean up any obsolete empty categories (e.g. old "Peanuts" or "Makhana, millets & grains")
    Category.objects.filter(products__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [("core", "0004_product_hs_code_product_loading_product_packing_and_more")]
    operations = [migrations.RunPython(populate_catalog, migrations.RunPython.noop)]
