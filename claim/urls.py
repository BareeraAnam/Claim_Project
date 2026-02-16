from rest_framework.routers import DefaultRouter
from .views import *
from .views import OrganizationViewSet, PracticeViewSet, PatientViewSet, ClaimViewSet,ProcedureViewSet,PaymentViewSet


from rest_framework.routers import DefaultRouter
from .views import ClaimViewSet

router = DefaultRouter()
router.register('claims', ClaimViewSet, basename='claims-list')

router.register('organizations', OrganizationViewSet)
router.register('practices', PracticeViewSet)
router.register('patients', PatientViewSet)
router.register('claims', ClaimViewSet)
router.register('procedures', ProcedureViewSet)
router.register('payments', PaymentViewSet)


# router.register('reports/monthly-revenue', MonthlyRevenueReport, basename='monthly-revenue')


urlpatterns = router.urls


