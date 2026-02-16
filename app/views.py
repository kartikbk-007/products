from django.shortcuts import render
from django.http import HttpResponse
from .models import product

# Create your views here.


def all_products(request):
    context = {
        'products': product.objects.all()
    }
    return render(request, 'all_products.html', context)


def oneproduct(request, pk):
    try:
        context = {
            'product': product.objects.get(pk=pk)
        }
        return render(request, 'oneproduct.html', context)
    except product.DoesNotExist:
        return HttpResponse("product not found", status=404)


def category_product(request, category):
    context = {
        'products': product.objects.filter(category=category.lower())
    }
    return render(request, 'all_products.html', context)
