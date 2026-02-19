from django.shortcuts import render
from .models import Product, Category, Contact 
from django.contrib import messages

def index(request):
    category_id = request.GET.get('category') 
    search_query = request.GET.get('search')
    categories = Category.objects.all()
    
    products = Product.objects.all()

    if category_id:
        products = products.filter(category_id=category_id)
    
    if search_query:
        products = products.filter(name__icontains=search_query)

    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html')

# ADD THIS FUNCTION TO FIX THE ERROR
def services(request):
    return render(request, 'services.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        contact_entry = Contact(name=name, email=email, subject=subject, message=message)
        contact_entry.save()
        
        messages.success(request, 'Your message has been sent successfully!')
        
    return render(request, 'contact.html')