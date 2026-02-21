from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import PartnerCreationForm
from accounts.models import User, Partner, Customer
from django.db.models import Count
from django.utils import timezone

def role_required(roles):
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated or request.user.role not in roles:
                return HttpResponseForbidden("You do not have permission to access this page.")
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator

@login_required
@role_required(['admin'])
def admin_dashboard(request):
    customers = Customer.objects.select_related('user', 'partner__user').all()
    partners = Partner.objects.select_related('user').annotate(customer_count=Count('referred_customers'))
    
    # Filtering
    partner_id = request.GET.get('partner')
    ref_code = request.GET.get('ref_code')
    
    if partner_id:
        customers = customers.filter(partner_id=partner_id)
    if ref_code:
        customers = customers.filter(referred_by__icontains=ref_code)
        
    stats = {
        'total_customers': Customer.objects.count(),
        'total_partners': Partner.objects.count(),
        'with_referrals': Customer.objects.exclude(partner__isnull=True).count(),
        'without_referrals': Customer.objects.filter(partner__isnull=True).count(),
    }
    
    # Mark selected partner for template
    for p in partners:
        p.is_selected = str(p.id) == partner_id

    return render(request, 'crm/admin_dashboard.html', {
        'customers': customers,
        'partners': partners,
        'stats': stats,
        'selected_partner': partner_id,
        'ref_code': ref_code
    })

@login_required
@role_required(['partner'])
def partner_dashboard(request):
    try:
        partner = request.user.partner_profile
    except Partner.DoesNotExist:
        return HttpResponseForbidden("Partner profile not found.")
        
    customers = partner.referred_customers.select_related('user').all()
    
    # Stats
    now = timezone.now()
    month_signups = customers.filter(created_at__year=now.year, created_at__month=now.month).count()
    
    return render(request, 'crm/partner_dashboard.html', {
        'partner': partner,
        'customers': customers,
        'total_referred': customers.count(),
        'month_signups': month_signups
    })

@login_required
@role_required(['admin'])
def add_partner(request):
    if request.method == 'POST':
        form = PartnerCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('crm_admin_dashboard')
    else:
        form = PartnerCreationForm()
    
    return render(request, 'crm/add_partner.html', {'form': form})
