import re

import qrcode
from django import template
from django.conf import settings
from django.utils.safestring import mark_safe
from qrcode.image.svg import SvgPathImage

register = template.Library()


@register.filter
def in_pg(page, pgs):
    """True when the current page is listed in a data-pg attribute value."""
    return page in pgs.split()


@register.simple_tag
def qr_svg(size=140):
    """Inline QR code with the company, both leaders and the contact details."""
    text = "\n".join([
        settings.SITE_NAME,
        "MD: %s" % settings.MANAGING_DIRECTOR,
        "COO: %s" % settings.COO,
        "WhatsApp: +91 %s" % settings.WHATSAPP_NUMBER,
        "Email: %s" % settings.CONTACT_EMAIL,
        settings.SITE_URL,
    ])
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_L, border=0, box_size=10)
    qr.add_data(text)
    qr.make(fit=True)
    svg = qr.make_image(image_factory=SvgPathImage).to_string(encoding="unicode")
    svg = re.sub(r"<\?xml[^>]*\?>", "", svg)
    svg = re.sub(r'width="[^"]*"', 'width="%s"' % size, svg, count=1)
    svg = re.sub(r'height="[^"]*"', 'height="%s"' % size, svg, count=1)
    svg = svg.replace("<svg ", '<svg role="img" aria-label="QR code with contact details" ', 1)
    return mark_safe(svg)
