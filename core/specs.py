import json
from pathlib import Path
from functools import lru_cache

SPECS_FILE = Path(__file__).resolve().parent / "data" / "product_specs.json"

@lru_cache(maxsize=1)
def get_all_specs():
    if not SPECS_FILE.exists():
        return {}
    with open(SPECS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def get_specs(slug):
    all_specs = get_all_specs()
    return all_specs.get(slug)

def sync_products_with_specs():
    """Update database product rows with real headline specs and full 8-digit HS codes."""
    from core.models import Product
    all_specs = get_all_specs()
    updated = 0
    for slug, s in all_specs.items():
        try:
            p = Product.objects.get(slug=slug)
            changed = False
            if s.get("headline_specs") and p.specification != s["headline_specs"]:
                p.specification = s["headline_specs"]
                changed = True
            # Set Makhana HS code (was missing / 'On request')
            if slug == "makhana" and (not p.hs_code or "request" in p.hs_code.lower()):
                p.hs_code = "1904"
                changed = True
            elif slug != "makhana" and not p.hs_code:
                p.hs_code = s.get("hs", "")[:4]
                changed = True
            if s.get("packing_loading", {}).get("standard_packing") and p.packing != s["packing_loading"]["standard_packing"]:
                p.packing = s["packing_loading"]["standard_packing"]
                changed = True
            if s.get("packing_loading", {}).get("per_20ft_container"):
                loading_str = f"{s['packing_loading']['per_20ft_container']} per 20ft container ({s['packing_loading'].get('limiting_factor', 'standard load')})"
                if p.loading != loading_str:
                    p.loading = loading_str
                    changed = True
            if s.get("variants") and p.varieties != ", ".join(s["variants"]):
                p.varieties = ", ".join(s["variants"])
                changed = True
            if changed:
                p.save()
                updated += 1
        except Product.DoesNotExist:
            continue
    return updated
