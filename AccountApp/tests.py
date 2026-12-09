from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from AppointmentApp.models import Appointment
from .models import Doctor, Patient


class UpdateAppointmentViewTests(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create(
            username='patient',
            national_id='12345678',
            phone='12345678',
            birth_date=timezone.localdate() - timedelta(days=365 * 30),
        )
        doctor = Doctor.objects.create(
            username='doctor',
            license_number='ABC123',
            phone='12345678',
        )
        self.appointment = Appointment.objects.create(
            reason='Consultation',
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=self.patient,
        )

    def test_pending_appointment_shows_update_link_and_form(self):
        list_url = reverse(
            'listeRendezVousParPatient',
            kwargs={'user_id': self.patient.pk},
        )
        response = self.client.get(list_url)

        self.assertContains(
            response,
            reverse('update_rdv', kwargs={'pk': self.appointment.pk}),
        )

        update_url = reverse('update_rdv', kwargs={'pk': self.appointment.pk})
        response = self.client.get(update_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'rdv_patient_form.html')
