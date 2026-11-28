from django.db import migrations
from django.utils.text import slugify


NEW_POSTS = [
    (
        "A Buyer's Guide to Indian Rice: Basmati vs Non-Basmati Varieties",
        "buyers-guide-indian-rice-basmati-vs-non-basmati",
        "2026-02-15",
        "blog/rice-export-guide.jpg",
        """India is the world's leading exporter of premium rice, with varieties categorized under HS Code 1006. For international importers, understanding the distinct characteristics between aromatic Basmati and high-volume Non-Basmati rice is critical for effective procurement.

Basmati Rice Varieties:
- 1121 Basmati: Renowned for its exceptional average grain length (up to 8.4 mm) and elongation ratio of over 2.5 times upon cooking. Ideal for gourmet dining, catering, and Middle Eastern markets.
- 1509 Basmati: A fast-cooking, highly aromatic long grain with slightly lower water absorption than 1121, making it a cost-effective choice for bulk buyers.
- Pusa Basmati: Recognized for its rich aroma and delicate texture, widely exported across Europe and North America.
- Sella (Parboiled) & Steam Basmati: Parboiling rice in paddy form before milling drives nutrients into the grain and strengthens its structure, minimizing breakage during transit and cooking. Steam processing ensures brilliant white luster while maintaining separate, non-sticky grains.

Non-Basmati Rice Varieties:
- Sona Masoori: A fragrant, lightweight medium grain popular across Asian and diaspora communities worldwide.
- IR64 (Raw and Parboiled): The global benchmark for commodity non-basmati rice, available in 5%, 10%, 25%, and 100% broken grades.
- Broken Grain Rice: Widely demanded for brewing, starch extraction, and animal nutrition.

Quality Parameters to Specify:
When submitting an enquiry, specify grain length (in mm), moisture percentage (maximum 12.5% to 13%), broken percentage tolerance, and sortex purity. Bhavyank Global Exim supplies rice in both export-grade bulk bags (25 kg / 50 kg PP and jute bags) and consumer-ready retail packs."""
    ),
    (
        "Exporting Millets and Ancient Grains: Nutrition, Standards and Global Demand",
        "exporting-millets-ancient-grains-nutrition-standards",
        "2026-02-20",
        "blog/millets-grains-guide.jpg",
        """The global resurgence of ancient super-grains has positioned India as a pivotal supply hub for climate-resilient, nutrient-rich agricultural commodities under HS Headings 1008, 1007, and 1003.

Key Millets and Grains Exported from Gujarat:
- Whole Millets (Pearl/Bajra, Finger/Ragi, Foxtail): Packed with dietary fibre, essential minerals (iron, calcium, magnesium), and naturally gluten-free. Sourced directly from Gujarat's arid farming belts where traditional cultivation methods preserve soil vitality.
- White Sorghum (Jowar): Cleaned and machine-graded white sorghum, widely used in gluten-free baking, industrial food processing, and high-protein animal feed.
- Barley Grain: Selected for high test weights and consistent grain size, serving food processing, animal fodder, and malt extraction.
- Quinoa Seeds: Export-grade, saponin-free washed quinoa, catering to the growing Western health-food and functional cereal markets.

Meeting Global Import Standards:
Exporting ancient grains requires rigorous cleaning to achieve 99.5%+ sortex purity. Foreign matter, moisture levels (maintained below 12%), and pesticide residue limits must strictly adhere to destination standards (such as EU MRLs or US FDA guidelines). Bhavyank Global Exim coordinates third-party inspections, phytosanitary certifications, and containerized bulk freight (20 ft and 40 ft FCL) to ensure farm-fresh quality upon port arrival."""
    ),
    (
        "Demystifying EXW, FOB and CIF: Choosing the Right Trade Term for Your Agri Shipment",
        "choosing-trade-terms-exw-fob-cif-agri-shipment",
        "2026-02-25",
        "blog/shipping-trade-terms.jpg",
        """Navigating international agricultural trade requires a clear understanding of Incoterms 2020. Trade terms dictate the precise point where costs, risks, and transport responsibilities transfer from the exporter in India to the overseas buyer.

1. EXW (Ex Works):
The seller makes the cargo available at the factory or warehouse premises in Gujarat. The buyer is responsible for all subsequent logistics, including loading, transport to the port, Indian export customs clearance, ocean freight, and insurance. Recommended primarily for buyers with established local freight forwarding networks in India.

2. FOB (Free on Board - Mundra / Kandla Port):
The exporter manages factory transport, export customs clearance, and loads the cargo safely onto the designated ocean vessel at the Indian seaport. Once the goods pass the ship's rail, risk and sea freight costs shift to the buyer. FOB is the industry standard for experienced international traders who negotiate their own shipping line contracts.

3. CIF (Cost, Insurance, and Freight):
The exporter covers the product cost, export clearance, ocean freight to the destination port, and marine cargo insurance. The buyer only takes over customs clearance and inland delivery at their home port. CIF provides maximum convenience and price predictability for importers.

Essential Documentation Checklist:
Regardless of the chosen term, every containerized agri shipment requires five core compliance documents:
- Commercial Invoice & Detailed Packing List
- Bill of Lading (B/L) issued by the shipping line
- Certificate of Origin (issued by Indian Chamber of Commerce / authorized agencies)
- Phytosanitary Certificate issued by the Plant Quarantine Organization of India
- Fumigation and Laboratory Analysis Certificates (on request)

Bhavyank Global Exim provides end-to-end documentation coordination for all shipments originating from Gujarat."""
    ),
]


def add_blog_posts(apps, schema_editor):
    BlogPost = apps.get_model("core", "BlogPost")

    # Clean up test/gibberish posts if any
    BlogPost.objects.filter(title__iexact="jgku").delete()

    # Add or update the 3 rich related blog posts
    for title, slug, date, image, body in NEW_POSTS:
        post = BlogPost.objects.filter(slug=slug).first() or BlogPost.objects.filter(title=title).first()
        if post:
            post.title = title
            post.slug = slug
            post.date = date
            post.image = image
            post.body = body
            post.is_published = True
            post.save()
        else:
            BlogPost.objects.create(
                title=title,
                slug=slug,
                date=date,
                image=image,
                body=body,
                is_published=True,
            )

    # Ensure the initial posts also have images
    legacy_images = {
        "how-to-choose-export-grade-spices": "blog/export-grade-spices.jpg",
        "why-makhana-is-growing-worldwide": "blog/makhana-worldwide.jpg",
        "documents-needed-for-an-export-shipment": "blog/export-documents-guide.jpg",
    }
    for l_slug, img in legacy_images.items():
        b = BlogPost.objects.filter(slug=l_slug).first()
        if b and not b.image:
            b.image = img
            b.save()


class Migration(migrations.Migration):
    dependencies = [("core", "0005_populate_catalog_2026")]
    operations = [migrations.RunPython(add_blog_posts, migrations.RunPython.noop)]
