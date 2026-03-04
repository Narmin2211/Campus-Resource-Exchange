from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

class Item(models.Model):
    # CATEGORY CHOICES
    CATEGORY_CHOICES = [
        ('BK', 'Textbooks'),
        ('NB', 'Notebooks'),
        ('CL', 'Calculators'),
        ('OT', 'Other'),
    ]

    seller = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=2, choices=CATEGORY_CHOICES, default='OT')
    image = models.ImageField(upload_to='item_images/', blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    views = models.IntegerField(default=0)
    
    # Availability tracking
    is_available = models.BooleanField(default=True)
    
    # NEW: Rental period tracking
    is_rented = models.BooleanField(default=False)
    rented_until = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name

    # Helper to calculate average rating
    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews:
            total_score = sum([r.rating for r in reviews])
            return total_score / len(reviews)
        return 0
    
    # NEW: Check if item is currently available
    def check_availability(self):
        """Auto-update availability based on rental end date"""
        if self.is_rented and self.rented_until:
            # If rental period has ended, make item available again
            if self.rented_until < timezone.now().date():
                self.is_rented = False
                self.is_available = True
                self.rented_until = None
                self.save()

# Review Model
class Review(models.Model):
    item = models.ForeignKey(Item, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.item.name}"

# Order Model
class Order(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending Confirmation'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    ORDER_TYPE_CHOICES = [
        ('BUY', 'Buy'),
        ('RENT', 'Rent'),
    ]

    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    buyer = models.ForeignKey(User, related_name='buy_orders', on_delete=models.CASCADE)
    seller = models.ForeignKey(User, related_name='sell_orders', on_delete=models.CASCADE)
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    order_type = models.CharField(max_length=4, choices=ORDER_TYPE_CHOICES)
    
    # Only for Renting
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.order_type} - {self.item.name} ({self.status})"