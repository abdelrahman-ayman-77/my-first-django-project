from django.shortcuts import render,redirect
from .models import Device ,Category
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from .forms import SignUpForm

def product(request,pk):
    item=Device.objects.get(id=pk)
    return render(request,'pages/lol/product.html',{'item':item})

def products(request):
    pag=Paginator(Device.objects.all(),6)
    page=request.GET.get('page')
    items=pag.get_page(page)
    return render(request,'pages/lol/products.html',{'obj':Device.objects.all(),'first3':Device.objects.all()[:3],'items':items})

def searched(request):
    
    if request.method == "POST":
        search_target=request.POST.get('search_text')
        search_obj=Device.objects.filter(name__icontains=search_target)
        return render(request,'pages/lol/searched.html',{'searched_items':search_obj,'obj':Device.objects.all()})
    
    return render(request,'pages/lol/searched.html')
    
def category(request,category_name):
    category_target=Category.objects.get(name=category_name)
    item=Device.objects.filter(category=category_target)
    return render(request,'pages/lol/category.html',{'item':item})

def login_user(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,"you have login successfully")
            return redirect('products')    
        else :
            messages.success(request,"there is an error")
            return redirect('products')   
    else:
        return render(request,'pages/lol/login.html')

def logout_user(request):
    logout(request)
    messages.success(request,"you have logout successfully")
    return redirect('products')

def register_user(request):
    form=SignUpForm()
    if request.method =="POST":
        form=SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username=form.cleaned_data['username']
            password=form.cleaned_data['password1']
            user=authenticate(username=username,password=password)
            login(request,user)
            messages.success(request,"you have registered succssefully!!")
            return redirect('products')
        else:    
            messages.error(request,"there is an error")
            return redirect('register')
    else:   
        return render(request,'pages/lol/register.html',{'form':form})
