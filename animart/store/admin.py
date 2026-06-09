from django.contrib import admin
from .models import Category, Product, Cart, CartItem, Order, OrderItem

admin.site.site_header  = "Animart Admin"
admin.site.site_title   = "Animart"
admin.site.index_title  = "Store Management"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon']
    prepopulated_fields = {'slug': ('name',)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product_name', 'price', 'quantity', 'subtotal']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display  = ['name', 'category', 'price', 'stock', 'rating', 'is_featured', 'is_new']
    list_filter   = ['category', 'is_featured', 'is_new']
    list_editable = ['price', 'stock', 'is_featured', 'is_new']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_per_page = 20


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'total_items', 'total_price', 'created_at']
    inlines = [CartItemInline]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display  = ['order_number', 'user', 'status', 'total_price', 'payment_method', 'created_at']
    list_filter   = ['status', 'payment_method']
    list_editable = ['status']
    search_fields = ['order_number', 'shipping_name', 'shipping_email']
    readonly_fields = ['order_number', 'created_at', 'updated_at']
    inlines = [OrderItemInline]
    list_per_page = 20
