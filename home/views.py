from django.shortcuts import redirect, render
from django.contrib import messages
from django.contrib.auth import authenticate, login, get_user_model, logout
from django.http import JsonResponse
from .models import PasswordResetOTP
from .utils import generate_otp, send_email_reset_otp
# from django.contrib.auth.hashers import make_password
from .models import User

User = get_user_model()


# Home page
def home_view(request):
    return render(request, 'home/index.html')


# Render registration page
def register_view(request):
    return render(request, 'home/register.html')


# Render login page
def login_view(request):
    return render(request, 'home/login.html')


# # Handle registration POST
# from django.shortcuts import render, redirect
# from django.contrib import messages
# from .models import Organization


from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from datetime import datetime
from .models import User

def register(request):
    if request.method == "POST":

        password = request.POST.get("password")
        confirm_password = request.POST.get("confirmPassword")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, "home/register.html")

        try:
            User.objects.create_user(
                username=request.POST.get("User_id"),
                email=request.POST.get("email"),
                password=password,
                account_type=request.POST.get("account_type"),
                organization_name=request.POST.get("Organization_name"),
                organization_address=request.POST.get("Organization_Address"),
                license_number=request.POST.get("License_Number"),
                owner_name=request.POST.get("Owner_name"),
                owner_aadhaar=request.POST.get("Owner_Aadhaar_No"),
                phone=request.POST.get("Phone"),
                personal_address=request.POST.get("Personal_Address"),
            )

            messages.success(request, "Registration Successful!")
            return redirect("login")

        except Exception as e:
            messages.error(request, "User ID already exists.")
            return render(request, "home/register.html")

    return render(request, "home/register.html")


    if request.method == "POST":

        password = request.POST.get("password")
        confirm_password = request.POST.get("confirmPassword")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, "home/register.html")

        try:
            User.objects.create_user(
                User.objects.create_user(
                username=request.POST.get("User_id"),
                email=request.POST.get("email"),
                password=password,
                account_type=request.POST.get("account_type"),
                organization_name=request.POST.get("Organization_name"),
                organization_address=request.POST.get("Organization_Address"),
                license_number=request.POST.get("License_Number"),
                owner_name=request.POST.get("Owner_name"),
                owner_aadhaar=request.POST.get("Owner_Aadhaar_No"),
                phone=request.POST.get("Phone"),
                personal_address=request.POST.get("Personal_Address"),
            )

        )

            messages.success(request, "Registration Successful!")
            return redirect("login")

        except Exception as e:
            messages.error(request, "User ID already exists.")
            return render(request, "home/register.html")

    return render(request, "home/register.html")


# Handle login POST
def login_user(request):

    if request.method == "POST":

        user_name = request.POST.get("user_name")
        password = request.POST.get("password")

        user = authenticate(request, username=user_name, password=password)

        if user is not None:
            login(request, user)

            if user.account_type == 'Wholesaler':
                return redirect('wholesaler_dashboard')

            elif user.account_type == 'Retailer':
                return redirect('retailer_dashboard')

            else:
                return redirect('home')

        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, "home/login.html")  # ✅ fixed path


def logout_page(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('/')

def request_password_reset_otp(request):
    email = request.POST.get('email')

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return JsonResponse({"error": "User not found"}, status=404)
    
    otp = generate_otp()

    PasswordResetOTP.objects.create(
        user=user,
        otp=otp
    )

    send_email_reset_otp(otp, user)

    return JsonResponse({"message": "OTP sent successfully"})


def forgot_password_view(request):
    if request.method == "POST":
        email = request.POST.get('email')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "User not found.")
            return redirect('forgot_password')
        
        otp = generate_otp()

        PasswordResetOTP.objects.create(
            user=user,
            otp=otp
        )

        send_email_reset_otp(otp, email)
        messages.success(request, "OTP sent successfully.")
        request.session['get_email'] = email
        return redirect('/verify_otp/')
    return render(request, 'home/forgot_password.html')


def verify_otp_and_reset_password(request):
    if request.method != "POST":
        return render(request, 'home/verify_otp.html')
    
    email = request.session.get('get_email')
    otp = request.POST.get('otp')
    new_password = request.POST.get('new_password')
    confirm_password = request.POST.get('confirm_password')

    if new_password != confirm_password:
        messages.error(request, "Passwords do not match.")
        return redirect('verify_otp')
    
    # print(email)

    if not email:
        messages.error(request, "Session expired. Please try again.")
        return redirect('forgot_password')
    
    try:
        user = User.objects.get(email=email)
        
        otp_obj = PasswordResetOTP.objects.filter(
            user=user,
            otp=otp,
            is_used=False
        ).latest('created_at')

    except User.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('forgot_password')
    
    except PasswordResetOTP.DoesNotExist:
        messages.error(request, 'Invalid OTP.')
        return redirect('verify_otp')
    
    if otp_obj.is_expired():
        messages.error(request, "OTP expired. Please generate a new OTP.")
        return redirect('forgot_password')
    
    user.password = make_password(new_password)
    user.save()

    otp_obj.is_used = True
    otp_obj.save()

    del request.session['get_email']
    messages.success(request, "Password reset successfully. Please login.")

    return redirect('login')
