from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from django.views import View
from django.views.generic import TemplateView, ListView
from django.utils import timezone
from .models import Book

# Create your views here.

def index(request: HttpResponse):
    return HttpResponse("<h1> hello world </h1>")

# 1-masala
class helloView(View):
    def get(self, request):
        return HttpResponse(request, "helloView")
    def post(self, request):
        return HttpResponse("Postdan")

# 2-masala
class helloView(View):
    def get(self, request, name=None):
        if name:
            return HttpResponse(f"salom {name}")
        return HttpResponse("helloView")

# 3-masala
class HomeView(TemplateView):
    template_name = 'core/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = 'Welcome_home'
        return context
    
# 4-masala
class HomeView(TemplateView):
    template_name = 'core/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = 'Welcome_home'
        context["current_time"] = timezone.now()
        return context
    
# 5-masala
class BookListView(ListView):
    model = Book
    template_name = "book_list.html"
    context_object_name = "books"
    ordering = ['published_date']


# 6-masala
class BookListView(ListView):
    model = Book
    template_name = "book_list.html"
    context_object_name = "books"
    ordering = ['published_date']

    def get_queryset(self):
        queryset = super().get_queryset()
        author = self.request.GET.get('author')
        if author:
            queryset = queryset.filter(author__iexact=author)
        return queryset