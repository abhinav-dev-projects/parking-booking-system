import json
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Profile,Contact
from django.core.mail import send_mail
from django.contrib.auth.hashers import make_password


# Create your views here.

def home(request):
    return render(request, 'home.html')
def about(request):
    return render(request, 'about.html')
#def contact(request):
    #return render(request, 'contact.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone_number = request.POST.get('phone_number')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'A user with this email already exists.')
            return redirect('register')
        user = User.objects.create_user(
            username=username, 
            email=email,
            password=password
        )
        Profile.objects.create(user=user, phone_number=phone_number)
        login(request, user)

        messages.success(request, 'Registration successful. You are now logged in.')
        return redirect('login') 

    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect('admin_dashboard') 
            else:
                return redirect('customer_dashboard') 
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')


# Admin section
def admin_dashboard(request):
    if request.user.is_authenticated and request.user.is_superuser:
        return render(request, 'admin/dashboard.html')
    else:
        messages.error(request, 'You must be an admin to access this page.')
        return redirect('login') 

def parking_booking(request):
    return render(request, 'admin/Parking_Bookings.html')
def cancellation(request):
    return render(request, 'admin/Cancellations.html')
def view_user_data(request):
    return render(request, 'admin/View_User_Data.html')
def feedback(request):
    return render(request, 'admin/Feedback&Replies.html')
from django.shortcuts import render, redirect


from django.shortcuts import render, redirect
# from .forms import ContactForm 

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Debug prints
        print(f"Received: {name}, {email}, {message}")

        if name and email and message:
            # Save the contact message to the database
            Contact.objects.create(name=name, email=email, message=message)
            messages.success(request, "Your message has been sent!")
            return redirect('contact')
        else:
            messages.error(request, "Please fill out all fields.")

    return render(request, 'contact.html')
import random
from django.core.mail import send_mail
from django.conf import settings

def send_otp_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "No user with this email exists.")
            return redirect('password_reset')

        otp = str(random.randint(100000, 999999))
        request.session['reset_email'] = email
        request.session['reset_otp'] = otp

        try:
            send_mail(
                subject='Your OTP for Password Reset',
                message=f'Your OTP is {otp}',
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[email],
                fail_silently=False
            )
            messages.success(request, "OTP sent to your email.")
            return redirect('verify_otp')
        except Exception as e:
            messages.error(request, f"Failed to send email: {str(e)}")
            return redirect('password_reset')

    return render(request, 'password_reset.html')

def verify_otp_view(request):
    if request.method == 'POST':
        user_otp = request.POST.get('otp')
        session_otp = request.session.get('reset_otp')

        if user_otp == session_otp:
            return redirect('set_new_password')
        else:
            messages.error(request, 'Invalid OTP. Please try again.')

    return render(request, 'verify_otp.html')

def set_new_password_view(request):
    if request.method == 'POST':
        password = request.POST.get('new_password')  # ← Match your HTML
        confirm_password = request.POST.get('confirm_password')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('set_new_password')

        email = request.session.get('reset_email')
        try:
            user = User.objects.get(email=email)
            user.set_password(password)
            user.save()

            request.session.pop('reset_email', None)
            request.session.pop('reset_otp', None)

            return redirect('password_reset_success')
        except User.DoesNotExist:
            messages.error(request, "User not found.")

    return render(request, 'set_new_password.html')



#def password_reset_success_view(request):
    #return render(request, 'password_reset_success.html')


def password_reset_success_view(request):
    return render(request, 'password_reset_success.html')
def user_dashboard(request):
    return render(request, 'customer dashboard.html')
def booking(request):
    return render(request, 'parking/booking.html')
def faq(request):
    return render(request, 'faq.html')


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile

def update_profile(request):
    if request.method == 'POST':
        phone_number = request.POST.get('phone_number')
        address = request.POST.get('address')
        
        profile = request.user.profile
        profile.phone_number = phone_number
        profile.address = address
        profile.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    return redirect('profile')
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.utils import timezone
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from datetime import datetime, timedelta
from .models import ParkingLot, ParkingSpace, Booking, Profile, AdminSettings
from .forms import ParkingLotForm, ParkingSpaceForm, BookingForm, ProfileForm, AdminSettingsForm

