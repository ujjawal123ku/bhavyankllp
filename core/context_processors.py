from django.conf import settings


def site(request):
    return {"site": {
        "name": settings.SITE_NAME, "url": settings.SITE_URL, "wa": settings.WHATSAPP_NUMBER,
        "phone": "+91 %s %s" % (settings.WHATSAPP_NUMBER[:5], settings.WHATSAPP_NUMBER[5:]),
        "email": settings.CONTACT_EMAIL, "md": settings.MANAGING_DIRECTOR, "coo": settings.COO,
    }}
