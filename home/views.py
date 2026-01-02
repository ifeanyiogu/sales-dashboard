from django.shortcuts import render
from django.http import JsonResponse
from django.utils import timezone
from django.db.models import Sum 
from datetime import timedelta
import datetime

from .utils import require_login
from .models import Ledger, Product, Sale

from decimal import Decimal
# Create your views here.

@require_login
def home(request):
    try:
        user = request.user
        ledger, _ = Ledger.objects.get_or_create(user=user)
        sales = []
        products = []
        if hasattr(ledger, "sales"):
            sales = ledger.sales.all().order_by('-date')

        
        if hasattr(ledger, "products"):
            products = ledger.products.all()
            
        return render(request, "home/index.html", {"sales":sales, "products":products})
        
    except Exception as e:
        return render(request, "home/index.html", {"error":str(e)})
        
        
@require_login     
def createSale(request):
    try:
        user = request.user
        product_id = request.POST.get("product", "").strip()
        qt = request.POST.get("qt", "").strip()
        
        if product_id == "" or qt == "":
            raise Exception("product or quantity is missing")
            
        qt_int = int(qt)
        product_int = int(product_id)
        
        ledger, _ = Ledger.objects.get_or_create(user=user)
        
        if hasattr(ledger, "products"):
            product = ledger.products.get(pk=product_int)
            
            
            sale = ledger.sales.create(product=product, quantity=qt_int)
            
            return JsonResponse({"status": "success", "sale": {"id":sale.pk, "product":sale.product.name, "price":sale.product.price, "quantity":sale.quantity, "amount":sale.price, 'date':sale.date}}, status=201)
        else:
            raise Exception("Cannot Find your products, Create one now")
            
    except Product.DoesNotExist:
        return JsonResponse({"error": "Product is not available"}, status=400)
        
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)
        
@require_login       
def createProduct(request):
    try:
        user = request.user
        ledger, _ = Ledger.objects.get_or_create(user=user)
        name = request.POST.get("name", "").strip()
        price = request.POST.get("price", "").strip()
        
        if name == "" or price == "":
            raise Exception("product name or price missing")
        
        price_dec = Decimal(price)
        
        product = ledger.products.create(price=price_dec, name=name)
        
        return JsonResponse({"status":"success", "product":{"id":product.pk, "name":product.name, "price":product.price}}, status=201)
       
       
        
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)
        
@require_login
def show_analytics(request):
    try:
        user = request.user
        ledger, _ = Ledger.objects.get_or_create(user=user)
        
        products = None
        sales = None
        data = {}
        
        if hasattr(ledger, 'products'):
            products = ledger.products.prefetch_related('sales')
        if hasattr(ledger, 'sales'):
            sales = ledger.sales.prefetch_related('product')
        
        total_sales = sales.count() if sales else 0
        total_revenue = sales.aggregate(total=Sum('price'))['total'] if sales else 0.0
        products_sold = {}
        products_sold['count'] = sales.aggregate(total=Sum('quantity'))['total'] if sales else 0 
        items = []
        if products:
            for product in products.annotate(quantity_sold=Sum('sales__quantity'), revenue=Sum('sales__price')).all().order_by('-quantity_sold'):
                if hasattr(product, 'sales'):
                    item = {'product_name':product.name, 'sales_count':product.sales.count(), 'quantity_sold':product.quantity_sold, 'revenue':product.revenue}
                    items.append(item)
        products_sold["items"] = items
        data['products_sold'] = products_sold
        data['total_revenue'] = total_revenue
        data['total_sales'] = total_sales
        
        return render(request, 'home/analytics.html', {'data':data})
        
    except Exception as e:
        return render(request, 'home/analytics.html', {'error':str(e)})