def is_admin(user):
    return user.is_staff

# Customer Views
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from django.contrib import messages
from datetime import datetime, timedelta
from .models import ParkingLot, ParkingSpace, Booking, Profile
from .forms import BookingForm

@login_required
def customer_dashboard(request):
    # Get nearby parking lots (simplified - in real app you'd use geolocation)
    nearby_lots = ParkingLot.objects.all()[:5]
    upcoming_bookings = Booking.objects.filter(
        user=request.user,
        end_time__gte=timezone.now(),
        status='confirmed'
    ).order_by('start_time')[:3]
    
    context = {
        'nearby_lots': nearby_lots,
        'upcoming_bookings': upcoming_bookings
    }
    return render(request, 'parking/customer/dashboard.html', context)

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from datetime import datetime
from django.urls import reverse
from django.core.exceptions import ValidationError
from .models import ParkingSpace, Booking, ParkingLot

@login_required
def find_parking(request):
    parking_lots = ParkingLot.objects.all()
    return render(request, 'parking/customer/find_parking.html', {'parking_lots': parking_lots})

@login_required
def get_available_spaces(request):
    lot_id = request.GET.get('lot_id')
    start_time_str = request.GET.get('start_time')
    end_time_str = request.GET.get('end_time')

    try:
        if not (lot_id and start_time_str and end_time_str):
            return JsonResponse({'error': 'Missing required parameters'}, status=400)

        # Parse datetime strings (handles both with and without seconds)
        try:
            start_time = timezone.make_aware(datetime.strptime(start_time_str, '%Y-%m-%dT%H:%M:%S'))
        except ValueError:
            start_time = timezone.make_aware(datetime.strptime(start_time_str, '%Y-%m-%dT%H:%M'))
        
        try:
            end_time = timezone.make_aware(datetime.strptime(end_time_str, '%Y-%m-%dT%H:%M:%S'))
        except ValueError:
            end_time = timezone.make_aware(datetime.strptime(end_time_str, '%Y-%m-%dT%H:%M'))

        # Get available spaces
        spaces = ParkingSpace.objects.filter(lot_id=lot_id, status='available')
        available_spaces = []
        
        for space in spaces:
            # Check for overlapping bookings
            overlapping = Booking.objects.filter(
                space=space,
                start_time__lt=end_time,
                end_time__gt=start_time,
                status__in=['confirmed', 'pending']
            ).exists()

            if not overlapping:
                available_spaces.append({
                    'id': space.id,
                    'number': space.space_number,
                    'type': space.space_type,
                    'hourly_rate': str(space.hourly_rate),
                    'is_disabled': space.is_disabled,
                    'is_ev_charging': space.is_ev_charging,
                })

        return JsonResponse({'spaces': available_spaces})

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@login_required
def book_space(request):
    if request.method == 'POST':
        try:
            space_id = request.POST.get('space_id')
            start_time = request.POST.get('start_time')
            end_time = request.POST.get('end_time')

            if not all([space_id, start_time, end_time]):
                return JsonResponse({'success': False, 'error': 'Missing required fields'}, status=400)

            space = ParkingSpace.objects.get(id=space_id)
            
            # Handle both datetime formats
            try:
                start_time = timezone.make_aware(datetime.strptime(start_time, '%Y-%m-%dT%H:%M:%S'))
                end_time = timezone.make_aware(datetime.strptime(end_time, '%Y-%m-%dT%H:%M:%S'))
            except ValueError:
                start_time = timezone.make_aware(datetime.strptime(start_time, '%Y-%m-%dT%H:%M'))
                end_time = timezone.make_aware(datetime.strptime(end_time, '%Y-%m-%dT%H:%M'))

            duration = (end_time - start_time).total_seconds() / 3600
            total_price = float(space.hourly_rate) * duration
            
            booking = Booking.objects.create(
                user=request.user,
                space=space,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                total_price=total_price,
                status='pending'
            )

            space.status = 'reserved'
            space.save()

            return JsonResponse({
                'success': True,
                'booking_id': booking.id,
                'redirect_url': reverse('booking_confirmation', args=[booking.id])
            })

        except ParkingSpace.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Parking space not found'}, status=404)
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=400)

    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)

