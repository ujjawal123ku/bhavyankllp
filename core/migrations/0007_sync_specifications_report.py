from django.db import migrations

def sync_specs(apps, schema_editor):
    from core.specs import sync_products_with_specs
    sync_products_with_specs()

def reverse_sync(apps, schema_editor):
    pass

class Migration(migrations.Migration):

    dependencies = [
        ('core', '0006_add_catalog_blog_posts'),
    ]

    operations = [
        migrations.RunPython(sync_specs, reverse_sync),
    ]
