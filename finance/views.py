
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import User, FinancialRecord
from .serializers import UserSerializer, FinancialRecordSerializer
from .permissions import IsAdminOrAnalystReadOnly
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum





class UserViewSet(viewsets.ModelViewSet):
    """
    Only Admins should be able to manage users. 
    used Django's built-in IsAdminUser for this.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated] 

    # only Admins can see this endpoint
    def get_permissions(self):
        if self.request.user.role != 'ADMIN':
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Only Admins can manage users.")
        return super().get_permissions()

class FinancialRecordViewSet(viewsets.ModelViewSet):
    """
    Handles all CRUD for records.
    Protected by my custom RBAC rule.
    """
    queryset = FinancialRecord.objects.all()
    serializer_class = FinancialRecordSerializer
    permission_classes = [IsAuthenticated, IsAdminOrAnalystReadOnly]

    def perform_create(self, serializer):
        # When Admin creates a record, automatically attach their user ID to it.
        serializer.save(user=self.request.user)


class DashboardSummaryView(APIView):
    """
    Returns high-level aggregates.
    Since this doesn't expose individual records, Viewers, Analysts, and Admins 
    are all allowed to see this (IsAuthenticated).
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        #Postgres will sum all income amounts
        #used "or 0" so it doesn't break if the database is completely empty
        income_aggr = FinancialRecord.objects.filter(
            transaction_type='INCOME'
        ).aggregate(total=Sum('amount'))
        total_income = income_aggr['total'] or 0

        # #Postgres will sum all expense amounts
        expense_aggr = FinancialRecord.objects.filter(
            transaction_type='EXPENSE'
        ).aggregate(total=Sum('amount'))
        total_expense = expense_aggr['total'] or 0

        #Net Balance
        net_balance = total_income - total_expense

        # Sending JSon
        return Response({
            "total_income": total_income,
            "total_expenses": total_expense,
            "net_balance": net_balance
        })
