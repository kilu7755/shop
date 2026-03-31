from django.shortcuts import render,redirect,get_object_or_404 # type: ignore
from.models import *

#product
def products(request):
    pid = product.objects.all()
    c=Category.objects.all()
    cid=request.GET.get("name")
    if cid:
        pid=pid.filter(category_id=cid)


    context={
        "pid":pid,
        "c":c
    }
    return render(request,"product.html",context)

def product_details(request, id):
    products = product.objects.get(id=id)
    cid=Category.objects.all()
    context = {"products": products,"cid":cid}
    return render(request, "product_detail.html", context)



def delete_product(request, id):
    products = product.objects.get(id=id)
    products.delete()
    return redirect("product")

def add_product(request):
    category = c.objects.all()

    if request.method == "POST":
        image = request.FILES.get("image")
        name = request.POST.get("name")
        description = request.POST.get("description")
        price = request.POST.get("price")
        category_id = request.POST.get("category")

        c = Category.objects.get(id=category_id)

        product.objects.create(
            name=name,
            description=description,
            price=price,
            category=c,
            image=image,
        )

        return redirect("product")

    context = {"category": category}
    return render(request, "add.html", context)


def update_product(request, id):
    products = product.objects.get(id=id)
    c = Category.objects.all()

    if request.method == "POST":
        products.name = request.POST.get("name")
        products.description = request.POST.get("description")
        products.price = request.POST.get("price")

        category_id = request.POST.get("category")
        products.category = Category.objects.get(id=category_id)

        if request.FILES.get("image"):
            products.image = request.FILES.get("image")

        products.save()
        return redirect("product")

    context = {"products": products, "category": c}
    return render(request, "update.html", context)


# paginator

from django.core.paginator import Paginator
from django.shortcuts import render
from .models import product, Category

def products(request):
    pid = product.objects.all()
    c = Category.objects.all()

    # Filtering by category
    cid = request.GET.get("name")
    if cid:
        pid = pid.filter(category_id=cid)

    # Pagination: 4 products per page
    paginator = Paginator(pid, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj,
        "c": c,
    }
    return render(request, "product.html", context)



