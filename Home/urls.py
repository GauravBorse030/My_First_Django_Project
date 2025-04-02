from django.contrib import admin
from django.urls import path
from Home import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index,name='Home'),
    path('about',views.about,name='about'),
    path('book',views.book,name='book'),
    path('menu',views.menu,name='menu'),
    path('login',views.login_view,name='login'),
    path('signup',views.signup,name='signup')
]