from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        ANALYST = 'ANALYST', 'Analyst'
        VIEWER = 'VIEWER', 'Viewer'


    role = models.CharField(
        max_length=10, 
        choices=Role.choices, 
        default=Role.VIEWER
    )

    def __str__(self):
        return f"{self.username} ({self.role})"


class FinancialRecord(models.Model):
    # Transaction Types Dropdown
    class TransactionType(models.TextChoices):
        INCOME = 'INCOME', 'Income'
        EXPENSE = 'EXPENSE', 'Expense'
 
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='records')# The user who owns this record.
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=10, choices=TransactionType.choices)
    category = models.CharField(max_length=50)# e.g., "Salary", "Food", "Rent"
    date = models.DateField()
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['user', 'date']),
            models.Index(fields=['transaction_type']),
        ]
        # Default sorting: newest records first
        ordering = ['-date']

    def __str__(self):
        return f"{self.user.username} - {self.transaction_type} - {self.amount}"
