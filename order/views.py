from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
import json
from products.models import Product
from order.models import Order, OrderItem

def order_list(request):
    orders = [] 
    return render(request, 'order/order_list.html', {'orders': orders})


@login_required
@require_http_methods(["POST"])
def add_to_order(request):
    try:
        data = json.loads(request.body)
        product_id = data.get('product_id')
        quantity = int(data.get('quantity', 1))
        
        product = Product.objects.get(pk=product_id)
        
        if not product.is_available or quantity > product.quantity:
            return JsonResponse({
                'success': False, 
                'message': 'Товар недоступен или запрошенное количество больше доступного'
            }, status=400)
        
        order, created = Order.objects.get_or_create(
            user=request.user,
            status='pending'
        )
        
        order_item, item_created = OrderItem.objects.get_or_create(
            order=order,
            product=product,
            defaults={'quantity': quantity}
        )
        
        if not item_created:
            order_item.quantity += quantity
            order_item.save()
        
        return JsonResponse({
            'success': True, 
            'message': 'Товар успешно добавлен в заказ'
        })
    
    except Product.DoesNotExist:
        return JsonResponse({
            'success': False, 
            'message': 'Товар не найден'
        }, status=404)
    
    except Exception as e:
        return JsonResponse({
            'success': False, 
            'message': f'Ошибка: {str(e)}'
        }, status=400)
