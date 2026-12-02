from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'Pending', 'En attente'
        CONFIRMED = 'Confirmed', 'Confirmé'
        CANCELLED = 'Cancelled', 'Annulé'

    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments',
    )
    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE,
        related_name='appointments',
    )
    appointment_date = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=30)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['appointment_date']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date',
                violation_error_message='Ce médecin a déjà un rendez-vous à cette date.',
            )
        ]

    def clean(self):
        # appointment_date peut être None si le champ a déjà échoué à la validation.
        if self.appointment_date is None:
            return
        # La règle ne s'applique qu'à la création ou si la date a été modifiée :
        # un rendez-vous passé doit rester modifiable (ex. ajout de l'ordonnance).
        date_unchanged = (
            not self._state.adding
            and Appointment.objects.filter(
                pk=self.pk, appointment_date=self.appointment_date
            ).exists()
        )
        if not date_unchanged and self.appointment_date <= timezone.now():
            raise ValidationError(
                {'appointment_date': 'La date du rendez-vous doit être dans le futur.'}
            )

    def __str__(self):
        date = timezone.localtime(self.appointment_date).strftime('%d/%m/%Y %H:%M')
        return f"{self.patient} — Dr {self.doctor} — {date}"
