import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import date, timedelta, time
from decimal import Decimal

from apps.memberships.models import Membership
from apps.payments.models import Payment
from apps.classes.models import GymClass, ClassReservation
from apps.attendance.models import Attendance
from apps.equipments.models import Equipment, MaintenanceRecord
from apps.notifications.models import Notification

User = get_user_model()

print("Seeding Gym Management System...")

# ─── Users ────────────────────────────────────────────────────────────────────
admin_user, _ = User.objects.get_or_create(
    email='admin@gymvue.com',
    defaults={
        'username': 'admin',
        'first_name': 'Admin',
        'last_name': 'Manager',
        'role': 'admin',
        'phone': '+1-555-0100',
        'is_staff': True,
        'is_superuser': True,
        'is_active': True,
    }
)
admin_user.set_password('admin123')
admin_user.save()
print(f"  Admin: {admin_user.email}")

coach1, _ = User.objects.get_or_create(
    email='coach@gymvue.com',
    defaults={
        'username': 'coach_john',
        'first_name': 'John',
        'last_name': 'Smith',
        'role': 'coach',
        'phone': '+1-555-0101',
        'address': '123 Fitness Ave',
        'is_active': True,
    }
)
coach1.set_password('coach123')
coach1.save()
print(f"  Coach: {coach1.email}")

coach2, _ = User.objects.get_or_create(
    email='coach2@gymvue.com',
    defaults={
        'username': 'coach_maria',
        'first_name': 'Maria',
        'last_name': 'Garcia',
        'role': 'coach',
        'phone': '+1-555-0102',
        'is_active': True,
    }
)
coach2.set_password('coach123')
coach2.save()

member1, _ = User.objects.get_or_create(
    email='member@gymvue.com',
    defaults={
        'username': 'member_alex',
        'first_name': 'Alex',
        'last_name': 'Johnson',
        'role': 'member',
        'phone': '+1-555-0201',
        'address': '456 Main St',
        'is_active': True,
    }
)
member1.set_password('member123')
member1.save()
print(f"  Member: {member1.email}")

member2, _ = User.objects.get_or_create(
    email='sarah@gymvue.com',
    defaults={
        'username': 'member_sarah',
        'first_name': 'Sarah',
        'last_name': 'Williams',
        'role': 'member',
        'phone': '+1-555-0202',
        'is_active': True,
    }
)
member2.set_password('member123')
member2.save()

member3, _ = User.objects.get_or_create(
    email='mike@gymvue.com',
    defaults={
        'username': 'member_mike',
        'first_name': 'Mike',
        'last_name': 'Davis',
        'role': 'member',
        'phone': '+1-555-0203',
        'is_active': True,
    }
)
member3.set_password('member123')
member3.save()

member4, _ = User.objects.get_or_create(
    email='emma@gymvue.com',
    defaults={
        'username': 'member_emma',
        'first_name': 'Emma',
        'last_name': 'Brown',
        'role': 'member',
        'is_active': True,
    }
)
member4.set_password('member123')
member4.save()

# ─── Memberships ──────────────────────────────────────────────────────────────
today = date.today()
members = [member1, member2, member3, member4]
membership_types = ['monthly', 'quarterly', 'semi_annual', 'annual']
prices = {'monthly': Decimal('49.99'), 'quarterly': Decimal('129.99'), 'semi_annual': Decimal('239.99'), 'annual': Decimal('399.99')}
durations = {'monthly': 30, 'quarterly': 90, 'semi_annual': 180, 'annual': 365}

memberships = []
for i, member in enumerate(members):
    mtype = membership_types[i % len(membership_types)]
    m, _ = Membership.objects.get_or_create(
        member=member,
        membership_type=mtype,
        defaults={
            'start_date': today - timedelta(days=30),
            'end_date': today + timedelta(days=durations[mtype] - 30),
            'price': prices[mtype],
            'status': 'active',
        }
    )
    memberships.append(m)
print(f"  Created {len(memberships)} memberships")

# ─── Payments ─────────────────────────────────────────────────────────────────
for i, (member, membership) in enumerate(zip(members, memberships)):
    Payment.objects.get_or_create(
        member=member,
        membership=membership,
        defaults={
            'amount': membership.price,
            'payment_method': 'cash' if i % 2 == 0 else 'card',
            'status': 'paid',
        }
    )
    if i == 0:
        Payment.objects.get_or_create(
            member=member,
            defaults={
                'amount': Decimal('25.00'),
                'payment_method': 'card',
                'status': 'paid',
                'notes': 'Personal training session',
            }
        )
print("  Created payments")

