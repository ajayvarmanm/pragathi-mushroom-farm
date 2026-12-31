# Create your models here.
from django.db import models
import uuid
class Contact(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.email}"

    class Meta:
        ordering = ['-created_at']

class GalleryImage(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=50, choices=[
        ('farm', 'Farm'),
        ('mushrooms', 'Mushrooms'),
        ('team', 'Team'),
        ('delivery', 'Delivery'),
    ], default='farm')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title



    

    





class FranchiseApplication(models.Model):
    INVESTMENT_CHOICES = [
        ('under-50k', 'Under $50,000'),
        ('50k-100k', '$50,000 - $100,000'),
        ('100k-250k', '$100,000 - $250,000'),
        ('250k-plus', '$250,000+'),
    ]

    TIMEFRAME_CHOICES = [
        ('immediately', 'Immediately (1-3 months)'),
        ('mid-term', '3-6 months'),
        ('long-term', '6-12 months'),
        ('exploring', 'Just researching'),
    ]

    EXPERIENCE_CHOICES = [
        ('franchise-owner', 'Current/Previous Franchise Owner'),
        ('business-owner', 'Business Owner'),
        ('managerial', 'Management / Corporate'),
        ('first-time', 'First-Time Entrepreneur'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    city = models.CharField(max_length=100)
    preferred_location = models.CharField(max_length=200, blank=True)
    investment_capacity = models.CharField(max_length=20, choices=INVESTMENT_CHOICES)
    timeframe = models.CharField(max_length=20, choices=TIMEFRAME_CHOICES)
    experience = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES)
    comments = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_processed = models.BooleanField(default=False)
    notes = models.TextField(blank=True, help_text="Internal notes for admin")

    def __str__(self):
        return f"{self.full_name} - {self.email}"

    class Meta:
        ordering = ['-submitted_at']
        verbose_name = "Franchise Application"
        verbose_name_plural = "Franchise Applications"


# core/models.py
from django.db import models

class JobApplication(models.Model):
    ROLE_CHOICES = [
        ('qc_inspector', 'Quality Control Inspector'),
        ('farm_manager', 'Farm Manager / Supervisor'),
        ('compost_technician', 'Compost/Spawn Technician'),
        ('sales_marketing', 'Sales & Marketing Executive'),
        ('other', 'Others / General Application'),
    ]

    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    resume = models.FileField(upload_to='resumes/')
    cover_letter = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.full_name} - {self.get_role_display()}"


    from django.db import models

class CallbackRequest(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    product = models.CharField(max_length=255)
    is_resolved = models.BooleanField(default=False, help_text="Check once the customer has been called.")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Callback Request"
        verbose_name_plural = "Callback Requests"

    def __str__(self):
        return f"{self.name} - {self.phone} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"


class ProductOrder(models.Model):
    order_number = models.CharField(max_length=24, unique=True, editable=False)
    customer_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    product_name = models.TextField()
    quantity = models.PositiveIntegerField(default=1)
    address = models.TextField()
    status = models.CharField(
        max_length=20,
        default='received',
        choices=[
            ('received', 'Received'),
            ('confirmed', 'Confirmed'),
            ('dispatched', 'Dispatched'),
            ('delivered', 'Delivered'),
            ('cancelled', 'Cancelled'),
        ],
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"PF-{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.order_number} - {self.customer_name}"

    class Meta:
        ordering = ['-created_at']