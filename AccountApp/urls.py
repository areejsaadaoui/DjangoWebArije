from . import views
from django.urls import path
from .views import home
from .views import *

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    #path('specialties/', listSpecialities, name='listSpecialties'),

    path('specialties/', ListSpecialitiesView.as_view(), name='listSpecialties'),
    path('specialties/<int:id>/', detailSpeciality, name='detailSpecialty'),
    path('specialties/create/', AddSpecialityView.as_view(), name='createSpecialty'),
    path('patients/', ListPatientsView.as_view(), name='listPatients'),
    path('patients/<int:user_id>/rendez-vous/', MesRdvs.as_view(), name='listeRendezVousParPatient'),
    path('patients/<int:pk>/rendez-vous/update/', UpdateRdvView.as_view(), name='update_rdv'),
    path('patients/<int:patient_id>/rdvs/<int:pk>/annuler/', views.annuler_rdv, name='annuler_rdv'),
    path('patients/<int:patient_id>/rdvs/<int:pk>/delete/', views.DeleteRdv.as_view(), name='delete_rdv'),
    path('login/',login_view.as_view(template_name='accounts/login_form.html'), name='login'),
    path('logout/',logout_view.as_view(), name='logout'),
]