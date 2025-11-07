from django.urls import path 
from .views import helloView, HomeView, BookListView

urlpatterns = [
    path('hello/', helloView.as_view(), name='salom'),
    path('hello/<str:name>/', helloView.as_view(), name='salom'),
    path('', HomeView.as_view(), name='home'),
    path('books/', BookListView.as_view(), name='booklist'),
    
]