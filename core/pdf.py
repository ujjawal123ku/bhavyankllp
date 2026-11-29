import io
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

# Palette matching site theme (Sage green & warm gold)
BRAND_GREEN = colors.HexColor("#2C483A")
BRAND_FADE_GREEN = colors.HexColor("#4D7562")
BRAND_LIGHT_BG = colors.HexColor("#F4F8F5")
BRAND_BORDER = colors.HexColor("#BFD6C9")
BRAND_GOLD = colors.HexColor("#A67A1C")
TEXT_DARK = colors.HexColor("#1F362B")
TEXT_MUTED = colors.HexColor("#56625B")

def generate_product_spec_pdf(product_data):
    """
    Generate an export-grade PDF Product Specification Sheet using ReportLab.
    Returns bytes of the PDF.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    # Custom styles
    header_style = ParagraphStyle(
        'CompanyHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=18,
        textColor=BRAND_GREEN,
    )
    sub_header_style = ParagraphStyle(
        'CompanySub',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=TEXT_MUTED,
    )
    title_style = ParagraphStyle(
        'ProductTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=BRAND_GREEN,
    )
    meta_style = ParagraphStyle(
        'ProductMeta',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=BRAND_GOLD,
    )
    desc_style = ParagraphStyle(
        'ProductDesc',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=TEXT_DARK,
    )
    sec_heading = ParagraphStyle(
        'SecHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=BRAND_GREEN,
    )
    cell_style = ParagraphStyle(
        'Cell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11,
        textColor=TEXT_DARK,
    )
    cell_bold = ParagraphStyle(
        'CellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=BRAND_GREEN,
    )
    cell_header = ParagraphStyle(
        'CellHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
    )
    small_note = ParagraphStyle(
        'SmallNote',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=11,
        textColor=TEXT_MUTED,
    )

    story = []

    # Top Company Header Bar
    company_info = """<b>BHAVYANK GLOBAL EXIM LLP</b><br/>
