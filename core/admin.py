from django.contrib import admin
from django.contrib.auth.models import Group, User
from django.db.models import F
from django.utils.html import format_html

from .models import BlogPost, Category, Product

admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "order", "product_count")
    list_editable = ("order",)
    search_fields = ("name",)

    @admin.display(description="Products")
    def product_count(self, obj):
        return obj.products.count()


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("thumb", "name", "category", "hs_code", "order", "is_active")
    list_display_links = ("thumb", "name")
    list_editable = ("order", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("name", "description", "hs_code", "varieties")
    prepopulated_fields = {"slug": ("name",)}
    actions = ["move_to_top", "hide", "show"]
    save_on_top = True

    @admin.display(description="Image")
    def thumb(self, obj):
        return format_html('<img src="{}" style="width:48px;height:48px;object-fit:cover;border-radius:8px">', obj.image_url)

    @admin.action(description="Move selected products to the top of the list")
    def move_to_top(self, request, queryset):
        ids = list(queryset.order_by("order", "name").values_list("pk", flat=True))
        Product.objects.exclude(pk__in=ids).update(order=F("order") + len(ids))
        for i, pk in enumerate(ids):
            Product.objects.filter(pk=pk).update(order=i)

    @admin.action(description="Hide selected products")
    def hide(self, request, queryset):
        queryset.update(is_active=False)

    @admin.action(description="Show selected products")
    def show(self, request, queryset):
        queryset.update(is_active=True)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "is_published")
    list_editable = ("is_published",)
    list_filter = ("is_published", "date")
    search_fields = ("title", "body")
    prepopulated_fields = {"slug": ("title",)}
    date_hierarchy = "date"
