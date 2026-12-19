from django.contrib import admin
from .models import Account, Transaction, Invoice, Payment

@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ['account_number', 'name', 'account_type', 'balance', 'is_active']
    list_filter = ['account_type', 'is_active']
    search_fields = ['account_number', 'name']

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['transaction_number', 'transaction_type', 'date', 'account', 'amount']
    list_filter = ['transaction_type', 'date']
    search_fields = ['transaction_number', 'description', 'reference']
    date_hierarchy = 'date'

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'customer', 'invoice_date', 'due_date', 'status', 'total_amount', 'balance_due']
    list_filter = ['status', 'invoice_date']
    search_fields = ['invoice_number', 'customer__name']
    date_hierarchy = 'invoice_date'

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['payment_number', 'invoice', 'payment_date', 'amount', 'payment_method']
    list_filter = ['payment_method', 'payment_date']
    search_fields = ['payment_number', 'reference']
    date_hierarchy = 'payment_date'
