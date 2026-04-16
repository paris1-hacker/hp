from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator


class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True )
    name = models.CharField(max_length=255, null=True)
    email = models.CharField(max_length=255, null=True)

    def  __str__(self):
        return f' i am {self.name } - This is my {self.email}'



class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    digital = models.BooleanField(default=False, null=True, blank=True) #this defines if  a product is a physical product is yes then it is open for shpiining
    image = models.ImageField(null=True, blank=True) 
    description = models.TextField(null=True, blank=True)

    
    def __str__(self):
        return self.name 
    
    @property
    def imageURL(self):
        try:
            url = self.image.url
        except:
            url = ''
        return url

    


class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    complete = models.BooleanField(default=False) #if false it is an open cart, customer can continnuue adding items, if true its a close cart wen need to crate items and add them to another cart
    transaction_id = models.CharField(max_length=255, null=True)
   
    def __str__(self):
        return str(self.id)
    
    
    @property
    def get_cart_total(self):
        orderitems = self.orderitem_set.all()
        total = sum([item.get_total for item in orderitems])
        return total
    #set the value of total to the return value of a loop that wee're gonna create thats gonna calculate orderitems ge total value
      
    @property
    def shipping(self):
        shipping = False
        orderitems = self.orderitem_set.all()
        for i in orderitems:
            if i.product.digital ==  False:
                shipping  = True 
        return shipping


    @property 
    def get_cart_items(self):
        orderitems = self.orderitem_set.all()
        total = sum([item.quantity for item in orderitems])
        return total

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=0, null=True, blank=True, validators=[MinValueValidator(1)])
    date_added = models.DateTimeField(auto_now_add=True)

    @property
    def get_total(self):
        total= self.quantity * self.product.price
        return total
    
#gives us information about a customer
class ShippingAddress(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
    address = models.TextField(null=False)
    city = models.CharField(max_length=255, null=False)
    zipcode = models.CharField(max_length=255, null=False)
    state = models.CharField(max_length=255, null=False)
    date_added = models.DateTimeField(auto_now_add=True)

    def  __str__(self):
        return self.address





