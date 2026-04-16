from django.contrib import admin
from .models import *




class OrderItemInlines(admin.StackedInline):
    model = OrderItem
    autocomplete_fields = ['product']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    search_fields = ['name']
    

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    search_fields = ['user']



@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInlines]
    autocomplete_fields = ['customer']
    

admin.site.register(OrderItem)

admin.site.register(ShippingAddress)
