from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, logout
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .forms import RegisterForm, LoginForm,ProfilePicForm,ProfileForm,ProfilePicForm
from .models import Profile, Account
from branches.models import ManagerMessage,Branch
from accounts.utils import generate_account_number
from django.views.decorators.http import require_POST
#from django.shortcuts import get_object_or_404 
from django.contrib.auth.models import User
from branches.models import Branch
import random



def home(request):
    role = None

    if request.user.is_authenticated:
        profile = Profile.objects.filter(user=request.user).first()
        if profile:
            role = profile.role

    return render(request, "home.html", {"role": role})




def register(request):
    branches = Branch.objects.all()

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        branch_id = request.POST.get('branch')

        if not branch_id:
            form.add_error(None, "Please select a branch")

        elif form.is_valid():
            branch = Branch.objects.get(id=branch_id)

            with transaction.atomic():

                # ✅ user handled ONLY by form
                user = form.save()

                # ❌ same branch duplicate block
                if Account.objects.filter(user=user, branch=branch).exists():
                    form.add_error(
                        None,
                        "You already have an account in this branch"
                    )
                else:
                    # ✅ new branch → new account
                    Account.objects.create(
                        user=user,
                        branch=branch,
                        account_number=generate_account_number(branch.name),
                        balance=0
                    )
                    return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {
        'form': form,
        'branches': branches
    })



# ================= LOGIN =================
def login(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()

            # 🔥 disabled user check
            if not user.is_active:
                return render(request, 'login.html', {
                    'form': form,
                    'error': 'Your account has been disabled by manager'
                })

            auth_login(request, user)
            return redirect('branch_redirect')

        # ❗ form invalid case
        return render(request, 'login.html', {'form': form})

    # 🔥 GET request (THIS WAS MISSING)
    form = LoginForm()
    return render(request, 'login.html', {'form': form})





@login_required
def customer_dash(request):
    profile = Profile.objects.get(user=request.user)

    # 🔹 Sab accounts fetch karo
    accounts = Account.objects.filter(user=request.user)

    # 🔹 Purana template compatible
    account = accounts.first() if accounts.exists() else None
    customer_branch = account.branch if account else None

    # 🔹 Messages
    messages = ManagerMessage.objects.filter(
        customer=request.user
    ).order_by('-created_at')

    return render(request, 'customer/customer_dashboard.html', {
        'profile': profile,
        'accounts': accounts,            # ✅ sab accounts list
        'account': account,              # ✅ old single account compatible
        'customer_branch': customer_branch,
        'messages': messages,
    })




# ================= PROFILE EDIT =================
@login_required
def profile_edit(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('customer_dashboard')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'accounts/profile_edit.html', {'form': form})


# ================= LOGOUT =================
@login_required
def logout_page(request):
    logout(request)
    return redirect('home')


# ================= DASHBOARD =================
@login_required
def dashboard(request):
    account = Account.objects.get(user=request.user)
    return render(request, 'dashboard.html', {'account': account})

@login_required
def edit_profile_pic(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfilePicForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('customer_dashboard')
    else:
        form = ProfilePicForm(instance=profile)

    return render(request, 'accounts/edit_profile_pic.html', {'form': form})


@login_required
def request_disable_account(request):
    profile = request.user.profile

    if profile.disable_request:
        return JsonResponse({"status": "already_requested"})

    profile.disable_request = True
    profile.save()

    return JsonResponse({"status": "success"})

@require_POST
@login_required
def approve_disable_customer(request, profile_id):
    try:
        profile = Profile.objects.get(id=profile_id, role="customer")
        user = profile.user

        # 🔥 disable everywhere
        profile.is_disabled = True
        profile.disable_request = False
        profile.save()

        user.is_active = False
        user.save()

        return JsonResponse({"status": "disabled"})

    except Profile.DoesNotExist:
        return JsonResponse({"status": "error"})
