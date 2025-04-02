from django.contrib import admin
from Home.models import Book
from Home.models import LogIn
from Home.models import SignUp
# Register your models here.

admin.site.register(Book)
admin.site.register(LogIn)
admin.site.register(SignUp)
# admin.site.register(authenticate)
