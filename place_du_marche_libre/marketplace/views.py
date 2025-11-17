from django.shortcuts import render
from django.http import HttpResponse
from . import models
import re
# Create your views here.

def index(request):
    message="Ceci est la page marketplace, où il y aura les annonces "
    return HttpResponse(message)