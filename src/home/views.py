from django.shortcuts import render, redirect, get_object_or_404

from .models import Category, Product, Order, OrderItem

from django.contrib.auth.models import User

from django.contrib.auth import login

from django.contrib import messages

from django.contrib.auth.decorators import login_required



# Home

def index(request):
    return render(request, "index.html")



# About

def about(request):
    return render(request, "about.html")



# Services

def services(request):
    return render(request, "services.html")



# Contact

def contact(request):
    return render(request, "contact.html")



# Dynamic Menu

def menu(request):

    products = Product.objects.filter(
        available=True
    )

    categories = Category.objects.all()


    search = request.GET.get("search")

    category_id = request.GET.get("category")



    if search:

        products = products.filter(
            name__icontains=search
        )


    if category_id:

        products = products.filter(
            category_id=category_id
        )


    context = {

        "products": products,

        "categories": categories,

        "search": search,

        "selected_category": category_id,

    }


    return render(
        request,
        "dynamic_menu.html",
        context
    )



# Cart

def cart(request):

    cart = request.session.get(
        "cart",
        {}
    )


    cart_items = []

    grand_total = 0



    for product_id, quantity in cart.items():

        product = get_object_or_404(
            Product,
            id=product_id
        )


        total = product.price * quantity


        grand_total += total


        cart_items.append({

            "product": product,

            "quantity": quantity,

            "total": total,

        })



    context = {

        "cart_items": cart_items,

        "grand_total": grand_total,

    }



    return render(
        request,
        "cart.html",
        context
    )



# Add To Cart

def add_to_cart(request, product_id):

    get_object_or_404(
        Product,
        id=product_id
    )


    cart = request.session.get(
        "cart",
        {}
    )


    if str(product_id) in cart:

        cart[str(product_id)] += 1

    else:

        cart[str(product_id)] = 1



    request.session["cart"] = cart


    return redirect("cart")



# Increase Quantity

def increase_quantity(request, product_id):

    cart = request.session.get(
        "cart",
        {}
    )


    if str(product_id) in cart:

        cart[str(product_id)] += 1



    request.session["cart"] = cart


    return redirect("cart")



# Decrease Quantity

def decrease_quantity(request, product_id):

    cart = request.session.get(
        "cart",
        {}
    )


    if str(product_id) in cart:

        cart[str(product_id)] -= 1


        if cart[str(product_id)] <= 0:

            del cart[str(product_id)]



    request.session["cart"] = cart


    return redirect("cart")



# Remove From Cart

def remove_from_cart(request, product_id):

    cart = request.session.get(
        "cart",
        {}
    )


    if str(product_id) in cart:

        del cart[str(product_id)]



    request.session["cart"] = cart


    return redirect("cart")



# Checkout

@login_required
def checkout(request):

    cart = request.session.get(
        "cart",
        {}
    )


    if not cart:

        return redirect("cart")



    cart_items = []

    grand_total = 0



    for product_id, quantity in cart.items():

        product = get_object_or_404(
            Product,
            id=product_id
        )


        total = product.price * quantity


        grand_total += total



        cart_items.append({

            "product": product,

            "quantity": quantity,

            "total": total,

        })



    if request.method == "POST":


        order = Order.objects.create(

            user=request.user,

            customer_name=request.POST["customer_name"],

            phone=request.POST["phone"],

            email=request.POST["email"],

            address=request.POST["address"],

            total_price=grand_total

        )



        for item in cart_items:


            OrderItem.objects.create(

                order=order,

                product=item["product"],

                quantity=item["quantity"],

                price=item["product"].price

            )



        request.session["cart"] = {}



        return redirect("order_success")



    context = {

        "cart_items": cart_items,

        "grand_total": grand_total

    }



    return render(
        request,
        "checkout.html",
        context
    )



# Order Success

def order_success(request):

    return render(
        request,
        "order_success.html"
    )



# Register

def register(request):

    if request.method == "POST":


        username = request.POST["username"]

        email = request.POST["email"]

        password = request.POST["password"]



        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists"
            )

            return redirect("register")



        user = User.objects.create_user(

            username=username,

            email=email,

            password=password

        )


        login(
            request,
            user
        )


        return redirect("home")



    return render(
        request,
        "register.html"
    )



# My Orders

@login_required
def my_orders(request):

    orders = Order.objects.filter(

        user=request.user

    ).order_by(
        "-created_at"
    )


    context = {

        "orders": orders

    }



    return render(

        request,

        "my_orders.html",

        context

    )