from django.shortcuts import render, get_object_or_404, redirect
from .models import *
from django.http import JsonResponse
import json
import datetime #set the transaction_id using datetime 
from .utitls import cookieCart, cookieData, guestOrder
from django.contrib import messages
from django.conf import settings
import requests


def store(request):
    data =  cookieData(request)
    cartItems = data['cartItems']
    
    # if request.user.is_authenticated:
    #     customer = request.user.customer
    #     (order, created) = Order.objects.get_or_create(customer=customer, complete=False)
    #     items = order.orderitem_set.all()
    #     cartItems = order.get_cart_items
    # else:
    #     cookieData = cookieCart(request)
    #     cartItems = cookieData['cartItems']
    
    products = Product.objects.all()
    context = {'products': products, 'cartItems':cartItems}
    return render(request, 'store/store.html', context)

def cart(request): 
    data =  cookieData(request)
    
    cartItems = data['cartItems']
    order = data['order']
    items = data['items']
    # if request.user.is_authenticated:
    #     customer = request.user.customer
    #     (order, created) = Order.objects.get_or_create(customer=customer, complete=False)
    #     items = order.orderitem_set.all()
    #     cartItems = order.get_cart_items
    # else:
    #     cookieData = cookieCart(request)
    #     cartItems = cookieData['cartItems']
    #     order = cookieData['order']
    #     items = cookieData['items']
       

    context = {'items':items, 'order': order, 'cartItems':cartItems}
    return render(request, 'store/cart.html',  context)

def  checkout(request):
    data =  cookieData(request)
    cartItems = data['cartItems']
    order = data['order']
    items = data['items']
    
    context = {'items':items, 'order':order, 'cartItems':cartItems, 'shipiing':False}
    return render(request, 'store/checkout.html',  context)

def updateItem(request):
    data = json.loads(request.body)
    productId = data['productId']
    action = data['action']

    print('productId',  productId )
    print('action', action)


    #get the logged in customer
    customer = request.user.customer
    #get the  product
    product = Product.objects.get(id=productId)
    #get or create the order
    order,created  = Order.objects.get_or_create(customer=customer, complete=False)
    orderItem, created =  OrderItem.objects.get_or_create(order=order, product=product)
    #the reaason for the get or create is because we need to change the value of the orderitem is it already exist, if 
    #it already exists accordinng to the order and productt we dont wanna create a new one wee wannna update the quantity
    if action == 'add':
        orderItem.quantity = orderItem.quantity + 1
    elif  action == 'remove':
        orderItem.quantity = orderItem.quantity -1
    orderItem.save()

    #remove order is the quantity is beloww zero
    if orderItem.quantity <=0:
        orderItem.delete()



    return JsonResponse('Item Was Added', safe=False)

# from django.views.decorators.csrf import csrf_exempt

# @csrf_exempt
def processOrder(request):
    data = json.loads(request.body)
    transaction_id = datetime.datetime.now().timestamp()
    
    if request.user.is_authenticated:
        customer = request.user.customer
        order, created = Order.objects.get_or_create(customer, complete=False)
        

    else:
        customer, order = guestOrder(request, data)

    total =   float(data['form']['total'])
    order.transaction_id = transaction_id

    # next check compare and checck the data that was passed 
    # through foom ouur frontend 
    if  total == float( order.get_cart_total):
        order.complete = True
    order.save()

    if order.shipping == True:
        ShippingAddress.objects.create(
            customer = customer,
            order = order,
            address = data['shipping']['address'],
            city = data['shipping']['city'],
            zipcode = data['shipping']['zipcode'],
            state = data['shipping']['state']
        )
       



    print('DATA', request.body)
    return JsonResponse('Payment Complete', safe=False)
    

#session storage can only store information when a user is log in but cookies will store that for how long
#


def viewPage(request, pk):
    product = get_object_or_404(Product, pk=pk)

    data =  cookieData(request)    
    cartItems = data['cartItems']

    context = {'product': product, 'cartItems':cartItems}
    return render(request, 'store/view.html', context)


def payment_success(request):
    return render(request, 'store/payment_success.html')
