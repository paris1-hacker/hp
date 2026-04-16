
let viewbutton = document.getElementsByClassName('viewbtn')

for (let i=0; i<viewbutton.length; i++){
    viewbutton[i].addEventListener('click', function(){
        console.log('View button clicked')

        let productId = this.dataset.product
        console.log(productId)

    })
}




const updatebtn = document.getElementsByClassName('update-cart')


for (let i =0; i<updatebtn.length; i++){
    updatebtn[i].addEventListener('click', function(){
        let productId = this.dataset.product
        let action = this.dataset.action

        console.log('productId', productId, 'action', action )
       
        console.log('USER', user)

        // create a view to send this data
        if(user ==='AnonymousUser'){
            addCookieItem(productId, action)
        }else{
           updateUserOrder(productId, action)
        }


    })
}


function addCookieItem(productId, action){
    console.log('User is not Loggeed in')


    if (action == 'add'){
        // first check if our cart has that product id in it
        if(cart[productId] === undefined){ // if the iteem is not in the cart 
            cart[productId] = {
                'quantity': 1
            }
        } else{
            cart[productId]['quantity'] +=1

        }
    }
    if (action == 'remove'){
        cart[productId]['quantity'] -=1
        
        if(cart[productId]['quantity'] <=0){
            console.log('Remove Item')

            delete cart [productId]
        }    
    }
    document.cookie ='cart=' + JSON.stringify(cart) + ";domain=;path=/"
    console.log('cart', cart)
    location.reload()
    
}

function updateUserOrder(productId, action){
    console.log('User is logged in, sending data')

     //to snedd this data we are gonna use the fetch api and 
     // we are gonna set the url  that we wannna send the post data to
     let url = '/update-item/'
     // the second params defines  the data we wanna send
    fetch(url, {
        method:'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken':csrftoken, 
        },

        body: JSON.stringify({'productId': productId, 'action': action})
        // we wanna return a promise, this is gonna be the response we get
        // after we send the data to the updateitem view, 
        //so we are gonna send the data to the view and once the data is process
        // we wanna return the jsonrepsonsne as a promise to fetch    
   
     })

     .then((response)=>{
        return response.json()
     })

     .then((data)=>{
        //make sure our page reloads once a new data get it so we'll see it
        console.log('data', data)
        location.reload()
     })
}

//for sending post requst to the server, a csrf token must be attached

