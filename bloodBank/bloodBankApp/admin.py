from django.contrib import admin
from django.contrib.auth.models import User
from .models import (
    Profile,
    Location,
    Donor,
    Receiver,
    BloodRequest,
    BloodStock,
    DonationHistory,
    Notification
)

# ---------------------------
# Profile Admin
# ---------------------------
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'phone')
    list_filter = ('role',)
    search_fields = ('user__username', 'phone')


# ---------------------------
# Location Admin
# ---------------------------
@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('city', 'area')
    search_fields = ('city', 'area')


# ---------------------------
# Donor Admin
# ---------------------------
@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('user', 'blood_group', 'availability', 'approved', 'location', 'last_donation_date')
    list_filter = ('blood_group', 'availability', 'approved', 'location__city')
    search_fields = ('user__username', 'user__email', 'location__city')


# ---------------------------
# Receiver Admin
# ---------------------------
@admin.register(Receiver)
class ReceiverAdmin(admin.ModelAdmin):
    list_display = ('user', 'location')
    search_fields = ('user__username', 'location__city')


# ---------------------------
# BloodRequest Admin
# ---------------------------
@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ('receiver', 'blood_group', 'quantity', 'urgency_level', 'status', 'request_date')
    list_filter = ('blood_group', 'urgency_level', 'status')
    search_fields = ('receiver__user__username', 'receiver__location__city')


# ---------------------------
# BloodStock Admin
# ---------------------------
@admin.register(BloodStock)
class BloodStockAdmin(admin.ModelAdmin):
    list_display = ('blood_group', 'units', 'last_updated')
    list_filter = ('blood_group',)
    search_fields = ('blood_group',)


# ---------------------------
# DonationHistory Admin
# ---------------------------
@admin.register(DonationHistory)
class DonationHistoryAdmin(admin.ModelAdmin):
    list_display = ('donor', 'blood_group', 'units', 'donation_date')
    list_filter = ('blood_group', 'donation_date')
    search_fields = ('donor__user__username',)


# ---------------------------
# Notification Admin
# ---------------------------
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'message', 'is_read', 'created_at')
    list_filter = ('is_read',)
    search_fields = ('user__username', 'message')
