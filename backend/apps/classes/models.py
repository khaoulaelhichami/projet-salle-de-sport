from django.db import models
from django.conf import settings


class GymClass(models.Model):
    CATEGORY_CHOICES = [
        ('fitness', 'Fitness'),
        ('musculation', 'Musculation'),
        ('yoga', 'Yoga'),
        ('cardio', 'Cardio'),
        ('crossfit', 'CrossFit'),
        ('zumba', 'Zumba'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='fitness')
    coach = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='coached_classes',
        limit_choices_to={'role': 'coach'},
    )
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    capacity = models.PositiveIntegerField(default=20)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'classes'
        ordering = ['date', 'start_time']

    def __str__(self):
        return f"{self.title} - {self.date}"

    @property
    def spots_remaining(self):
        return self.capacity - self.reservations.filter(status='confirmed').count()


class ClassReservation(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('attended', 'Attended'),
    ]

    gym_class = models.ForeignKey(GymClass, on_delete=models.CASCADE, related_name='reservations')
    member = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reservations',
    )
    reservation_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')

    class Meta:
        db_table = 'class_reservations'
        unique_together = ('gym_class', 'member')
        ordering = ['-reservation_date']

    def __str__(self):
        return f"{self.member.email} -> {self.gym_class.title}"
