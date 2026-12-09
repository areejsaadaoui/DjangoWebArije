from django.contrib.auth.views import LoginView as login_view, LogoutView as logout_view
from django.shortcuts import get_object_or_404, redirect, render
from django.http import Http404, HttpResponse
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
from .models import Patient, Speciality

# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}!!") #affichage du nom de l'utilisateur dans la page d'accueil 

#def listSpecialities(request):
#    liste=Speciality.objects.all() #récupération de toutes les spécialités
#    return render(request,'accounts/liste.html',{'specialities':liste}) #affichage de la liste des spécialités dans la page listSpecialities.html
class ListSpecialitiesView(ListView):
    model = Speciality
    template_name = 'accounts/liste.html'
    context_object_name = 'specialities'

class AddSpecialityView(CreateView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields = '__all__'
    success_url = reverse_lazy('listSpecialties')  # Redirect to the list of specialities after successful creation

def detailSpeciality(request, id):
    try:
      speciality=Speciality.objects.get(pk=id) #récupération de la spécialité avec l'id passé en paramètre
      liste_doc=speciality.doctors.all() #récupération de tous les docteurs ayant cette spécialité
    except Speciality.DoesNotExist:
        raise Http404("Speciality does not exist") #si la spécialité n'existe pas, on lève une exception
    return render(request,'accounts/detail_speciality.html',{'spec':speciality,'liste':liste_doc}) #affichage de la spécialité et de la liste des docteurs dans la page detailSpeciality.html

class ListPatientsView(ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'


class MesRdvs(ListView):
    model = Appointment
    context_object_name = 'listerendezvous'
    template_name = 'accounts/RendezVousParPatient.html'
    def get_queryset(self):  #personaalisation de la requete par default pour récupérer les rendez-vous d'un patient spécifique
        self.patient=get_object_or_404(Patient,pk=self.kwargs['user_id']) #récupération du patient avec l'id passé en paramètre
        return (Appointment.objects.filter(patient=self.patient).select_related('doctor')) #récupération de tous les rendez-vous du patient
    def get_context_data(self, **kwargs):  #personnalisation du contexte pour ajouter le patient dans le contexte pour l'affichage dans la page mesRdvs.html
        context = super().get_context_data(**kwargs) #récupération du contexte par défaut
        context['patient'] = self.patient  # ajout du patient dans le contexte pour l'affichage dans la page mesRdvs.html
        return context #ajout du patient dans le contexte pour l'affichage dans la page mesRdvs.html


class UpdateRdvView(UpdateView):
    model = Appointment
    #fields = ['appointment_date','reason']
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'

    def get_success_url(self):
        return reverse_lazy(
            'listeRendezVousParPatient',
            kwargs={'user_id': self.object.patient_id},
        )


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'

    def get_success_url(self):
        return reverse('listeRendezVousParPatient', args=[self.object.patient_id])


@require_POST
def annuler_rdv(request, patient_id, pk):
    rdv = get_object_or_404(Appointment, pk=pk, patient_id=patient_id)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=['status', 'updated_at'])
    return redirect('listeRendezVousParPatient', user_id=patient_id)
