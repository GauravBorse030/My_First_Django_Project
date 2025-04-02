from django.shortcuts import render,HttpResponse,redirect
from Home.models import Book
from Home.models import LogIn
from Home.models import SignUp 
from datetime import datetime
from django. contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
# Create your views here.
def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')
    # return HttpResponse('This is about page')

def menu(request):
    return render(request,'menu.html')

# def book(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         email = request.POST.get("email")
#         message = request.POST.get("message")
#         Contact_view = Book(name= name,email=email,message=message,date=datetime.today())
#         Contact_view.save()
#         messages.success(request, "Your message has been Sent!") 
#     return render(request,'book.html')
def book(request):
    if request.method == "POST":
        full_name=  request.POST.get("full_name")
        mobile_no=  request.POST.get("mobile_no")
        email = request.POST.get("email")
        person = request.POST.get("person")
        
        book = Book(full_name=full_name,mobile_no=mobile_no,email=email,person=person,date=datetime.today())
        book.save()
        messages.success(request, "Your have Succesfully ordered!") 
        return render(request, 'book.html')
    
    return render(request, 'book.html')

def login_view(request):
    if request.method == "POST":
        email_id = request.POST.get("email_id")
        password = request.POST.get("password")
        
        user = authenticate(request, email_id=email_id, password=password)
        log_entry = LogIn(email_id=email_id, password=password, date=datetime.today())
        
        if user is not None:
            log_entry.save()
            login(request, user)
            messages.success(request, "You have successfully logged in!")
            return redirect(request, "index.html")
        else:       
            messages.error(request, "Wrong email or password.")
            return render(request, 'login.html')
    
    return render(request, 'login.html')

def signup(request):
    if request.method == "POST":
        full_name=  request.POST.get("full_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        signup_view = SignUp(full_name=full_name,email=email,password=password,date=datetime.today())
        signup_view.save()
        messages.success(request, "Your have Succesfully SignUp!") 
        return render(request,'index.html')
    return render(request,'signup.html')

# makemigrations-> create changes and store in a File
# migrate-> apply the pending changes created by makemigrations


    # return HttpResponse('This is contact us page')
