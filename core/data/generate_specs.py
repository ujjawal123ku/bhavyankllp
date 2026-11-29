import json
from pathlib import Path

DATA = {
    "basmati-rice": {
        "slug": "basmati-rice",
        "name": "Basmati rice",
        "hs": "1006.30.20",
        "category": "Rice",
        "origin": "India (Haryana, Punjab, Uttar Pradesh belt)",
        "headline_specs": "Length 8.3 mm+ | Moisture 12.5% max | Broken 1 to 2% | 24-26 MT/20ft",
        "description": "Long-grain aromatic rice known for delicate fragrance, soft slender grain and exceptional cooked elongation.",
        "variants": ["1121 Basmati", "1509 Basmati", "Pusa Basmati", "Sella (Parboiled)", "Steam Basmati", "Raw White"],
        "grades": ["1121", "1509", "Pusa"],
        "active_grade": "1121",
        "table_headers": ["Parameter", "1121", "1509", "Pusa", "Notes"],
        "table_rows": [
            ["Average raw grain length", "8.3 mm and above", "About 8.2 mm and above", "About 7.0 to 7.5 mm", "Average trade length, not ceiling"],
            ["Cooked length", "16 to 20+ mm (varies by lot & ageing)", "Similar, slightly lower", "Lower", "Measured after boiling elongation"],
            ["Forms available", "Raw white, Sella (golden/cream), Steam", "Raw white, Sella, Steam", "Raw white, Sella, Steam", "Sella is parboiled; Steam is steam-processed raw"],
            ["Variety purity", "95% min", "95% min", "95% min", "DNA purity test available on request"],
            ["Broken (max)", "1 to 2%", "1 to 2%", "2 to 3%", "Offer tighter broken % on request"],
            ["Moisture (max)", "12.5%", "12.5%", "12.5%", "Properly kiln-dried for sea transit"],
            ["Foreign matter / damaged (max)", "0.1% / 1%", "0.1% / 1%", "0.1% / 1%", "Sortex-cleaned optical grade"],
            ["Ageing", "1 to 2 years", "1 to 2 years", "1 to 2 years", "Aged rice cooks drier and longer"],
            ["Packing", "1, 5, 10, 25, 50 kg PP or non-woven bags", "1, 5, 10, 25, 50 kg PP or non-woven bags", "1, 5, 10, 25, 50 kg PP or non-woven bags", "Private label on request"]
        ],
        "packing_loading": {
            "standard_packing": "1, 5, 10, 25, 50 kg PP or non-woven bags",
            "per_20ft_container": "24 to 26 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["DNA variety purity", "Grain length & elongation", "Broken %", "Moisture", "Pesticide residue (tricyclazole EU compliant)"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Fumigation Certificate", "APEDA RCMC", "Commercial Invoice & Packing List"],
        "updated": "2026-11-29"
    },
    "non-basmati-rice": {
        "slug": "non-basmati-rice",
        "name": "Non-basmati rice",
        "hs": "1006.30.90",
        "category": "Rice",
        "origin": "India (Andhra Pradesh, Telangana, Gujarat)",
        "headline_specs": "Broken 5% / 10% / 25% / 100% | Moisture 14% max | Foreign matter 0.1% | 24-26 MT/20ft",
        "description": "High-demand everyday staple rice in long grain, medium grain, parboiled, white raw and 100% broken grades.",
        "variants": ["Sona Masoori", "IR64 Parboiled", "IR64 White Raw", "100% Broken Rice"],
        "grades": ["Sona Masoori", "IR64", "Broken rice"],
        "active_grade": "IR64",
        "table_headers": ["Parameter", "Sona Masoori", "IR64 (white or parboiled)", "Broken rice"],
        "table_rows": [
            ["Grain type", "Medium grain, about 5.0 to 5.5 mm", "Long grain, about 6.0 to 6.5 mm", "Fractions of IR64 or similar"],
            ["Broken % options", "5%, 10%, 25%", "5%, 10%, 25%", "100% broken"],
            ["Moisture (max)", "14%", "14%", "14%"],
            ["Foreign matter (max)", "0.1%", "0.1%", "0.5%"],
            ["Damaged / yellow kernels (max)", "1% / 1% (white); parboiled up to 2%", "1% / 1% (white); parboiled up to 2%", "2%"],
            ["Chalky kernels (max)", "5 to 6%", "5 to 6%", "Not applicable"],
            ["Milling degree", "Well or extra-well milled", "Well or extra-well milled", "Milled fractions"],
            ["Sortex", "Single or double sortex", "Single or double sortex", "Optional sortex"],
            ["Packing", "25 kg, 50 kg PP bags; 1 to 5 kg retail", "25 kg, 50 kg PP bags; 1 to 5 kg retail", "50 kg PP bags"]
        ],
        "packing_loading": {
            "standard_packing": "25 kg, 50 kg PP bags; 1 to 5 kg retail",
            "per_20ft_container": "24 to 26 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["Grain length", "Broken %", "Moisture", "Foreign matter", "Pesticide residue", "Milling degree"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Fumigation Certificate", "Commercial Invoice & Packing List"],
        "updated": "2026-11-29"
    },
    "chilli": {
        "slug": "chilli",
        "name": "Chilli",
        "hs": "0904.21.10",
        "category": "Whole spices & powder",
        "origin": "India (Andhra Pradesh, Telangana, Gujarat)",
        "headline_specs": "ASTA 60 to 140+ | Pungency 1,000 to 100,000 SHU | Moisture 10-11% | Sudan dyes free",
        "description": "Vibrant whole dried red chillies and finely ground chilli powder with lab-certified heat and colour grades.",
        "variants": ["Whole Dried Chilli", "Chilli Powder"],
        "grades": ["Teja (S17)", "Byadgi", "Kashmiri", "Guntur 334"],
        "table_headers": ["Form / Variety", "Key Grades & Type", "Purity / Foreign Matter", "Moisture (max)", "Quality Marker (ASTA / SHU)"],
        "table_rows": [
            ["Whole dried chilli", "Teja, Byadgi, Kashmiri, Guntur; stem-on or stemless", "Foreign matter 1% max", "10 to 11%", "ASTA colour 60 to 140+; pungency 1,000 to 100,000 SHU"],
            ["Chilli powder", "40 to 60 mesh typical; pure ground", "No added colour; 100% Sudan dye free", "10% max", "Standard or extra hot; Salmonella absent in 25g"]
        ],
        "powder_specs": [
            ["Mesh size", "40 to 60 mesh typical; custom mesh per buyer requirement"],
            ["Moisture (max)", "About 10%"],
            ["Process", "Cleaned, steam-sterilised or untreated ground"],
            ["Adulterants", "No added colour; strictly free of Sudan dyes I to IV"],
            ["Microbiology", "Salmonella absent in 25 g; total plate count within buyer specification"],
            ["Packing", "25 kg multi-layer paper or PP bags with liner; 1 to 5 kg retail packs"]
        ],
        "packing_loading": {
            "standard_packing": "Pressed bales or 25 kg bags (whole); 25 kg paper/PP with liner (powder)",
            "per_20ft_container": "8 to 12 MT (whole bales); 12 to 16 MT (powder)",
            "limiting_factor": "Volume"
        },
        "tests": ["ASTA Colour Value", "Scoville Heat Units (SHU)", "Moisture", "Aflatoxin (B1 & Total)", "Sudan Dyes screen", "Salmonella", "Pesticide & Ethylene Oxide (ETO) residue"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Spices Board RCMC", "FSSAI Licence"],
        "updated": "2026-11-29"
    },
    "cumin": {
        "slug": "cumin",
        "name": "Cumin",
        "hs": "0909.31.29",
        "category": "Whole spices & powder",
        "origin": "Gujarat (Unjha & Siddhpur belt)",
        "headline_specs": "Purity 99% / 99.5% sortex | Moisture 9-10% | Volatile oil 2.5-3.5% | 12-16 MT/20ft",
        "description": "Gujarat origin cumin seeds directly sourced from Unjha, optical laser-sorted for purity with rich essential oil content.",
        "variants": ["Whole Seeds", "Ground Powder"],
        "grades": ["Singapore Quality 99%", "Europe Quality 99.5%", "Machine Clean 98%"],
        "table_headers": ["Parameter", "Singapore Quality 99%", "Europe Quality 99.5%", "Notes"],
        "table_rows": [
            ["Purity / Cleaning", "99% machine clean / sortex", "99.5% optical sortex-cleaned", "Gujarat origin from Unjha market"],
            ["Moisture (max)", "9 to 10%", "9 to 10%", "Tested by Karl Fischer / distillation"],
            ["Volatile oil", "2.5 to 3.5%", "2.5 to 3.5%", "High essential oil content & intense aroma"],
            ["Foreign matter (max)", "1%", "0.5%", "Extraneous matter tightly controlled"],
            ["Total ash (max)", "9.5%", "8.5%", "Meets FSSAI / ASTA standards"],
            ["Acid insoluble ash", "1.5% max", "1.0% max", "Sand/silica free"],
            ["Packing", "25 kg or 50 kg PP or jute bags", "25 kg or 50 kg PP or jute bags", "Paper bags with poly-liner available"]
        ],
        "powder_specs": [
            ["Mesh size", "40 to 60 mesh typical"],
            ["Moisture (max)", "9 to 10%"],
            ["Process", "Cleaned, cryo-ground or ambient ground, steam-sterilised on request"],
            ["Adulterants", "100% pure; no foreign starches or synthetic flavours"],
            ["Microbiology", "Salmonella negative in 25g, yeast & mould within limits"],
            ["Packing", "25 kg multi-wall craft paper or laminated PP bags with PE liner"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP or jute bags",
            "per_20ft_container": "12 to 16 MT",
            "limiting_factor": "Volume"
        },
        "tests": ["Volatile oil content", "Purity %", "Moisture", "Aflatoxin", "Pesticide residue screen", "Ethylene Oxide (ETO) residue"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Spices Board RCMC", "FSSAI Licence"],
        "updated": "2026-11-29"
    },
    "fennel": {
        "slug": "fennel",
        "name": "Fennel",
        "hs": "0909.61.39",
        "category": "Whole spices & powder",
        "origin": "Gujarat (Patan, Mehsana, Unjha region)",
        "headline_specs": "Purity 99% sortex | Moisture 10% max | Volatile oil 1.2-2.0% | Bold green & medium green",
        "description": "Sweet, fragrant green fennel seeds from Gujarat's prime growing belt, graded by natural colour, seed boldness and volatile oil.",
        "variants": ["Whole Seeds", "Ground Powder"],
        "grades": ["Bold Green (Sortex)", "Medium Green", "Machine Clean 99%"],
        "table_headers": ["Parameter", "Bold Green Sortex", "Medium Green", "Notes"],
        "table_rows": [
            ["Purity / Cleaning", "99% sortex-cleaned", "99% machine-clean", "Carefully cleaned & destoned"],
            ["Colour grading", "Vibrant deep green", "Natural pale green", "Colour evaluated visually and by sample"],
            ["Moisture (max)", "10%", "10%", "Keeps flavour fresh in overseas shipment"],
            ["Volatile oil", "About 1.2 to 2%", "About 1.0 to 1.5%", "Characteristic sweet anethole aroma"],
            ["Foreign matter (max)", "1%", "1%", "Free of stalks and stones"],
            ["Packing", "25 or 50 kg PP or jute bags", "25 or 50 kg PP or jute bags", "With or without poly-liner"]
        ],
        "powder_specs": [
            ["Mesh size", "40 to 60 mesh typical"],
            ["Moisture (max)", "About 10%"],
            ["Process", "Cleaned seed milling, optional steam sterilisation"],
            ["Adulterants", "Zero colour additives or fillers"],
            ["Packing", "25 kg paper or PP bags with moisture barrier liner"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP or jute bags",
            "per_20ft_container": "12 to 16 MT",
            "limiting_factor": "Volume"
        },
        "tests": ["Volatile oil", "Purity", "Moisture", "Pesticide residue", "Microbiology"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Spices Board RCMC"],
        "updated": "2026-11-29"
    },
    "turmeric": {
        "slug": "turmeric",
        "name": "Turmeric",
        "hs": "0910.30.20",
        "category": "Whole spices & powder",
        "origin": "India (Telangana, Maharashtra, Tamil Nadu)",
        "headline_specs": "Curcumin 2% to 5%+ | Moisture 10-12% | Salem, Erode, Alleppey | Lead chromate free",
        "description": "High-curcumin whole turmeric fingers (polished or unpolished) and bright golden turmeric powder, tested free of lead chromate.",
        "variants": ["Whole Turmeric Fingers", "Turmeric Powder"],
        "grades": ["Salem Finger", "Erode Finger", "Rajapuri", "Alleppey (high curcumin)"],
        "table_headers": ["Form / Grade", "Varieties & Processing", "Curcumin %", "Moisture (max)", "Foreign Matter"],
        "table_rows": [
            ["Whole fingers", "Salem, Erode, Rajapuri, Alleppey; polished or unpolished", "2% to 5%+ (Alleppey up to 5.5%+)", "10 to 12%", "Foreign matter 1% max"],
            ["Turmeric powder", "Finely milled from single-origin fingers; 50-60 mesh", "Guaranteed per buyer spec (2.5% to 5%)", "9 to 10%", "100% free of lead chromate & added colour"]
        ],
        "powder_specs": [
            ["Mesh size", "50 to 60 mesh typical"],
            ["Moisture (max)", "9 to 10%"],
            ["Curcumin content", "Standard 2.5% to 3.0%, Premium 4.0% to 5.0%+"],
            ["Adulterants", "Strictly tested free of lead chromate, metanil yellow, and added starches"],
            ["Microbiology", "Salmonella absent in 25 g; E. coli absent; TPC < 50,000 CFU/g on request"],
            ["Packing", "25 kg multi-wall craft paper or laminated PP bags with PE liner"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP or jute bags (fingers); 25 kg lined bags (powder)",
            "per_20ft_container": "14 to 18 MT",
            "limiting_factor": "Volume and weight"
        },
        "tests": ["Curcumin content (HPLC/spectrophotometry)", "Lead chromate screen", "Moisture", "Heavy metals (Pb, As, Cd, Hg)", "Aflatoxin", "Pesticide residues"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Spices Board RCMC", "FSSAI Licence"],
        "updated": "2026-11-29"
    },
    "fenugreek": {
        "slug": "fenugreek",
        "name": "Fenugreek",
        "hs": "0910.99.12",
        "category": "Whole spices & powder",
        "origin": "Gujarat & Rajasthan",
        "headline_specs": "Purity 99% machine-clean/sortex | Moisture 10% max | Free of mould and weevil | 12-16 MT/20ft",
        "description": "High-grade golden-yellow Gujarat fenugreek (methi) seeds with characteristic aromatic bitterness, free of insects and mould.",
        "variants": ["Whole Seeds", "Ground Powder"],
        "grades": ["Bold Machine-Clean 99%", "Optical Sortex 99.5%"],
        "table_headers": ["Parameter", "Bold Machine Clean", "Sortex Cleaned", "Notes"],
        "table_rows": [
            ["Purity / Cleaning", "99% min", "99.5% sortex", "Destoned and machine-cleaned"],
            ["Moisture (max)", "10%", "10%", "Safe storage moisture"],
            ["Quality marker", "Bitter, free of mould and weevil", "Uniform amber-yellow seeds", "Properly graded"],
            ["Foreign matter (max)", "1%", "0.5%", "Stalks, pods and foreign seeds removed"],
            ["Packing", "25 or 50 kg PP or jute bags", "25 or 50 kg PP or jute bags", "Custom labelling available"]
        ],
        "powder_specs": [
            ["Mesh size", "40 to 60 mesh typical"],
            ["Moisture (max)", "About 10%"],
            ["Process", "Cleaned seed milling; untreated or steam-sterilised"],
            ["Adulterants", "No added colours or foreign flour"],
            ["Packing", "25 kg paper or PP bags with liner"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP or jute bags",
            "per_20ft_container": "12 to 16 MT",
            "limiting_factor": "Volume"
        },
        "tests": ["Purity", "Moisture", "Aflatoxin", "Microbiology", "Pesticide residue"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Spices Board RCMC"],
        "updated": "2026-11-29"
    },
    "black-pepper": {
        "slug": "black-pepper",
        "name": "Black pepper",
        "hs": "0904.11.30",
        "category": "Whole spices & powder",
        "origin": "India (Kerala & Karnataka)",
        "headline_specs": "Density 500 to 550+ g/l | Piperine 4-6% | Moisture 12% max | Pinheads 2-4% max",
        "description": "Authentic Indian Malabar and Tellicherry type black peppercorns graded by bulk density (GL), piperine content and garbling.",
        "variants": ["Whole Peppercorns", "Cracked / Coarse", "Black Pepper Powder"],
        "grades": ["550 g/l Garbled (MG1)", "500 g/l Ungarbled", "Tellicherry Bold"],
        "table_headers": ["Parameter", "550 g/l Garbled (MG1)", "500 g/l Ungarbled", "Notes"],
        "table_rows": [
            ["Bulk density", "550 to 560+ g/litre", "500 to 510 g/litre", "Determines berry maturity and weight"],
            ["Moisture (max)", "12%", "12%", "Prevents mould during transit"],
            ["Piperine content", "About 4 to 6%", "About 4 to 5%", "Source of sharp pungent flavour"],
            ["Foreign matter (max)", "1%", "1%", "Stalks, stones and pinheads removed"],
            ["Pinheads (max)", "2 to 4%", "4 to 5%", "Immature small berries limited"],
            ["Packing", "25 or 50 kg PP or jute bags", "25 or 50 kg PP or jute bags", "Multi-wall paper bags available"]
        ],
        "powder_specs": [
            ["Mesh size", "Coarse cracked (12-20 mesh) or fine powder (40-60 mesh)"],
            ["Moisture (max)", "11% max"],
            ["Process", "Cleaned, metal-detected, cryo-milled to preserve volatile aroma"],
            ["Adulterants", "Zero papaya seeds or spent pepper"],
            ["Microbiology", "Salmonella absent in 25 g; TPC controlled"],
            ["Packing", "25 kg kraft paper bags with inner polyethylene liner"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP or jute bags",
            "per_20ft_container": "14 to 18 MT",
            "limiting_factor": "Volume and weight"
        },
        "tests": ["Bulk density (g/l)", "Piperine %", "Moisture", "Aflatoxin", "Salmonella", "Pesticide & Ethylene Oxide (ETO) residue"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Spices Board RCMC"],
        "updated": "2026-11-29"
    },
    "coriander": {
        "slug": "coriander",
        "name": "Coriander",
        "hs": "0909.21.10",
        "category": "Whole spices & powder",
        "origin": "Gujarat & Rajasthan",
        "headline_specs": "Purity 98% to 99.5% | Moisture 10-11% | Volatile oil 0.3-0.8% | Eagle & Badami",
        "description": "Gujarat and Rajasthan grown coriander seeds, available in whole green/golden grains, split seeds (dhana dal) and fragrant powder.",
        "variants": ["Whole Seeds", "Split Seeds (Dhana Dal)", "Ground Powder"],
        "grades": ["Eagle (whole)", "Badami", "Scooter / Single Sortex"],
        "table_headers": ["Parameter", "Eagle Whole", "Badami", "Notes"],
        "table_rows": [
            ["Purity / Cleaning", "99% to 99.5%", "98% to 99%", "Machine clean or optical sortex"],
            ["Split %", "Under 5% split in whole", "Stated per lot (10-20% split)", "Split seeds priced competitively"],
            ["Moisture (max)", "10 to 11%", "10 to 11%", "Kiln-dried and well stored"],
            ["Volatile oil", "About 0.3 to 0.8%", "About 0.3 to 0.6%", "Aromatic linalool profile"],
            ["Foreign matter (max)", "1%", "1.5%", "Stems, dust and inert matter removed"],
            ["Packing", "25 or 50 kg PP or jute bags", "25 or 50 kg PP or jute bags", "Breathable export bags"]
        ],
        "powder_specs": [
            ["Mesh size", "40 to 60 mesh typical"],
            ["Moisture (max)", "About 10%"],
            ["Process", "Cleaned seed milling; untreated or steam-treated"],
            ["Adulterants", "No fillers, starches, or artificial colouring"],
            ["Packing", "25 kg paper or PP bags with liner"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP or jute bags",
            "per_20ft_container": "12 to 16 MT",
            "limiting_factor": "Volume"
        },
        "tests": ["Purity", "Moisture", "Volatile oil", "Aflatoxin", "Pesticide residue"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Spices Board RCMC"],
        "updated": "2026-11-29"
    },
    "mustard-seed": {
        "slug": "mustard-seed",
        "name": "Mustard seed",
        "hs": "1207.50.00",
        "category": "Whole spices & powder",
        "origin": "Gujarat & Rajasthan",
        "headline_specs": "Purity 99% | Oil content 38% to 42% | Moisture 8% max | Black, brown & yellow",
        "description": "High-oil Indian mustard seeds in black (rai), brown, and yellow varieties, cleaned and graded for spice blending and oil pressing.",
        "variants": ["Black Mustard (Small/Bold)", "Brown Mustard", "Yellow Mustard"],
        "grades": ["Small (Micro)", "Medium", "Bold"],
        "table_headers": ["Parameter", "Black / Brown Mustard", "Yellow Mustard", "Notes"],
        "table_rows": [
            ["Purity / Cleaning", "99% min", "99% min", "Destoned and machine-cleaned"],
            ["Oil content", "About 38 to 42%", "About 36 to 40%", "High natural oil yield"],
            ["Moisture (max)", "8%", "8%", "Low moisture guarantees extended shelf life"],
            ["Foreign matter (max)", "1%", "1%", "Free of argemone mexicana and noxious seeds"],
            ["Packing", "25 or 50 kg PP or jute bags", "25 or 50 kg PP or jute bags", "Strong export bags"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP or jute bags",
            "per_20ft_container": "12 to 16 MT",
            "limiting_factor": "Volume"
        },
        "tests": ["Oil content", "Purity", "Moisture", "Argemone test", "Foreign matter"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Spices Board RCMC"],
        "updated": "2026-11-29"
    },
    "millet": {
        "slug": "millet",
        "name": "Millet",
        "hs": "1008.21.00",
        "category": "Millets & grains",
        "origin": "Gujarat & Rajasthan",
        "headline_specs": "Purity 98-99% | Moisture 12% max | Protein 10-12% | Pearl (Bajra), Finger (Ragi), Foxtail",
        "description": "Nutritious ancient super-grains sourced from Gujarat and Rajasthan, including Pearl (Bajra), Finger (Ragi) and Foxtail millet.",
        "variants": ["Pearl Millet (Bajra)", "Finger Millet (Ragi)", "Foxtail Millet"],
        "grades": ["Pearl (Bajra)", "Finger (Ragi)", "Foxtail"],
        "table_headers": ["Parameter", "Pearl (Bajra)", "Finger (Ragi)", "Foxtail Millet", "Notes"],
        "table_rows": [
            ["Types / Grades", "Pearl (bajra), whole grain", "Finger (ragi), whole grain", "Foxtail, dehulled or whole", "Cleaned food-grade grain"],
            ["Moisture (max)", "12%", "12%", "12%", "Safe ocean transit moisture"],
            ["Purity (min)", "98 to 99%", "98 to 99%", "98 to 99%", "Sortex-cleaned options"],
            ["Foreign matter (max)", "1%", "1%", "1%", "Inert matter, chaff & dust removed"],
            ["Broken / shrivelled (max)", "2%", "2%", "2%", "Uniform bold grain selection"],
            ["Quality marker", "Protein about 10 to 12%", "High calcium (~344 mg/100g)", "Low GI, high dietary fibre", "Rich in minerals & gluten-free"],
            ["Packing", "25 kg or 50 kg PP bags; bulk", "25 kg or 50 kg PP bags; bulk", "25 kg or 50 kg PP bags; bulk", "Liner optional"]
        ],
        "packing_loading": {
            "standard_packing": "25 kg or 50 kg PP bags; bulk",
            "per_20ft_container": "24 to 27 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["Purity", "Moisture", "Foreign matter", "Protein & nutritional assay", "Pesticide residues", "Mycotoxins"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "APEDA RCMC", "Fumigation Certificate"],
        "updated": "2026-11-29"
    },
    "sorghum": {
        "slug": "sorghum",
        "name": "Sorghum",
        "hs": "1007.90.00",
        "category": "Millets & grains",
        "origin": "Gujarat & Maharashtra",
        "headline_specs": "Purity 98-99% sortex | Moisture 12-13% | Bold & medium white grain | 24-27 MT/20ft",
        "description": "White sorghum (jowar) grains carefully harvested in Gujarat and Maharashtra, graded for food consumption, milling and feed.",
        "variants": ["White Sorghum Bold", "White Sorghum Medium", "Yellow / Red Sorghum"],
        "grades": ["Bold Food Grade", "Medium Milling Grade", "Feed Grade"],
        "table_headers": ["Parameter", "White Sorghum (Food Grade)", "Sorghum (Feed Grade)", "Notes"],
        "table_rows": [
            ["Grain colour & appearance", "White / cream, even colour, no mould", "Natural white/pale yellow", "Inspected visually and by sortex"],
            ["Moisture (max)", "12 to 13%", "13%", "Safe dry cargo standards"],
            ["Purity (min)", "98 to 99% (sortex)", "97 to 98%", "Foreign seed and chaff removed"],
            ["Foreign matter (max)", "1%", "2%", "Cleaned grain standard"],
            ["Broken / shrivelled (max)", "2%", "3 to 4%", "Mechanical damage controlled"],
            ["Packing", "25 kg, 50 kg PP bags or bulk", "50 kg PP bags or bulk", "Export-grade packaging"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP bags or bulk",
            "per_20ft_container": "24 to 27 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["Purity", "Moisture", "Foreign matter", "Aflatoxin", "Pesticide residue"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "APEDA RCMC"],
        "updated": "2026-11-29"
    },
    "barley": {
        "slug": "barley",
        "name": "Barley",
        "hs": "1003.90.00",
        "category": "Millets & grains",
        "origin": "Rajasthan & Uttar Pradesh",
        "headline_specs": "Purity 98% | Moisture 12-13% | Test weight 60-68 kg/hl | Malting germination 95%+",
        "description": "Indian feed and malting grade barley (jau), hulled and pearled, featuring high test weight and certified germination rates.",
        "variants": ["Hulled Feed Barley", "Pearled Barley", "Malting Barley"],
        "grades": ["Malting Grade (Germination 95%+)", "Feed Grade 60-68 kg/hl", "Pearled Food Grade"],
        "table_headers": ["Parameter", "Malting Barley", "Feed / Pearled Barley", "Notes"],
        "table_rows": [
            ["Types or grades", "Six-row / two-row malting barley", "Hulled, pearled or feed grain", "Properly cleaned and sized"],
            ["Moisture (max)", "12 to 13%", "12 to 13%", "Strictly monitored"],
            ["Purity (min)", "98%", "98%", "Sortex cleaned"],
            ["Foreign matter (max)", "1%", "1 to 2%", "Free of stones and unthreshed ears"],
            ["Broken / shrivelled (max)", "2%", "2 to 3%", "Screened grains"],
            ["Quality marker", "Germination 95%+; protein 10-12%", "Test weight about 60 to 68 kg/hl", "High energy and bulk density"],
            ["Packing", "25 or 50 kg PP bags; bulk", "25 or 50 kg PP bags; bulk", "Moisture resistant"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP bags; bulk",
            "per_20ft_container": "24 to 27 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["Germination % (malting)", "Test weight (kg/hl)", "Moisture", "Purity", "Protein"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "APEDA RCMC"],
        "updated": "2026-11-29"
    },
    "quinoa": {
        "slug": "quinoa",
        "name": "Quinoa",
        "hs": "1008.50.00",
        "category": "Millets & grains",
        "origin": "India (Contract-farmed certified fields)",
        "headline_specs": "Purity 99.9% sortex | Saponin-free (washed) | Protein 13-16% | Grain size 1.5-2.5 mm",
        "description": "High-value saponin-free washed quinoa seeds in white, red, black, and tricolour varieties with 99.9% optical sortex purity.",
        "variants": ["White Quinoa", "Red Quinoa", "Black Quinoa", "Tricolour Blend"],
        "grades": ["Washed & Polished (Saponin-Free)", "Export Grade Sortex 99.9%"],
        "table_headers": ["Parameter", "Specification", "Notes"],
        "table_rows": [
            ["Grain size", "About 1.5 to 2.5 mm", "Uniformly graded circular seeds"],
            ["Colours available", "White, red, black or tricolour blend", "Natural unbleached grain colours"],
            ["Moisture (max)", "12 to 13%", "Kiln-dried and moisture stabilized"],
            ["Purity (min)", "99.9% sortex-cleaned", "Optical laser sorted for zero discoloured grains"],
            ["Foreign matter (max)", "0.1%", "Virtually zero foreign particles"],
            ["Broken (max)", "1%", "Intact whole grains only"],
            ["Quality marker", "Saponin-free (washed & dried); protein 13 to 16%", "No bitter taste; ready to cook"],
            ["Packing", "25 kg PP or multi-ply paper bags; 1 to 5 kg retail packs", "Vacuum packs available on request"]
        ],
        "packing_loading": {
            "standard_packing": "25 kg PP or paper bags; 1 to 5 kg retail",
            "per_20ft_container": "24 to 27 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["Saponin test (negative)", "Protein content", "Purity 99.9%", "Moisture", "Gluten-free certification", "Pesticide residue screen"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "APEDA RCMC", "Non-GMO declaration"],
        "updated": "2026-11-29"
    },
    "peanuts": {
        "slug": "peanuts",
        "name": "Peanuts",
        "hs": "1202.42.00",
        "category": "Peanuts, pulses & agro",
        "origin": "Gujarat (Saurashtra, Junagadh & Rajkot peanut belt)",
        "headline_specs": "Bold counts 38/42, 40/50 | Java counts 60/70, 70/80 | Oil 46-50% | Aflatoxin EU-guaranteed",
        "description": "Gujarat peanut kernels and in-shell pods sourced directly from India's primary peanut hub, strictly lab-guaranteed for low aflatoxin.",
        "variants": ["Bold Kernels", "Java Kernels", "In-Shell Peanuts", "Blanched Peanuts / Splits"],
        "grades": ["Bold 38/42, 40/50, 50/60", "Java 60/70, 70/80, 80/90", "TJ / Runner"],
        "table_headers": ["Parameter", "Bold Type", "Java Type", "Notes"],
        "table_rows": [
            ["Count per ounce", "38/42, 40/50, 50/60", "60/70, 70/80, 80/90", "Count per ounce is how international buyers order"],
            ["Forms available", "Shelled kernels, in shell (blanched or splits on request)", "Shelled kernels, in shell, blanched", "Blanched (whole/splits) available"],
            ["Moisture (max)", "Kernels 7%; in shell 9%", "Kernels 7%; in shell 9%", "Proper dry moisture preserves kernel quality"],
            ["Admixture / foreign matter (max)", "1%", "1%", "Destoned and clean"],
            ["Damaged / split kernels (max)", "1 to 2% / 2 to 3%", "1 to 2% / 2 to 3%", "Controlled mechanical handling"],
            ["Oil content", "About 46 to 50%", "About 46 to 50%", "High natural oil content"],
            ["Aflatoxin", "Guaranteed below destination limit (EU B1 2 ppb, total 4 ppb)", "Guaranteed below destination limit", "Tested by accredited labs (ELISA/HPLC)"],
            ["Packing", "25 kg or 50 kg PP or jute bags; vacuum pack optional", "25 kg or 50 kg PP or jute bags", "Jute bags allow breathability; vacuum protects oil"],
            ["Shelf life", "About 6 to 12 months, cool and dry", "About 6 to 12 months, cool and dry", "Best in ventilated cool warehouse"]
        ],
        "packing_loading": {
            "standard_packing": "25 kg or 50 kg PP or jute bags",
            "per_20ft_container": "24 to 27 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["Aflatoxin B1 & Total (HPLC)", "Moisture", "Oil content", "Count per ounce verification", "Free fatty acids (FFA)", "Salmonella"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "IOPEPC Registration", "Fumigation Certificate"],
        "updated": "2026-11-29"
    },
    "pulses": {
        "slug": "pulses",
        "name": "Pulses",
        "hs": "0713.20.00",
        "category": "Peanuts, pulses & agro",
        "origin": "India (Madhya Pradesh, Maharashtra, Gujarat)",
        "headline_specs": "Purity 98-99% | Moisture 12% max | Chickpeas, Toor dal, Moong, Urad | Sortex cleaned",
        "description": "Export-grade Indian pulses and lentils, including bold Kabuli chickpeas, Desi chana, Toor dal (pigeon peas), Moong beans and Urad.",
        "variants": ["Chickpeas (Kabuli & Desi)", "Toor / Pigeon Pea (Dal)", "Moong Beans (Green & Yellow)", "Urad (Black & White)"],
        "grades": ["Kabuli 42/44, 44/46, 58/60 per 30g", "Toor Dal (Polished / Natural)", "Green Mung Sortex"],
        "table_headers": ["Variety", "Forms and Grades (typical)", "Notes & Specifications"],
        "table_rows": [
            ["Chickpeas", "Kabuli 7 to 12 mm (counts such as 42/44, 58/60 per 30 g); Desi / kala chana", "Creamy white, uniform size, no mould, sortex-cleaned"],
            ["Toor / Pigeon pea", "Whole or split (dal), polished (oil-free) or natural unpolished", "Polished is oil-free; natural retains wholesome bran"],
            ["Moong", "Whole green mung, split green, split yellow mung dal", "Uniform size, machine-cleaned, high protein"],
            ["Urad", "Whole black matpe, split white (husked), split black", "Cleaned and sortex-graded for domestic & international food prep"],
            ["Common to all pulses", "Purity 98 to 99%; moisture 12% max; foreign matter 0.5 to 1% max", "Damaged / weevilled 1 to 2% max; sortex-cleaned; fumigated"]
        ],
        "packing_loading": {
            "standard_packing": "25 or 50 kg PP bags",
            "per_20ft_container": "24 to 27 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["Purity", "Moisture", "Foreign matter", "Weevil & insect damage", "Pesticide residues", "Mycotoxins"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Fumigation Certificate", "APEDA RCMC"],
        "updated": "2026-11-29"
    },
    "makhana": {
        "slug": "makhana",
        "name": "Makhana",
        "hs": "1904.10.20",
        "category": "Peanuts, pulses & agro",
        "origin": "Bihar (Mithila region - India's primary producing area)",
        "headline_specs": "Soot grades 4+, 5+, 6+ (12-18mm) | Moisture 10% max | Hand-picked white & crisp | Loaded by carton",
        "description": "Popped gorgon nut / fox nut from the fertile Mithila wetlands of Bihar, hand-picked for large diameter, crunchy bite and pristine whiteness.",
        "variants": ["Raw Popped Makhana", "Jumbo 6+ Suta", "5 Suta Premium", "4 Suta Commercial", "Flavoured / Roasted"],
        "grades": ["6 Suta Jumbo (~18 mm+)", "5 Suta Hand-picked (~15-18 mm)", "4 Suta Standard (~12-15 mm)"],
        "table_headers": ["Parameter", "Typical Specification", "Notes"],
        "table_rows": [
            ["Grades by size ('suta')", "4 suta, 5 suta, 6 suta and larger (sizes roughly 12 to 18 mm)", "Size denotes diameter in eighths of an inch (suta); verified per lot"],
            ["Visual quality", "Hand-picked, popped, white and uniform; broken kernels strictly limited", "Clean white surface with minimal black spots or unpopped hard seeds"],
            ["Moisture (max)", "About 10%", "Kept dry in nitrogen-flushed or sealed bags to stay crisp"],
            ["Origin", "Bihar (Mithila region)", "World's predominant origin for GI-tagged premium lotus seeds / fox nuts"],
            ["Packing", "Corrugated cartons or sealed poly-bags of 5, 10 or 20 kg; retail pouches", "Moisture-proof lining ensures crunch during sea transit"],
            ["Shelf life", "About 9 to 12 months sealed", "Store in cool, dry and ambient ventilated space"]
        ],
        "packing_loading": {
            "standard_packing": "Cartons or bags of 5, 10 or 20 kg; retail pouches",
            "per_20ft_container": "By carton count (approx. 3.5 to 4.5 MT due to volumetric bulk)",
            "limiting_factor": "Volume (bulky and light, quoted by carton count rather than weight)"
        },
        "tests": ["Moisture content", "Size grade verification", "Black spot / unpopped count", "Microbiology", "Pesticide residues"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "APEDA RCMC", "FSSAI Licence"],
        "updated": "2026-11-29"
    },
    "maize": {
        "slug": "maize",
        "name": "Maize",
        "hs": "1005.90.00",
        "category": "Peanuts, pulses & agro",
        "origin": "India (Gujarat, Madhya Pradesh, Bihar, Andhra Pradesh)",
        "headline_specs": "Moisture 14% max | Protein 8-9% | Broken 2-5% | Aflatoxin 20 ppb max (feed/food)",
        "description": "High-energy Indian yellow and white corn / maize grains for poultry feed, starch manufacturing and food processing.",
        "variants": ["Yellow Maize", "White Maize", "Food Grade Non-GMO", "Feed Grade"],
        "grades": ["Yellow Corn Feed Grade", "Food Grade White Corn"],
        "table_headers": ["Parameter", "Typical Specification", "Notes"],
        "table_rows": [
            ["Types", "Yellow, white; feed or food grade", "Selected for bright golden yellow or uniform white kernels"],
            ["Moisture (max)", "14%", "Tested to avoid fungal growth during marine transit"],
            ["Broken kernels (max)", "2 to 5%", "Mechanically screened"],
            ["Foreign matter (max)", "1 to 2%", "Inert matter, cobs and weed seeds removed"],
            ["Protein content", "About 8 to 9%", "Excellent energy & protein profile for feed rations"],
            ["Aflatoxin", "Feed grade usually 20 ppb max; stricter for food and for the EU (4 ppb)", "Lab-tested by ELISA / HPLC"],
            ["Packing", "50 kg PP bags or bulk container liner", "Containerised bulk or bagged"]
        ],
        "packing_loading": {
            "standard_packing": "50 kg PP bags or bulk",
            "per_20ft_container": "24 to 27 MT",
            "limiting_factor": "Weight"
        },
        "tests": ["Aflatoxin", "Moisture", "Protein", "Broken kernels", "Foreign matter", "Pesticide residues"],
        "documents": ["Certificate of Analysis (COA)", "Phytosanitary Certificate", "Certificate of Origin", "Fumigation Certificate"],
        "updated": "2026-11-29"
    },
    "jute-bag": {
        "slug": "jute-bag",
        "name": "Jute bag",
        "hs": "6305.10.00",
        "category": "Bag department",
        "origin": "India (Kolkata / West Bengal jute mills)",
        "headline_specs": "Capacity 25, 50, 100 kg | Sacking & Hessian weave | Food-grade batching-oil free | 100x60cm",
        "description": "100% natural, biodegradable jute export bags for agricultural commodities, coffee beans, grains and sugar, with custom printing.",
        "variants": ["B. Twill Jute Bags", "Hessian Burlap Bags", "Hydrocarbon-Free Food Grade Bags"],
        "grades": ["Standard 50 kg (100x60 cm)", "Heavy Duty 100 kg", "25 kg Medium"],
        "table_headers": ["Parameter", "Jute Bag Specification", "Notes"],
        "table_rows": [
            ["Material & weave", "Natural jute, hessian or sacking (twill) weave", "100% biodegradable eco-friendly natural bast fibre"],
            ["Capacity", "25, 50, 100 kg", "Sized according to commodity bulk density"],
            ["Typical size", "50 kg: about 100 x 60 cm; 25 kg: about 70 x 50 cm", "Standard international grain and coffee sack sizes"],
            ["Weight per bag", "Grams per bag, plus fabric weight (oz per yard or GSM)", "Commonly 450 to 900+ grams per bag depending on grade"],
            ["Liner options", "Optional HDPE or BOPP inner liner", "Moisture-barrier liner for sensitive powders or spices"],
            ["Printing & marking", "Stencil or high-resolution screen print", "Brand logo, country of origin, net weight, batch number"],
            ["Colour", "Natural golden brown; coloured identification stripe on request", "Blue/green identification stripes available"],
            ["Food contact safety", "Food-grade, batching-oil free (hydrocarbon-free) on request", "Essential for cocoa, coffee and edible agro crops"],
            ["MOQ", "1 FCL (approx. 20,000 to 45,000 bags depending on capacity)", "Supplied in pressed export bales"]
        ],
        "packing_loading": {
            "standard_packing": "Bales (hydraulic-pressed export bales)",
            "per_20ft_container": "By bale count (approx. 40 to 60 bales per 20ft container)",
            "limiting_factor": "Volume and weight"
        },
        "tests": ["Batching oil test (IJO standard 98/01)", "Breaking tensile strength", "Dimensions & GSM verification", "Moisture regain"],
        "documents": ["Certificate of Origin", "Commercial Invoice & Packing List", "Quality Inspection Certificate", "Fumigation Certificate"],
        "updated": "2026-11-29"
    },
    "pp-bag": {
        "slug": "pp-bag",
        "name": "PP bag",
        "hs": "6305.33.00",
        "category": "Bag department",
        "origin": "Gujarat & India",
        "headline_specs": "Capacity 25, 50 kg | Fabric GSM 55-100 | Laminated/unlaminated | Up to 4-colour printing",
        "description": "High-tensile woven polypropylene (PP) bags with optional micro-perforation, BOPP lamination and liner for rice, grains and spices.",
        "variants": ["Woven PP Bags", "BOPP Laminated Bags", "Gusseted Bags", "PP Bags with PE Liner"],
        "grades": ["50 kg Standard (56 x 96 cm)", "25 kg Standard (40 x 66 cm)", "Heavy Duty GSM 100"],
        "table_headers": ["Parameter", "Woven PP Bag Specification", "Notes"],
        "table_rows": [
            ["Material", "Woven polypropylene, laminated or unlaminated", "100% virgin food-grade polymer"],
            ["Capacity", "25, 50 kg", "Standard sizes for rice, flour, grains and seeds"],
            ["Typical size", "50 kg: about 56 x 96 cm; 25 kg: about 40 x 66 cm", "Custom dimensions manufactured to order"],
            ["Weight per bag", "Fabric GSM about 55 to 100", "Engineered for burst strength and tear resistance"],
            ["Liner options", "Optional LDPE/HDPE liner for moisture protection", "Locks out humidity during monsoon and marine transport"],
            ["Printing", "Up to 4 colours flexographic or multi-colour rotogravure BOPP", "Photographic brand artwork and compliance markings"],
            ["Colour", "White, off-white, yellow or custom dyed colour", "UV stabilized masterbatch available for outdoor storage"],
            ["Food contact safety", "Food-grade virgin polypropylene", "Complies with FDA and European food contact directives"],
            ["MOQ", "10,000 to 25,000 bags depending on customization", "Packed in bales of 500 or 1,000 bags"]
        ],
        "packing_loading": {
            "standard_packing": "Bales (500 or 1,000 bags per bale)",
            "per_20ft_container": "By bale count (approx. 80,000 to 120,000 bags per 20ft container)",
            "limiting_factor": "Volume"
        },
        "tests": ["Tensile and elongation strength", "GSM verification", "Drop test", "Food grade migration test"],
        "documents": ["Certificate of Origin", "Commercial Invoice & Packing List", "Quality Certificate", "Food Contact Compliance Declaration"],
        "updated": "2026-11-29"
    }
}

target = Path("core/data/product_specs.json")
target.parent.mkdir(parents=True, exist_ok=True)
with open(target, "w", encoding="utf-8") as f:
    json.dump(DATA, f, indent=2, ensure_ascii=False)

print(f"Successfully generated {target} with {len(DATA)} products.")