# ─── Classes ──────────────────────────────────────────────────────────────────
classes_data = [
    {'title': 'Morning Yoga', 'category': 'yoga', 'coach': coach2, 'date': today, 'start_time': time(7, 0), 'end_time': time(8, 0), 'capacity': 15},
    {'title': 'CrossFit Intensive', 'category': 'crossfit', 'coach': coach1, 'date': today, 'start_time': time(9, 0), 'end_time': time(10, 30), 'capacity': 12},
    {'title': 'Cardio Blast', 'category': 'cardio', 'coach': coach1, 'date': today, 'start_time': time(17, 0), 'end_time': time(18, 0), 'capacity': 20},
    {'title': 'Zumba Party', 'category': 'zumba', 'coach': coach2, 'date': today + timedelta(days=1), 'start_time': time(10, 0), 'end_time': time(11, 0), 'capacity': 25},
    {'title': 'Strength & Muscle', 'category': 'musculation', 'coach': coach1, 'date': today + timedelta(days=1), 'start_time': time(14, 0), 'end_time': time(15, 30), 'capacity': 10},
    {'title': 'Fitness Circuit', 'category': 'fitness', 'coach': coach2, 'date': today + timedelta(days=2), 'start_time': time(8, 0), 'end_time': time(9, 0), 'capacity': 18},
    {'title': 'Advanced Yoga', 'category': 'yoga', 'coach': coach2, 'date': today + timedelta(days=3), 'start_time': time(7, 30), 'end_time': time(9, 0), 'capacity': 12},
    {'title': 'HIIT Cardio', 'category': 'cardio', 'coach': coach1, 'date': today + timedelta(days=4), 'start_time': time(18, 0), 'end_time': time(19, 0), 'capacity': 20},
]

gym_classes = []
for cd in classes_data:
    cls, _ = GymClass.objects.get_or_create(
        title=cd['title'],
        date=cd['date'],
        defaults=cd,
    )
    gym_classes.append(cls)
print(f"  Created {len(gym_classes)} classes")

# ─── Reservations ─────────────────────────────────────────────────────────────
for cls in gym_classes[:4]:
    for member in members[:3]:
        ClassReservation.objects.get_or_create(gym_class=cls, member=member)
print("  Created reservations")

# ─── Attendance ───────────────────────────────────────────────────────────────
for i, member in enumerate(members):
    for day in range(7):
        checkin = timezone.now() - timedelta(days=day, hours=2)
        checkout = checkin + timedelta(hours=1, minutes=30)
        Attendance.objects.get_or_create(
            member=member,
            check_in__date=checkin.date(),
            defaults={
                'check_in': checkin,
                'check_out': checkout,
            }
        )
print("  Created attendance records")

# ─── Equipment ────────────────────────────────────────────────────────────────
equipment_data = [
    {'name': 'Treadmill', 'quantity': 8, 'condition': 'good', 'location': 'Cardio Zone'},
    {'name': 'Stationary Bike', 'quantity': 6, 'condition': 'excellent', 'location': 'Cardio Zone'},
    {'name': 'Rowing Machine', 'quantity': 4, 'condition': 'good', 'location': 'Cardio Zone'},
    {'name': 'Barbell Set (20kg)', 'quantity': 10, 'condition': 'excellent', 'location': 'Free Weights'},
    {'name': 'Dumbbell Set', 'quantity': 20, 'condition': 'good', 'location': 'Free Weights'},
    {'name': 'Bench Press Station', 'quantity': 4, 'condition': 'good', 'location': 'Weight Room'},
    {'name': 'Cable Machine', 'quantity': 3, 'condition': 'fair', 'location': 'Weight Room', 'maintenance_date': today - timedelta(days=45)},
    {'name': 'Leg Press Machine', 'quantity': 2, 'condition': 'good', 'location': 'Weight Room'},
    {'name': 'Yoga Mat', 'quantity': 30, 'condition': 'good', 'location': 'Studio'},
    {'name': 'Kettlebell Set', 'quantity': 15, 'condition': 'excellent', 'location': 'CrossFit Zone'},
    {'name': 'Battle Ropes', 'quantity': 3, 'condition': 'fair', 'location': 'CrossFit Zone'},
    {'name': 'Pull-up Bar Station', 'quantity': 2, 'condition': 'poor', 'location': 'CrossFit Zone', 'maintenance_date': today - timedelta(days=30), 'next_maintenance': today + timedelta(days=7)},
]

equipments = []
for ed in equipment_data:
    eq, _ = Equipment.objects.get_or_create(name=ed['name'], defaults=ed)
    equipments.append(eq)

MaintenanceRecord.objects.get_or_create(
    equipment=equipments[6],
    date=today - timedelta(days=45),
    defaults={'description': 'Cable replacement', 'cost': Decimal('120.00'), 'technician': 'Bob Tech'},
)
print(f"  Created {len(equipments)} equipment items")

# ─── Notifications ────────────────────────────────────────────────────────────
Notification.objects.get_or_create(
    user=member1,
    title='Membership Expiring Soon',
    defaults={
        'message': 'Your membership will expire in 7 days. Please renew to continue enjoying our facilities.',
        'notification_type': 'membership_expiry',
    }
)
Notification.objects.get_or_create(
    user=member1,
    title='New Yoga Class Added',
    defaults={
        'message': 'A new Advanced Yoga class has been scheduled. Reserve your spot now!',
        'notification_type': 'new_class',
    }
)
Notification.objects.get_or_create(
    user=member1,
    title='Payment Confirmed',
    defaults={
        'message': 'Your payment of $49.99 for Monthly membership has been confirmed.',
        'notification_type': 'payment_confirmation',
        'is_read': True,
    }
)
Notification.objects.get_or_create(
    user=admin_user,
    title='Equipment Needs Maintenance',
    defaults={
        'message': 'Pull-up Bar Station is in poor condition and requires maintenance.',
        'notification_type': 'maintenance',
    }
)
print("  Created notifications")

print("\n✅ Gym Management System seeded successfully!")
print("\nDemo accounts:")
print("  Admin:  admin@gymvue.com / admin123")
print("  Coach:  coach@gymvue.com / coach123")
print("  Member: member@gymvue.com / member123")
