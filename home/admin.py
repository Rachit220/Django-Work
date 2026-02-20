from django.contrib import admin
from .models import Product, Category, Contact

# Customizing the Admin Header
admin.site.site_header = "Rachit Collection Admin"
admin.site.site_title = "Boutique Management"
admin.site.index_title = "Welcome to Rachit Collection Portal"

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_featured', 'in_stock')
    list_filter = ('category', 'is_featured', 'in_stock')
    search_fields = ('name', 'description')
    list_editable = ('price', 'in_stock', 'is_featured') 

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'date') # Assumes you have a date field
    readonly_fields = ('name', 'email', 'subject', 'message') # Keep messages safe from accidental edits

admin.site.register(Category)