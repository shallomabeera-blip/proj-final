
from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth import authenticate,login
from .forms import *
from django.db.models import Sum, Count, F
from .models import *
# Create your views here.
def home(request):
    return render(request, 'home.html')
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")  # after login, go to dashboard
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "login.html")
def stock_list_view(request):
    stock_items = Stock.objects.select_related('supplier', 'item_type').all().order_by('item_type__name')
    return render(request, 'stock_list.html', {'stock': stock_items})

def stock_detail_view(request, pk):
    item = get_object_or_404(Stock.objects.select_related('supplier', 'item_type'), pk=pk)
    return render(request, 'stock_detail.html', {'item': item})

def stock_add_view(request):
    if request.method == 'POST':
        form = StockForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('stock_list')
    else:
        form = StockForm()
    return render(request, 'stock_form.html', {'form': form})

def stock_edit_view(request, pk):
    item = get_object_or_404(Stock, pk=pk)
    if request.method == 'POST':
        form = StockForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('stock_list')
    else:
        form = StockForm(instance=item)
    return render(request, 'stock_form.html', {'form': form})

def stock_delete_view(request, pk):
    item = get_object_or_404(Stock, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('stock_list')
    return render(request, 'stock_delete.html', {'item': item})

def stock_report_view(request):
    total_items = Stock.objects.count()
    low_stock_count = Stock.objects.filter(quantity__lte=F('reorder_level')).count()
    total_value = Stock.objects.aggregate(total=Sum(F('quantity') * F('selling_price')))['total'] or 0

    context = {
        'total_items': total_items,
        'low_stock_count': low_stock_count,
        'total_value': total_value,
    }
    return render(request, 'stock_report.html', context)

# List all suppliers
def supplier_list_view(request):
    suppliers = Supplier.objects.all().order_by('name')
    return render(request, 'supplier_list.html', {'suppliers': suppliers})

# Show details of a single supplier
def supplier_detail_view(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    return render(request, 'supplier_detail.html', {'supplier': supplier})

# Add new supplier
def supplier_add_view(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('supplier_list')
    else:
        form = SupplierForm()
    return render(request, 'supplier_form.html', {'form': form})

# Edit existing supplier
def supplier_edit_view(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            return redirect('supplier_list')
    else:
        form = SupplierForm(instance=supplier)
    return render(request, 'supplier_form.html', {'form': form})

# Delete supplier (confirmation page)
def supplier_delete_view(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        supplier.delete()
        return redirect('supplier_list')
    return render(request, 'supplier_delete.html', {'supplier': supplier})

def dashboard_view(request):
    return render(request, 'dashboard.html')

# 1. List all sales
def sales_list(request):
    sales = Sale.objects.all().order_by('-date_sold')
    return render(request, 'sales_list.html', {'sales': sales})

# 2. Record a new sale
def sale_add(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            sale = form.save(commit=False)

            # Stock validation
            if sale.quantity > sale.item.quantity:
                form.add_error('quantity', 'Not enough stock available.')
                return render(request, 'sales_form.html', {'form': form})

            # Business logic
            sale.total_price = sale.item.selling_price * sale.quantity
            sale.profit = (sale.item.selling_price - sale.item.unit_cost) * sale.quantity
            sale.delivery_fee = 0 if sale.total_price >= 500000 and sale.distance <= 10 else 30000

            # Update stock
            sale.item.quantity = F('quantity') - sale.quantity
            sale.item.save()
            sale.save()

            # Redirect to receipt view
            return redirect('sales_receipt', pk=sale.pk)
    else:
        form = SaleForm()
    return render(request, 'sales_form.html', {'form': form})
# 3. View sale details
def sale_detail(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    return render(request, 'sales_detail.html', {'sale': sale})

# 4. Edit a sale
def sale_edit(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    if request.method == 'POST':
        form = SaleForm(request.POST, instance=sale)
        if form.is_valid():
            sale = form.save(commit=False)

            # Recalculate totals
            sale.total_price = sale.item.selling_price * sale.quantity
            sale.profit = (sale.item.selling_price - sale.item.unit_cost) * sale.quantity

            if sale.total_price >= 500000 and sale.distance <= 10:
                sale.delivery_fee = 0
            else:
                sale.delivery_fee = 30000

            sale.save()
            return redirect('sales_list')
    else:
        form = SaleForm(instance=sale)
    return render(request, 'sales_form.html', {'form': form})

# 5. Delete a sale
def sale_delete(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    if request.method == 'POST':
        sale.delete()
        return redirect('sales_list')
    return render(request, 'confirm_delete.html', {'sale': sale})

# 6. Print receipt
def sales_receipt(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    return render(request, 'sales_receipt.html', {'sale': sale})

def members_list(request):
    members = Member.objects.all()
    return render(request, 'members_list.html', {'members': members})

def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)
    return render(request, 'member_detail.html', {'member': member})

def register_member(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('members_list')
    else:
        form = MemberForm()
    return render(request, 'member_form.html', {'form': form})

def record_deposit(request):
    if request.method == 'POST':
        form = DepositForm(request.POST)
        if form.is_valid():
            deposit = form.save()
            return redirect('deposit_receipt', pk=deposit.pk)
    else:
        form = DepositForm()
    return render(request, 'deposit_form.html', {'form': form})
def deposit_receipt(request, pk):
    deposit = get_object_or_404(SchemeDeposit, pk=pk)
    return render(request, 'deposit_receipt.html', {'deposit': deposit})

def record_pickup(request):
    if request.method == 'POST':
        form = PickupForm(request.POST)
        if form.is_valid():
            pickup = form.save()
            # Pass the pk to the redirect
            return redirect('pickup_receipt', pk=pickup.pk)
    else:
        form = PickupForm()
    return render(request, 'pickup_form.html', {'form': form})

def pickup_receipt(request, pk):
    pickup = get_object_or_404(SchemePickup, pk=pk)
    return render(request, 'pickup_receipt.html', {'pickup': pickup})
