from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


# --- Filtre personnalisé sur la date du rendez-vous ----------------------------
class DateRangeFilter(admin.SimpleListFilter):
    title = 'date du rendez-vous'
    parameter_name = 'date_range'

    def lookups(self, request, model_admin):
        return [
            ('today', "Aujourd'hui"),
            ('week', 'Cette semaine'),
            ('upcoming', 'À venir'),
        ]

    def queryset(self, request, queryset):
        now = timezone.localtime()
        today = now.date()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())  # lundi
            end = start + timedelta(days=6)                  # dimanche
            return queryset.filter(
                appointment_date__date__gte=start,
                appointment_date__date__lte=end,
            )
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=now)
        return queryset


# --- Inline affiché dans la fiche du patient (importé par AccountApp.admin) ----
class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0


# --- Actions en masse ------------------------------------------------------------
@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirm_appointments(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.action(description='Annuler les rendez-vous sélectionnés')
def cancel_appointments(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CANCELLED)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_date', 'doctor', 'patient', 'duration_minutes', 'status')
    list_filter = ('status', 'doctor', DateRangeFilter)
    search_fields = (
        'patient__last_name',
        'patient__national_id',
        'doctor__last_name',
        'doctor__license_number',
    )
    ordering = ('-appointment_date',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Participants', {'fields': ('doctor', 'patient')}),
        ('Planification', {'fields': ('appointment_date', 'duration_minutes', 'status')}),
        ('Dossier', {'fields': ('reason', 'prescription')}),
        ('Suivi', {'fields': ('created_at', 'updated_at')}),
    )
    actions = [confirm_appointments, cancel_appointments]
