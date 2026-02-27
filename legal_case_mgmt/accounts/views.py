from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib import messages
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from .forms import LoginForm, UserRegistrationForm, UserProfileForm
from .models import User


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get('next', 'dashboard'))
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def profile_view(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)
    return render(request, 'accounts/profile.html', {'form': form})


@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password changed successfully!')
            return redirect('profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PasswordChangeForm(request.user)

    for field in form.fields.values():
        field.widget.attrs['class'] = 'form-control'

    return render(request, 'accounts/change_password.html', {'form': form})


@login_required
def user_list(request):
    if request.user.role != 'admin':
        messages.error(request, 'Access denied.')
        return redirect('dashboard')
    users = User.objects.all().order_by('role', 'username')
    return render(request, 'accounts/user_list.html', {'users': users})


@login_required
def register_user(request):
    if request.user.role != 'admin':
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    form = UserRegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()

        # Send welcome email if user provided an email address
        if user.email:
            try:
                raw_password = form.cleaned_data.get('password1')
                send_welcome_email(user, raw_password)
                messages.success(request, f'Account created and welcome email sent to {user.email}.')
            except Exception as e:
                messages.warning(request, f'Account created but email could not be sent: {str(e)}')
        else:
            messages.success(request, 'User registered successfully. No email provided, so no notification was sent.')

        return redirect('user_list')

    return render(request, 'accounts/register.html', {'form': form})


def send_welcome_email(user, raw_password):
    """Send welcome email with login credentials to newly created user."""
    subject = 'Welcome to LegalDesk — Your Account Details'
    message = render_to_string('accounts/email/welcome_email.txt', {
        'user': user,
        'username': user.username,
        'password': raw_password,
        'role': user.get_role_display(),
        'login_url': 'http://127.0.0.1:8000/accounts/login/',
    })
    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )