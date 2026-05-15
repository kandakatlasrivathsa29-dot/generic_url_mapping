from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def biryani(request):
    return HttpResponse('<center><h1>FOOD</h1><li>CHICKEN DUM BIRYANI</li><li>GUNTUR BIRYANI</li><li>LOLIPOP BIRYANI</li><li>FRY BIRYANI</li></center>')