<font size="8" color="#56625B">Government Recognized Merchant Exporters &bull; APEDA &bull; Spices Board &bull; IOPEPC &bull; FSSAI<br/>
Offices: Patan & Ahmedabad, Gujarat, India &bull; Email: info@bhavyankglobalexim.com &bull; Web: www.bhavyankglobalexim.com</font>"""
    
    header_table = Table(
        [[Paragraph(company_info, header_style)]],
        colWidths=[540]
    )
    header_table.setStyle(TableStyle([
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(header_table)
    story.append(HRFlowable(width="100%", thickness=1.5, color=BRAND_FADE_GREEN, spaceBefore=4, spaceAfter=10))

    # Product Title & Metadata
    name = product_data.get("name", "Product")
    hs = product_data.get("hs", "1006")
    cat = product_data.get("category", "Agricultural Commodities")
    origin = product_data.get("origin", "Gujarat, India")
    updated = product_data.get("updated", "2026-11-29")
    desc = product_data.get("description", "")

    story.append(Paragraph(f"{name} — Technical Specification Sheet", title_style))
    story.append(Paragraph(f"<b>Category:</b> {cat} &nbsp;&nbsp;|&nbsp;&nbsp; <b>HS Code:</b> {hs} &nbsp;&nbsp;|&nbsp;&nbsp; <b>Origin:</b> {origin} &nbsp;&nbsp;|&nbsp;&nbsp; <b>Issue Date:</b> {updated}", meta_style))
    if desc:
        story.append(Spacer(1, 4))
        story.append(Paragraph(desc, desc_style))
    story.append(Spacer(1, 8))

    # Main Specifications Table
    headers = product_data.get("table_headers", ["Parameter", "Specification", "Notes"])
    rows = product_data.get("table_rows", [])

    if rows:
        story.append(Paragraph("<b>1. Physical & Chemical Specifications</b>", sec_heading))
        story.append(Spacer(1, 4))

        # Build table cells with wrapped Paragraphs
        num_cols = len(headers)
        col_width = 540 / num_cols
        # Give first column a bit more width if 3+ cols
        if num_cols == 3:
            col_widths = [160, 200, 180]
        elif num_cols == 4:
            col_widths = [140, 130, 130, 140]
        elif num_cols == 5:
            col_widths = [130, 100, 100, 100, 110]
        else:
            col_widths = [col_width] * num_cols

        table_data = [[Paragraph(f"<b>{h}</b>", cell_header) for h in headers]]
        for r in rows:
            row_cells = []
            for i, val in enumerate(r):
                if i == 0:
                    row_cells.append(Paragraph(val, cell_bold))
                else:
                    row_cells.append(Paragraph(val, cell_style))
            table_data.append(row_cells)

        spec_table = Table(table_data, colWidths=col_widths, repeatRows=1)
        spec_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), BRAND_FADE_GREEN),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('INNERGRID', (0, 0), (-1, -1), 0.5, BRAND_BORDER),
            ('BOX', (0, 0), (-1, -1), 1, BRAND_FADE_GREEN),
            ('TOPPADDING', (0, 0), (-1, -1), 4),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, BRAND_LIGHT_BG]),
        ]))
        story.append(spec_table)
        story.append(Spacer(1, 8))

    # Powder Specifications (if spice)
    powder_specs = product_data.get("powder_specs")
    if powder_specs:
        story.append(Paragraph("<b>2. Powder & Microbiology Parameters</b>", sec_heading))
        story.append(Spacer(1, 4))
        p_table_data = [[Paragraph("<b>Parameter</b>", cell_header), Paragraph("<b>Specification & Limit</b>", cell_header)]]
        for p_row in powder_specs:
            p_table_data.append([
                Paragraph(p_row[0], cell_bold),
                Paragraph(p_row[1], cell_style)
            ])
        p_table = Table(p_table_data, colWidths=[180, 360])
        p_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), BRAND_GREEN),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('INNERGRID', (0, 0), (-1, -1), 0.5, BRAND_BORDER),
            ('BOX', (0, 0), (-1, -1), 1, BRAND_GREEN),
            ('TOPPADDING', (0, 0), (-1, -1), 4),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, BRAND_LIGHT_BG]),
        ]))
        story.append(p_table)
        story.append(Spacer(1, 8))

    # Packing, Container Loading & Trade Summary
    pl = product_data.get("packing_loading", {})
    std_pack = pl.get("standard_packing", "25 kg or 50 kg bags")
    per_20ft = pl.get("per_20ft_container", "24 to 26 MT")
    limit_factor = pl.get("limiting_factor", "Weight")

    story.append(Paragraph("<b>3. Packing, Container Loading & Shipment Terms</b>", sec_heading))
    story.append(Spacer(1, 4))

    pack_data = [
        [Paragraph("<b>Standard Export Packaging</b>", cell_bold), Paragraph(std_pack, cell_style)],
        [Paragraph("<b>Loading per 20ft FCL Container</b>", cell_bold), Paragraph(f"{per_20ft} (Limiting factor: {limit_factor})", cell_style)],
        [Paragraph("<b>Available Trade Terms</b>", cell_bold), Paragraph("EXW (Ex-Works Gujarat), FOB (Mundra / Kandla Ports), CIF (Any destination port globally)", cell_style)],
        [Paragraph("<b>Shipment Lead Time & Samples</b>", cell_bold), Paragraph("Prompt shipment within 10-15 business days from confirmed order / LC. Pre-shipment samples provided.", cell_style)],
    ]
    pack_table = Table(pack_data, colWidths=[180, 360])
    pack_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), BRAND_LIGHT_BG),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, BRAND_BORDER),
        ('BOX', (0, 0), (-1, -1), 1, BRAND_BORDER),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(pack_table)
    story.append(Spacer(1, 8))

    # Tests & Compliance Documents
    tests = product_data.get("tests", [])
    docs = product_data.get("documents", [])

    tests_str = ", ".join(tests) if tests else "COA, Moisture, Purity, Foreign matter"
    docs_str = ", ".join(docs) if docs else "Certificate of Analysis (COA), Phytosanitary, Certificate of Origin"

    story.append(Paragraph("<b>4. Quality Testing, Certifications & Export Compliance</b>", sec_heading))
    story.append(Spacer(1, 4))
    compliance_data = [
        [Paragraph("<b>Lab Tests Performed</b>", cell_bold), Paragraph(f"Accredited NABL / SGS / Geo-Chem test analysis: {tests_str}", cell_style)],
        [Paragraph("<b>Export Documentation</b>", cell_bold), Paragraph(docs_str, cell_style)],
        [Paragraph("<b>Fumigation & Cargo Care</b>", cell_bold), Paragraph("Phosphine / MBR container fumigation, moisture-proof desiccants, craft-paper lining in container", cell_style)],
    ]
    comp_table = Table(compliance_data, colWidths=[180, 360])
    comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), BRAND_LIGHT_BG),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, BRAND_BORDER),
        ('BOX', (0, 0), (-1, -1), 1, BRAND_BORDER),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(comp_table)
    story.append(Spacer(1, 10))

    # Footer note
    footer_text = f"""<b>Notice:</b> This specification sheet is issued by Bhavyank Global Exim LLP. Values represent standard export commercial trade grades and are backed by third-party certified laboratory analysis reports (COA) per batch. For inquiries, custom mesh or private labelling, contact <b>info@bhavyankglobalexim.com</b>."""
    story.append(Paragraph(footer_text, small_note))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
