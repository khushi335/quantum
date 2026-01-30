from django.shortcuts import render,redirect
from .models import Project,Blog
# from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseBadRequest
from urllib.parse import urlencode
from django.conf import settings
from django.core.mail import send_mail
from .models import PaymentLog

# Create your views here.
def index(request):
    projects = Project.objects.all()[:6]  # Show only 6 projects on index
    return render(request, 'main/index.html', {'projects': projects})

def about(request):
    projects = Project.objects.all()[:6]
    return render(request, 'main/about.html', {'projects': projects})

def services(request):
    return render(request, 'main/service.html')


def blog(request):
    blogs = Blog.objects.all()
    return render(request, 'main/blog.html', {'blogs': blogs})

def price(request):
    return render(request, 'main/price.html')

def testimonial(request):
    return render(request, 'main/testimonial.html')

def error_404(request, exception=None):
    return render(request, 'main/404.html')

def contact(request):
    return render(request, 'main/contact.html')

def projects(request):
    projects = Project.objects.all()
    return render(request, 'main/project.html', {'projects': projects})


def process_paypal(request):
    if request.method == 'POST':
        reason = request.POST.get('reason')
        amount = request.POST.get('amount')
        
        if not reason or not amount:
            return HttpResponseBadRequest("Missing payment details")
        
        paypal_url = settings.PAYPAL_URL
        business_email = settings.PAYPAL_PERSONAL_EMAIL

        params = {
            'cmd': '_xclick',
            'business': business_email,
            'item_name': reason,
            'amount': amount,
            'currency_code': 'USD',
            'return': request.build_absolute_uri('/payment-success/'),
            'cancel_return': request.build_absolute_uri('/payment-cancelled/'),
        }

        redirect_url = f"{paypal_url}?{urlencode(params)}"
        return redirect(redirect_url)
    return HttpResponseBadRequest("Invalid request method")

def payment_success(request):
    reason = request.GET.get('item_name', 'Unknown')
    amount = request.GET.get('amount', '0.00')

    # Save to DB
    PaymentLog.objects.create(
        transaction_reason=reason,
        amount=amount,
        status='success'
    )

    # Send email notification
    send_mail(
        subject='✅ Payment Received',
        message=f'Thank you! Payment of ${amount} for "{reason}" was successful.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.ADMIN_EMAIL],  # or the user if you collect their email
        fail_silently=True,
    )

    return render(request, 'mail/payment_success.html', {'reason': reason, 'amount': amount})


def payment_cancelled(request):
    reason = request.GET.get('item_name', 'Unknown')
    amount = request.GET.get('amount', '0.00')

    # Save to DB
    PaymentLog.objects.create(
        transaction_reason=reason,
        amount=amount,
        status='cancelled'
    )

    # Send cancellation email
    send_mail(
        subject='❌ Payment Cancelled',
        message=f'Payment of ${amount} for "{reason}" was cancelled.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.ADMIN_EMAIL],
        fail_silently=True,
    )

    return render(request, 'main/payment_cancelled.html', {'reason': reason})

# def pay_now(request):
#     return render(request, 'main/pay_now.html')

def pay_now(request):
    paypal_dict = {
        'business': settings.PAYPAL_PERSONAL_EMAIL,
        'amount': '10.00',  # Example amount
        'item_name': 'Premium Service Payment',
        'invoice': 'UNIQUE-INVOICE-ID-1234',
        'currency_code': 'USD',
        'notify_url': request.build_absolute_uri('/paypal-ipn/'),
        'return': request.build_absolute_uri('/payment-success/'),
        'cancel_return': request.build_absolute_uri('/payment-cancelled/'),
    }

    context = {
        'paypal_url': settings.PAYPAL_URL,  # live or sandbox
        'paypal_dict': paypal_dict,
    }
    return render(request, 'main/pay_now.html', context)