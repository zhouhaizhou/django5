"""
URL configuration for studyDjango project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include,reverse
from django.shortcuts import HttpResponse
from book import views

# https://www.baidu.com/s?wd=python
# URL 与视图的映射

def index(request):
    # 体验路由反转的用法 http://127.0.0.1:8000/book/2  这种模式的路由
    print(reverse('book_detail_path', kwargs={'book_id': 1}))
    # 带有命名空间的
    print(reverse('movie:movie_detail',kwargs={'movie_id':1}))
    return HttpResponse("欢迎学习Django")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index),
    path('book',views.book_detail_query_string),
    path('book/<int:book_id>',views.book_detail_path,name='book_detail_path'),
    
    path('movie/',include('movie.urls'))
]
