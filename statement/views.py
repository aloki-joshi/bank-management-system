from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Statement

from django.http import HttpResponse
from django.template.loader import render_to_string
from xhtml2pdf import pisa
from django.contrib.auth.decorators import login_required


@login_required
def statement_list(request):
    statements = Statement.objects.filter(
        user=request.user     # 🔥 THIS IS THE FIX
    ).select_related(
        "updated_by"
    ).order_by("-created_at")

    return render(request, "customer/my_statement.html", {
        "statements": statements
    })


@login_required
def download_statement(request):
    transactions = Statement.objects.filter(user=request.user).order_by('-created_at')

    html = render_to_string('statement_pdf.html', {
        'transactions': transactions,
        'user': request.user
    })

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="My_Statement.pdf"'

    pisa.CreatePDF(html, dest=response)
    return response
