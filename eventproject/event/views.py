from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from event.models import *
from .forms import *


def home(r):
    return render(r,'home.html')
def log_inpage(r):
    if r.method == 'POST':
        username = r.POST.get('username')
        password = r.POST.get('password')

        user = authenticate(r, username=username, password=password) 
        if user:
            login(r, user)
            return redirect('home')
        else:
            messages.warning(r, 'Invalid credentials')
            return redirect('log_inpage')
    return render(r, 'log_inpage.html')

def sign_uppage(r):
    if r.method == 'POST':
        username = r.POST.get('username')
        full_name = r.POST.get('full_name')
        profile_image = r.FILES.get('profile_image')
        password = r.POST.get('password')
        confirm_password = r.POST.get('confirm_password')


        if EventUserModel.objects.filter(username=username).exists():
            messages.warning(r, 'User already exists')
            return redirect('sign_uppage')

        if password == confirm_password:
            EventUserModel.objects.create_user(
                username=username,
                full_name=full_name,
                profile_image=profile_image,
                password=password,
                user_type='creator'
            )
            messages.success(r, 'Successfully created')
            return redirect('log_inpage')
        else:
            messages.warning(r, 'Passwords do not match')
            return redirect('sign_uppage')
    return render(r, 'sign_uppage.html')

def logoutpage(r):
    logout(r)
    return redirect('log_inpage')


def catagory(r):
    catagory= CategoryModel.objects.all()
    return render(r,'catagory/catagory.html',{'catagory':catagory})

def add_catagory(r):
    if r.method=='POST':
        category_name = r.POST.get('category_name')
        CategoryModel.objects.create(
            category_name=category_name
        ) 
        return redirect('catagory')
    
    return render(r,'catagory/add_catagory.html')

def edit_catagory(r,id):
    e_catagory= CategoryModel.objects.get(id=id)

    if r.method=='POST':
        e_catagory.category_name = r.POST.get('category_name')
        e_catagory.save()
        return redirect('catagory')
    
    return render(r,'catagory/edit_catagory.html',{'e_catagory':e_catagory})

def delete_catagory(r,id):
    CategoryModel.objects.get(id=id).delete()
    return redirect('catagory')



def eventlist(r):
    event=EventModel.objects.all()

    return render(r,'event/eventlist.html',{'event':event})

def addevent(r):
    user=r.user
    event_form=EventModelform()
    if r.method=="POST":
        event_form=EventModelform(r.POST)
        if event_form.is_valid:
            event=event_form.save(commit=False)
            event.created_by=user
            event.save()
            return redirect('eventlist')
    context={
        'event_form':event_form
        }
    return render(r,'event/addevent.html',context)

def edit_event(r,id):
    e_event=EventModel.objects.get(id=id)
    event_form=EventModelform(instance=e_event)
    context={
        'event_form':event_form,
        'e_event':e_event
         }
    if r.method=="POST":
        event_form=EventModelform(r.POST,instance=e_event)
        if event_form.is_valid:
            event=event_form.save(commit=False)
            event.created_by=r.user
            event.save()
            return redirect('eventlist')
    return render(r,'event/edit_event.html',context)

def delete_event(r,id):
    EventModel.objects.get(id=id).delete()
    return redirect('eventlist')