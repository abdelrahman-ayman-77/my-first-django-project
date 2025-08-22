from django.shortcuts import render , get_object_or_404
from .cart import Cart
from products.models import Device
from django.http import JsonResponse
def cart_summary(request):
    return render(request,'cart_summary.html',{})

def cart_add(request):
    cart=Cart(request)
    if request.POST.get('action') =='post':
        product_id=request.POST.get('product_id')
        product=get_object_or_404(Device,id=product_id)
        cart.add(product=product)
        response=JsonResponse({'product_name : ':product.name})
        return response

def cart_delete(request):
    return render(request,'cart_delete.html',{})

def cart_update(request):
    return render(request,'cart_update.html',{})
