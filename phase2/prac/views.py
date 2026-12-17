from django.shortcuts import render

# Create your views here.

def dash(req):
    context = { 
        "user" : {"name": "sujith kumar", "role": "full stack developer"},

    }