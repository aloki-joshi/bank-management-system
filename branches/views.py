from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.models import Profile
from .models import Branch, ManagerMessage
from .forms import BalanceUpdateForm
from decimal import Decimal
from accounts.models import Account
from statement.models import Statement

@login_required
def branch_redirect(request):
    profile = Profile.objects.get(user=request.user)

    if profile.role == 'admin':
        return redirect('admin_dash')

    elif profile.role == 'manager':
        return redirect('manager_dash')

    elif profile.role == 'customer':
        return redirect('customer_dashboard')

    return redirect('home')


@login_required
def admin_dash(request):
    # counts
    total_managers = Profile.objects.filter(role='manager').count()
    total_customers = Account.objects.count()  # Total accounts, not just profiles
    total_branches = Branch.objects.count()

    # lists
    accounts = Account.objects.select_related('user', 'branch').all().order_by('user__username')

    managers = Profile.objects.filter(role='manager').select_related('branch')
    branches = Branch.objects.all()

    context = {
        'total_managers': total_managers,
        'total_customers': total_customers,
        'total_branches': total_branches,

        'accounts': accounts,   # ✅ list of all accounts
        'managers': managers,
        'branches': branches,
    }

    return render(request, 'admin/admin_dashboard.html', context)




@login_required
def manager_dash(request):
    profile = Profile.objects.get(user=request.user)
    manager_branch = profile.branch

    customers = Profile.objects.filter(
    branch=manager_branch,
    role='customer',
    is_disabled=False   # 🔥
)


    context = {
        'manager_branch': manager_branch,
        'customers': customers,
    }
    return render(request, 'manager/manager_dashboard.html', context)


@login_required
def edit_balance(request, profile_id):
    manager_profile = Profile.objects.get(user=request.user)

    customer = Profile.objects.filter(
        id=profile_id,
        role="customer",
        branch=manager_profile.branch
    ).first()

    if not customer:
        return redirect("manager_dash")

    if request.method == "POST":
        transaction_type = request.POST.get("transaction_type")
        amount_str = request.POST.get("amount")

        if not amount_str:
            return redirect("manager_dash")

        amount = Decimal(amount_str)

        if transaction_type == "credit":
            customer.balance += amount
        elif transaction_type == "debit":
            customer.balance -= amount

        customer.save()

        Statement.objects.create(
            user=customer.user,
            transaction_type=transaction_type,
            amount=amount,
            updated_by=request.user
        )

        return redirect("manager_dash")

    return render(request, "manager/edit_balance.html", {
        "customer": customer
    })


@login_required
def send_message_to_manager(request):
    customer = request.user
    branch = getattr(customer, "profile").branch
    manager = branch.manager

    if request.method == "POST":
        message_text = request.POST.get("message")

        ManagerMessage.objects.create(
            customer=customer,
            manager=manager,
            branch=branch,
            message=message_text,
        )

        return redirect("customer_dashboard")

    context = {
        "customer": customer,
        "manager": manager,
        "branch": branch,
    }
    return render(request, "customer/send_message_form.html", context)


@login_required
def reply_to_customer(request, user_id):
    message = ManagerMessage.objects.filter(
        customer_id=user_id,
        manager=request.user
    ).last()

    if request.method == "POST":
        message.reply = request.POST.get("reply")
        message.save()
        return redirect("manager_dash")

    return render(request, "manager/reply_form.html", {
        "message": message
    })
