from django.shortcuts import render
from .models import Product, Category, Contact 
from django.contrib import messages
from django.db.models import Q  # Import Q for advanced searching

def index(request):
    # Get parameters from the URL
    category_id = request.GET.get('category') 
    search_query = request.GET.get('search')
    categories = Category.objects.all()
    
    # Start with all products
    products = Product.objects.all()

    # Apply Category Filter if selected
    if category_id:
        products = products.filter(category_id=category_id)
    
    # Apply Search Filter (Search by name or description)
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )

    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Save customer inquiry to database
        contact_entry = Contact(name=name, email=email, subject=subject, message=message)
        contact_entry.save() 
        
        # Success alert for the user
        messages.success(request, 'Your message has been sent successfully!')
        
    return render(request, 'contact.html')