# from django import forms
# from .models import Contact

# class ContactForm(forms.ModelForm):
#     class Meta:
#         model = Contact
#         fields = ['name', 'email', 'message']

# # forms.py
# from django import forms
# from .models import Profile

# class ProfileForm(forms.ModelForm):
#     class Meta:
#         model = Profile
#         fields = ['phone_number', 'address']

#     def __init__(self, *args, **kwargs):
#         super(ProfileForm, self).__init__(*args, **kwargs)
#         # Add placeholders and classes for better styling
#         self.fields['phone_number'].widget.attrs.update({'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-secondary'})
#         self.fields['address'].widget.attrs.update({'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-secondary'})



# from django import forms
# from .models import Contact

# class ContactForm(forms.ModelForm):
#     class Meta:
#         model = Contact
#         fields = ['name', 'email', 'message']

# # forms.py
# from django import forms
# from .models import Profile

# class ProfileForm(forms.ModelForm):
#     class Meta:
#         model = Profile
#         fields = ['phone_number', 'address']

#     def __init__(self, *args, **kwargs):
#         super(ProfileForm, self).__init__(*args, **kwargs)
#         # Add placeholders and classes for better styling
#         self.fields['phone_number'].widget.attrs.update({'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-secondary'})
#         self.fields['address'].widget.attrs.update({'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-secondary'})




from django import forms
from .models import ParkingLot, ParkingSpace, Booking, Profile, AdminSettings
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Booking, Profile
from django.utils import timezone
from datetime import timedelta

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class ParkingLotForm(forms.ModelForm):
    class Meta:
        model = ParkingLot
        fields = '__all__'
        widgets = {
            'opening_time': forms.TimeInput(attrs={'type': 'time'}),
            'closing_time': forms.TimeInput(attrs={'type': 'time'}),
            'description': forms.Textarea(attrs={'rows': 3}),
        }

class ParkingSpaceForm(forms.ModelForm):
    class Meta:
        model = ParkingSpace
        fields = '__all__'
        exclude = ['lot']
        widgets = {
            'hourly_rate': forms.NumberInput(attrs={'step': '0.01'}),
        }

from django import forms
from .models import Booking, Profile
from django.utils import timezone
from datetime import timedelta

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['space', 'start_time', 'end_time']
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        space = cleaned_data.get('space')
        
        if start_time and end_time:
            if start_time >= end_time:
                raise forms.ValidationError("End time must be after start time")
            
            if start_time < timezone.now() + timedelta(minutes=15):
                raise forms.ValidationError("Booking must be made at least 15 minutes in advance")
            
            if space:
                # Check for overlapping bookings
                overlapping = Booking.objects.filter(
                    space=space,
                    start_time__lt=end_time,
                    end_time__gt=start_time,
                    status='confirmed'
                ).exists()
                
                if overlapping:
                    raise forms.ValidationError("This space is already booked for the selected time")
        
        return cleaned_data

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone_number', 'address', 'license_plate', 'vehicle_type', 'disabled_parking']

class AdminSettingsForm(forms.ModelForm):
    class Meta:
        model = AdminSettings
        fields = '__all__'