from django.shortcuts import render
from django.db.models import Sum
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from .models import Product, OrderItem

def catalog_view(request):
    start_date = date(2027, 5, 1)
    end_date = date(2027, 5, 31)

    ordered_articles = OrderItem.objects.filter(
        order__order_date__date__gte=start_date,
        order__order_date__date__lte=end_date
    ).values_list('product__article', flat=True).distinct()

    products = Product.objects.annotate(
        total_stock=Sum('stockitem__quantity')
    ).all()

    for product in products:
        stock = product.total_stock or 0
        product.stock_text = "много" if stock > 5 else "мало"
        product.is_highlighted = 0 <= stock <= 3

        base_price = Decimal(str(product.price))
        if product.article in ordered_articles:
            product.final_price = base_price
        else:
            product.final_price = (base_price * Decimal('0.75')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        product.category_name = product.subcategory.category.category_name

    return render(request, 'catalog.html', {'products': products})