@login_required
def booking_confirmation(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    # Ensure duration is a float for template calculations
    if isinstance(booking.duration, int):
        booking.duration = float(booking.duration)
    
    return render(request, 'parking/customer/booking_confirmation.html', {'booking': booking})

from django.conf import settings
import razorpay
from django.views.decorators.csrf import csrf_exempt

# Initialize Razorpay client
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

@login_required
def confirm_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.status == 'pending':
        # Create Razorpay order
        amount = int(float(booking.total_price) * 100)  # Convert to paise
        currency = 'INR'
        
        razorpay_order = client.order.create({
            'amount': amount,
            'currency': currency,
            'payment_capture': '1'
        })
        
        # Store the Razorpay order ID in the booking
        booking.razorpay_order_id = razorpay_order['id']
        booking.save()
        
        context = {
            'booking': booking,
            'razorpay_key_id': settings.RAZORPAY_KEY_ID,
            'razorpay_order_id': razorpay_order['id'],
            'amount': amount,
            'currency': currency,
            'user': {
                'name': request.user.get_full_name(),
                'email': request.user.email,
            }
        }
        return render(request, 'parking/customer/payment.html', context)
    
    messages.error(request, 'Booking cannot be confirmed')
    return redirect('booking_confirmation', booking_id=booking.id)

@csrf_exempt
@csrf_exempt
def payment_handler(request):
    if request.method == "POST":
        try:
            # Get the payment details
            payment_id = request.POST.get('razorpay_payment_id', '')
            razorpay_order_id = request.POST.get('razorpay_order_id', '')
            signature = request.POST.get('razorpay_signature', '')
            
            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            }
            
            # Verify the payment signature
            client.utility.verify_payment_signature(params_dict)
            
            # Signature verification successful
            booking = Booking.objects.get(razorpay_order_id=razorpay_order_id)
            
            # Calculate tax and total amount
            base_amount = booking.amount  # assuming this is the base amount without tax
            tax = base_amount * 0.10
            total_amount = base_amount + tax

            # Update booking details
            booking.status = 'confirmed'
            booking.is_paid = True
            booking.payment_id = payment_id
            booking.total_amount = total_amount
            booking.save()
            
            # Update space status
            booking.space.status = 'reserved'
            booking.space.save()
            
            return JsonResponse({'success': True, 'redirect_url': reverse('booking_confirmation', args=[booking.id])})
                
        except Booking.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Booking not found'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.status in ['pending', 'confirmed'] and booking.start_time > timezone.now():
        booking.status = 'cancelled'
        booking.save()
        
        booking.space.status = 'available'
        booking.space.save()
        
        messages.success(request, 'Booking cancelled successfully.')
    else:
        messages.error(request, 'This booking cannot be cancelled.')
    
    return redirect('my_bookings')

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'parking/customer/my_bookings.html', {'bookings': bookings})

@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Handle profile update (simplified)
        profile.phone_number = request.POST.get('phone_number')
        profile.address = request.POST.get('address')
        profile.license_plate = request.POST.get('license_plate')
        profile.vehicle_type = request.POST.get('vehicle_type')
        profile.disabled_parking = 'disabled_parking' in request.POST
        profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    return render(request, 'parking/customer/profile.html', {'profile': profile})
# Admin Views
@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    total_lots = ParkingLot.objects.count()
    total_spaces = ParkingSpace.objects.count()
    total_bookings = Booking.objects.count()
    recent_bookings = Booking.objects.order_by('-created_at')[:5]
    
    context = {
        'total_lots': total_lots,
        'total_spaces': total_spaces,
        'total_bookings': total_bookings,
        'recent_bookings': recent_bookings,
    }
    return render(request, 'parking/admin/dashboard.html', context)

@login_required
@user_passes_test(is_admin)
def manage_parking_lots(request):
    parking_lots = ParkingLot.objects.all()
    context = {'parking_lots': parking_lots}
    return render(request, 'parking/admin/parking_lots.html', context)

