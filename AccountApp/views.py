from django.shortcuts import render
from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from .models import Specialty
from django.views.generic import CreateView, ListView


def home(req,name):
    return HttpResponse(f"hello {name}!!")

#def listSpecialities(req):
 #   liste=Specialty.objects.all()
  #  return render(req, 'accounts/liste.html', 
   #               {'specialties': liste})

class ListSpecialitiesView(ListView):
    model = Specialty
    template_name = 'accounts/liste.html'
    context_object_name = 'specialties'

class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = 'accounts/form.html'
    fields = '__all__'
    success_url=reverse_lazy('listSpecialties')

def detailSpecialities(req,id):
    try:
        specialty=Specialty.objects.get(pk=id)
        liste_doc=specialty.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("Specialty not found")
    return render(req, 'accounts/detail_speciality.html', 
                  {'specialty': specialty, 'liste': liste_doc})