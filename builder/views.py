from django.shortcuts import render

# builder/views.py
from django.shortcuts import render
from .models import Category

def pc_builder_view(request):
    categories = Category.objects.prefetch_related('components').all()
    context = {
        'categories': categories
    }
    return render(request, 'builder/pc_builder.html', context)# Create your views here.
# builder/views.py (add this function)
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .models import Component, Order

@login_required # This ensures only logged-in users can place an order
def place_order_view(request):
    if request.method == 'POST':
        # In a real app, you'd get component IDs from the session
        # For this example, let's imagine they are submitted in the POST request
        component_ids = request.POST.getlist('component_ids') 
        
        # Fake payment details from the form
        card_name = request.POST.get('cardholder_name')
        card_num = request.POST.get('card_number')

        components = Component.objects.filter(id__in=component_ids)
        total_price = sum(c.price for c in components)

        # Create the Order object
        order = Order.objects.create(
            user=request.user,
            total_price=total_price,
            cardholder_name=card_name,
            card_number=card_num
        )
        order.components.set(components)
        
        # Here you would clear the build from the session
        # request.session['build'] = {}

        return redirect('order_success_page') # Redirect to a "Thank You" page
    
    # If not POST, redirect to the builder
    return redirect('pc_builder')