@login_required
@user_passes_test(is_admin)
def add_parking_lot(request):
    if request.method == 'POST':
        form = ParkingLotForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Parking lot added successfully!")
            return redirect('manage_parking_lots')
    else:
        form = ParkingLotForm()
    
    context = {'form': form}
    return render(request, 'parking/admin/add_parking_lot.html', context)

@login_required
@user_passes_test(is_admin)
def edit_parking_lot(request, lot_id):
    lot = get_object_or_404(ParkingLot, id=lot_id)
    
    if request.method == 'POST':
        form = ParkingLotForm(request.POST, request.FILES, instance=lot)
        if form.is_valid():
            form.save()
            messages.success(request, "Parking lot updated successfully!")
            return redirect('manage_parking_lots')
    else:
        form = ParkingLotForm(instance=lot)
    
    context = {'form': form, 'lot': lot}
    return render(request, 'parking/admin/edit_parking_lot.html', context)

@login_required
@user_passes_test(is_admin)
def manage_spaces(request, lot_id):
    lot = get_object_or_404(ParkingLot, id=lot_id)
    spaces = ParkingSpace.objects.filter(lot=lot)
    
    context = {'lot': lot, 'spaces': spaces}
    return render(request, 'parking/admin/spaces.html', context)

@login_required
@user_passes_test(is_admin)
def add_space(request, lot_id):
    lot = get_object_or_404(ParkingLot, id=lot_id)
    
    if request.method == 'POST':
        form = ParkingSpaceForm(request.POST)
        if form.is_valid():
            space = form.save(commit=False)
            space.lot = lot
            space.save()
            messages.success(request, "Parking space added successfully!")
            return redirect('manage_spaces', lot_id=lot.id)
    else:
        form = ParkingSpaceForm()
    
    context = {'form': form, 'lot': lot}
    return render(request, 'parking/admin/add_space.html', context)

@login_required
@user_passes_test(is_admin)
def edit_space(request, space_id):
    space = get_object_or_404(ParkingSpace, id=space_id)
    
    if request.method == 'POST':
        form = ParkingSpaceForm(request.POST, instance=space)
        if form.is_valid():
            form.save()
            messages.success(request, "Parking space updated successfully!")
            return redirect('manage_spaces', lot_id=space.lot.id)
    else:
        form = ParkingSpaceForm(instance=space)
    
    context = {'form': form, 'space': space}
    return render(request, 'parking/admin/edit_space.html', context)

@login_required
@user_passes_test(is_admin)
def admin_settings(request):
    settings = AdminSettings.objects.first()
    if not settings:
        settings = AdminSettings.objects.create()
    
    if request.method == 'POST':
        form = AdminSettingsForm(request.POST, instance=settings)
        if form.is_valid():
            form.save()
            messages.success(request, "Settings updated successfully!")
            return redirect('admin_dashboard')
    else:
        form = AdminSettingsForm(instance=settings)
    
    context = {'form': form}
    return render(request, 'parking/admin/settings.html', context)

@login_required
@user_passes_test(is_admin)
def toggle_space_status(request, space_id):
    space = get_object_or_404(ParkingSpace, id=space_id)
    
    if space.status == 'available':
        space.status = 'maintenance'
    else:
        space.status = 'available'
    
    space.save()
    return JsonResponse({'status': space.status})


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from django.contrib import messages
from .models import FAQCategory, FAQItem, SupportMessage, SupportResponse

# User FAQ view remains the same
def faq_view(request):
    categories = FAQCategory.objects.prefetch_related('items').all()
    user_messages = []
    
    # if request.user.is_authenticated:
    user_messages = SupportMessage.objects.filter(
            user=request.user
        ).prefetch_related('responses').order_by('-created_at')
    
    return render(request, 'faq.html', {
        'categories': categories,
        'user_messages': user_messages
    })

