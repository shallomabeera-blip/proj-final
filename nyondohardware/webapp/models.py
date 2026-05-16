from django.db import models

# Create your models here.
class ItemType(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
    
class Supplier(models.Model):
    name = models.CharField(max_length=150, unique=True)
    contact_person = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    debt = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return self.name

class Stock(models.Model):
    item_type = models.ForeignKey(ItemType, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    specification = models.CharField(max_length=200)
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    reorder_level = models.PositiveIntegerField(default=10)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, blank=True, null=True)
    batch_number = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def status(self):
        return "Low Stock" if self.quantity <= self.reorder_level else "Available"

    def __str__(self):
        return f"{self.name} ({self.specification})"

class Sale(models.Model):
    SALE_TYPES = (
        ('WALK_IN', 'Walk-In'),
        ('WHOLESALE', 'Wholesale'),
        ('SCHEME', 'Scheme Pickup'),
    )

    sale_type = models.CharField(max_length=20, choices=SALE_TYPES, default='WALK_IN')
    item = models.ForeignKey('Stock', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    # Values calculated in views before saving
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    profit = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Customer info
    customer_name = models.CharField(max_length=100, default="Walk-in")
    member_nin = models.CharField(max_length=14, blank=True, null=True)  # For scheme members

    # Logistics
    distance = models.FloatField(default=0.0)

    # Audit trail
    date_sold = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sale_type} - {self.item.name} ({self.quantity})"
    
class Member(models.Model):
    name = models.CharField(max_length=100)
    nin = models.CharField(max_length=14, unique=True)
    phone = models.CharField(max_length=15)
    employer = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.nin})"

    @property
    def total_deposits(self):
        return sum(d.amount for d in self.deposits.all())

    @property
    def total_pickups(self):
        return sum(p.total_value for p in self.pickups.all())

    @property
    def outstanding_balance(self):
        return self.total_pickups - self.total_deposits

    @property
    def progress(self):
        if self.total_pickups == 0:
            return 0
        return int((self.total_deposits / self.total_pickups) * 100)


class SchemeDeposit(models.Model):
    member = models.ForeignKey(Member, related_name="deposits", on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.member.name} deposited {self.amount}"


class SchemePickup(models.Model):
    member = models.ForeignKey(Member, related_name="pickups", on_delete=models.CASCADE)
    item = models.CharField(max_length=50, choices=[("CEMENT", "Cement"), ("IRON_SHEETS", "Iron Sheets"), ("IRON_BARS", "Iron Bars")])
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)

    @property
    def total_value(self):
        return self.quantity * self.unit_price
    def __str__(self):
        return f"{self.member.name} picked up {self.quantity} {self.item}"