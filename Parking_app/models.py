

from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.CharField(max_length=254, blank=True, null=True)

    def __str__(self):
        return f'{self.user.email} Profile'




class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator

class ParkingLot(models.Model):
    SPACE_TYPES = (
        ('regular', 'Regular'),
        ('compact', 'Compact'),
        ('oversized', 'Oversized'),
        ('disabled', 'Disabled'),
        ('ev', 'EV Charging'),
    )
    
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    total_spaces = models.PositiveIntegerField()
    available_spaces = models.PositiveIntegerField()
    hourly_rate = models.DecimalField(max_digits=5, decimal_places=2)
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    is_24_7 = models.BooleanField(default=False)
    has_security = models.BooleanField(default=False)
    is_covered = models.BooleanField(default=False)
    has_ev_charging = models.BooleanField(default=False)
    image = models.ImageField(upload_to='parking_lots/', null=True, blank=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class ParkingSpace(models.Model):
    SPACE_STATUS = (
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('reserved', 'Reserved'),
        ('maintenance', 'Maintenance'),
    )
    
    lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='spaces')
    space_number = models.CharField(max_length=10)
    space_type = models.CharField(max_length=20, choices=ParkingLot.SPACE_TYPES, default='regular')
    status = models.CharField(max_length=20, choices=SPACE_STATUS, default='available')
    hourly_rate = models.DecimalField(max_digits=5, decimal_places=2)
    is_disabled = models.BooleanField(default=False)
    is_ev_charging = models.BooleanField(default=False)
    
    
    class Meta:
        unique_together = ('lot', 'space_number')
    
    def __str__(self):
        return f"{self.lot.name} - {self.space_number}"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    space = models.ForeignKey(ParkingSpace, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    duration = models.DecimalField(max_digits=5, decimal_places=2)  # Changed to DecimalField
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=(
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ))
    created_at = models.DateTimeField(auto_now_add=True)
    cancellation_reason = models.TextField(blank=True, null=True)
    
    


    def __str__(self):
        return f"Booking #{self.id}"

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.CharField(max_length=254, blank=True, null=True)
    license_plate = models.CharField(max_length=20, blank=True, null=True)
    vehicle_type = models.CharField(max_length=50, blank=True, null=True, choices=(
        ('compact', 'Compact'),
        ('sedan', 'Sedan'),
        ('suv', 'SUV'),
        ('truck', 'Truck'),
        ('motorcycle', 'Motorcycle'),
    ))
    disabled_parking = models.BooleanField(default=False)
    
    def __str__(self):
        return f'{self.user.email} Profile'

class AdminSettings(models.Model):
    maintenance_mode = models.BooleanField(default=False)
    booking_buffer_minutes = models.PositiveIntegerField(default=15)
    max_booking_hours = models.PositiveIntegerField(default=24)
    cancellation_window_hours = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return "Admin Settings"
    
    class Meta:
        verbose_name_plural = "Admin Settings" 

















from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

class FAQCategory(models.Model):
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "FAQ Category"
        verbose_name_plural = "FAQ Categories"
        ordering = ['order']
    
    def __str__(self):
        return self.name

class FAQItem(models.Model):
    category = models.ForeignKey(FAQCategory, on_delete=models.CASCADE, related_name='items')
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category__order', 'order']
        verbose_name = "FAQ Item"
        verbose_name_plural = "FAQ Items"
    
    def __str__(self):
        return self.question

class SupportMessage(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='support_messages')
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Support Ticket #{self.id} - {self.subject}"

class SupportResponse(models.Model):
    message = models.ForeignKey(SupportMessage, on_delete=models.CASCADE, related_name='responses')
    admin = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    message_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"Response to Ticket #{self.message.id}"