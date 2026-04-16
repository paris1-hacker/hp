import json
from .models import *




def cookieCart(request):
    #getting the cart from  our cookies
    try:
        cart = json.loads(request.COOKIES['cart'])
    except:
        cart = {}

    print('cart', cart)
    items = []
    order = {'get_cart_items':0, 'get_cart_total': 0, 'shipiing':False}
    cartItems = order['get_cart_items']




    for i in cart:
        #the try block indicate that if anything goes wrong when quering the data
        # e.g an item exixting in the cart is removed from the databbase it throws an error when loading cart 
        #so to avoid this we use the try except block to prevent the user from seeing any errors.
        try:
            #updating the cartitems for
            cartItems += cart[i]['quantity']

            product = Product.objects.get(id=i)
            #getting the total of each item 
            total = (product.price * cart[i]['quantity']) 

            order['get_cart_total'] += total

            order['get_cart_items'] += cart[i]['quantity']

            item = {
                'product': {
                    'id': product.id, 
                    'name': product.name,
                    'price': product.price, 
                    'imageURL': product.imageURL, 
                },

                'quantity': cart[i]['quantity'], 
                'get_total': total,
            }

            items.append(item)

            #if the product is a pyhsical product
            # #yes it needs to be shipped  
            if product.digital == False:
                order['shipiing'] = True
        except:
            pass

    return {'cartItems': cartItems, 'order': order, 'items': items}



def cookieData(request):
    if request.user.is_authenticated:
        customer = request.user.customer
        (order, created) = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItems = order.get_cart_items
    else:
        cookieData = cookieCart(request)
        cartItems = cookieData['cartItems']
        order = cookieData['order']
        items = cookieData['items']    
    return {'cartItems': cartItems, 'order': order, 'items': items}



def  guestOrder(request, data):
    print('User is not logged in')

    print('COOKIES', request.COOKIES)  #PRINT out the cookies sent to the backend
    name = data['form']['name']
    email = data['form']['email']

    #next get the cart data
    cookieData = cookieCart(request)
    items = cookieData['items']

    #create or customer
    customer, created = Customer.objects.get_or_create(

        email = email
        #for this a customer can shop without actually been a user, 
        #we dont have to create a neew user each time that user checks out

        #if there use the same email, look for that email and if it exisit
        #we are gonna attach them to that customer, but they still dont have an accountt with us

        # and we're able to actually still access their old values so we can see how many times a guest user has shopped
        # with us and if this customer ever wants to create an account this way their account doesn't get reset they can
        # create an account and we can attach all of their previous orders before they're ever a user with us and still
        # see all the previous orders so that way we were able to actually trace a certain user behavior and not have to create
        #multiple account here, 

        # we get thhe data from the form and 
        #we set the customer.name and customer.email value outside of the create method 
        #if the email is the same we can actually use that customer but if they decide to change  that value
        # thats is why we set that field outside not inside thhe create method.  
    )
    customer.name = name
    customer.save()

    order = Order.objects.create(
        customer = customer, 
        complete = False
    )
    #for order items, note it is a list of dict, we are loop
    # through them and add this items to the database and create them..
    # then attach them to the order objects we just creaated 

    for item in items:
        # we first  querry thhe produt because to have an orderitem , it must be attached to a product and to an   order 
        product = Product.objects.get(id=item['product']['id'])

        orderItem = OrderItem.objects.create(
            product=product, 
            order=order, 
            quantity = item['quantity']
        )
        #on eacch itteration we are creating a new ordder item
    return customer, order