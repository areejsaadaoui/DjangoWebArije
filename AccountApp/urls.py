from django.urls import path
from .views import home
from .views import *

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    #path('specialties/', listSpecialities, name='listSpecialties'),

    path('specialties/', ListSpecialitiesView.as_view(), name='listSpecialties'),
    path('specialties/<int:id>/', detailSpecialities, name='detailSpecialty'),
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),
]