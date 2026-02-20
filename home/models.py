from django.db import models

# --- Category Model ---
class Category(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

# --- Product Model ---
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    image = models.ImageField(upload_to='clothing_pics/')
    
    # CHANGE 1: Rename 'is_stock' to 'in_stock' to match admin.py
    in_stock = models.BooleanField(default=True)
    
    # CHANGE 2: Add 'is_featured' to highlight premium items on homepage
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.name

# --- Contact Model ---
class Contact(models.Model):
    name = models.CharField(max_length=122)
    email = models.CharField(max_length=122)
    subject = models.CharField(max_length=122)
    message = models.TextField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name