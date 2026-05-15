from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def snacks(request):
    return HttpResponse('<center><h1><th>instamart</th></h1><li>CAKES</li><li>CHOCKLETS</li><li>MILKSHAKES</li><li>DESSERT</li></center>')
