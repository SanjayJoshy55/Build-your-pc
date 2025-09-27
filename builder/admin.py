from django.contrib import admin

# builder/admin.py
from django.contrib import admin
from .models import Category, Component, Order

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Component)
class ComponentAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    list_filter = ('category',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'order_date')
    list_filter = ('order_date',) # This enables filtering by day, month, year!
    readonly_fields = ('user', 'components_list', 'total_price', 'order_date')
    
    def components_list(self, obj):
        return ", ".join([c.name for c in obj.components.all()])
    components_list.short_description = "Components"

    # Disable adding new orders from the admin
    def has_add_permission(self, request):
        return False# Register your models here.
