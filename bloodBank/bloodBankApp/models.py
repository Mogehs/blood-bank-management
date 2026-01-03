from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):

    class UserRoles(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        DONOR = 'DONOR', 'Donor'
        RECEIVER = 'RECEIVER', 'Receiver'

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    role = models.CharField(
        max_length=20,
        choices=UserRoles.choices,
        default=UserRoles.DONOR
    )

    phone = models.CharField(
        max_length=15,
        unique=True
    )

    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class Location(models.Model):
    city = models.CharField(max_length=50)
    area = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.city} - {self.area}"


class Donor(models.Model):
    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='donor')
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES)
    availability = models.BooleanField(default=True)
    approved = models.BooleanField(default=False)
    last_donation_date = models.DateField(blank=True, null=True)
    location = models.ForeignKey(Location, on_delete=models.SET_NULL, null=True, related_name='donors')

    def __str__(self):
        return f"{self.user.username} ({self.blood_group})"


class Receiver(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='receiver')
    location = models.ForeignKey(Location, on_delete=models.SET_NULL, null=True, related_name='receivers')

    def __str__(self):
        return self.user.username


class BloodRequest(models.Model):
    BLOOD_GROUP_CHOICES = Donor.BLOOD_GROUP_CHOICES

    class UrgencyLevel(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'

    class RequestStatus(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        APPROVED = 'APPROVED', 'Approved'
        FULFILLED = 'FULFILLED', 'Fulfilled'
        REJECTED = 'REJECTED', 'Rejected'

    receiver = models.ForeignKey(Receiver, on_delete=models.CASCADE, related_name='blood_requests')
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES)
    quantity = models.PositiveIntegerField()
    urgency_level = models.CharField(max_length=10, choices=UrgencyLevel.choices, default=UrgencyLevel.MEDIUM)
    status = models.CharField(max_length=10, choices=RequestStatus.choices, default=RequestStatus.PENDING)
    request_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.receiver.user.username} - {self.blood_group} ({self.status})"


class BloodStock(models.Model):
    BLOOD_GROUP_CHOICES = Donor.BLOOD_GROUP_CHOICES

    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES, unique=True)
    units = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.blood_group}: {self.units} units"


class DonationHistory(models.Model):
    donor = models.ForeignKey(Donor, on_delete=models.CASCADE, related_name='donation_history')
    blood_group = models.CharField(max_length=3, choices=Donor.BLOOD_GROUP_CHOICES)
    units = models.PositiveIntegerField()
    donation_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.donor.user.username} - {self.blood_group} ({self.donation_date})"


class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.message[:20]}"
