from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from .models import ToDoList, Item

def index(response, id):
  #return HttpResponse(f"Hello, world. You're at the main index with ID: {id}")
  return HttpResponse("<h1>Hello, world. You're at the main index with ID: %s </h1>" %id)

def page(request):
  return HttpResponse("<h1>Hallo</h1><br><p>friend</p>" )