@login_required
def submit_support_message(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        message_text = request.POST.get('message')
        
        if subject and message_text:
            support_message = SupportMessage.objects.create(
                user=request.user,
                subject=subject,
                message=message_text
            )
            return JsonResponse({'success': True})
    
    return JsonResponse({'success': False}, status=400)

# Custom admin dashboard views
def is_admin(user):
    return user.is_authenticated and user.is_staff

@user_passes_test(is_admin)
@login_required
def support_dashboard(request):
    status_filter = request.GET.get('status', 'open')
    support_messages = SupportMessage.objects.filter(status=status_filter).order_by('-created_at')
    total_open = SupportMessage.objects.filter(status='open').count()
    total_in_progress = SupportMessage.objects.filter(status='in_progress').count()
    total_resolved = SupportMessage.objects.filter(status='resolved').count()
    
    return render(request, 'parking/admin/support_dashboard.html', {
        'support_messages': support_messages,
        'status_filter': status_filter,
        'status_choices': SupportMessage.STATUS_CHOICES,
        'total_open': total_open,
        'total_in_progress': total_in_progress,
        'total_resolved': total_resolved,
    })

@user_passes_test(is_admin)
@login_required
def support_detail(request, message_id):
    support_message = get_object_or_404(SupportMessage, id=message_id)
    
    if request.method == 'POST':
        response_text = request.POST.get('response')
        status = request.POST.get('status')
        
        if response_text:
            SupportResponse.objects.create(
                message=support_message,
                admin=request.user,
                message_text=response_text
            )
            messages.success(request, 'Response sent successfully.')
        
        if status and status != support_message.status:
            support_message.status = status
            support_message.save()
            messages.success(request, 'Status updated successfully.')
        
        return redirect('support_detail', message_id=message_id)
    
    return render(request, 'parking/admin/support_detail.html', {
        'support_message': support_message
    })

# Custom admin dashboard views
def is_admin(user):
    return user.is_authenticated and user.is_staff

@user_passes_test(is_admin)
@login_required
def support_dashboard(request):
    status_filter = request.GET.get('status', 'open')
    support_messages = SupportMessage.objects.filter(status=status_filter).order_by('-created_at')
    total_open = SupportMessage.objects.filter(status='open').count()
    total_in_progress = SupportMessage.objects.filter(status='in_progress').count()
    total_resolved = SupportMessage.objects.filter(status='resolved').count()
    
    return render(request, 'parking/admin/support_dashboard.html', {
        'support_messages': support_messages,
        'status_filter': status_filter,
        'status_choices': SupportMessage.STATUS_CHOICES,
        'total_open': total_open,
        'total_in_progress': total_in_progress,
        'total_resolved': total_resolved,
    })

@user_passes_test(is_admin)
@login_required
def support_detail(request, message_id):
    support_message = get_object_or_404(SupportMessage, id=message_id)
    
    if request.method == 'POST':
        response_text = request.POST.get('response')
        status = request.POST.get('status')
        
        if response_text:
            SupportResponse.objects.create(
                message=support_message,
                admin=request.user,
                message_text=response_text
            )
            messages.success(request, 'Response sent successfully.')
        
        if status and status != support_message.status:
            support_message.status = status
            support_message.save()
            messages.success(request, 'Status updated successfully.')
        
        return redirect('support_detail', message_id=message_id)
    
    return render(request, 'parking/admin/support_detail.html', {
        'support_message': support_message
    })


from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def cancel_booking_admin(request, booking_id):
    if request.method == 'POST':
        try:
            booking = Booking.objects.get(id=booking_id)
            if booking.status == 'confirmed':
                reason = request.POST.get('reason', 'No reason provided')
                booking.status = 'cancelled'
                booking.save()
                
                try:
                    send_mail(
                        'Your Parking Booking Has Been Cancelled',
                        f'Your booking #{booking_id} at {booking.space.lot.name} has been cancelled by admin.\n\nReason: {reason}',
                        'admin@parkeasy.com',
                        [booking.user.email],
                        fail_silently=True,
                    )
                except Exception as e:
                    print(f"Failed to send email: {e}")
                
                messages.success(request, f'Booking #{booking_id} has been cancelled.')
            else:
                messages.error(request, f'Booking #{booking_id} cannot be cancelled as it is not confirmed.')
        except Booking.DoesNotExist:
            messages.error(request, f'Booking #{booking_id} not found.')
    
    return redirect('admin_dashboard')