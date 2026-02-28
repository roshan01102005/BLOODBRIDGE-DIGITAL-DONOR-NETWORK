import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Blood_Bank.settings')
django.setup()

from blood_app.models import UserProfile, Blood_Donation

def update_addresses():
    cities = ['Chennai', 'Coimbatore', 'Madurai', 'Tiruchirappalli', 'Salem', 'Tirunelveli', 'Erode', 'Vellore', 'Thoothukudi', 'Dindigul']
    
    profiles = UserProfile.objects.all()
    for profile in profiles:
        street = f"{random.randint(100, 9999)} Main St"
        profile.address = f"{street}, {random.choice(cities)}, Tamil Nadu"
        profile.save()
        
    donations = Blood_Donation.objects.all()
    for donation in donations:
        donation.place = random.choice(cities)
        donation.save()
        
    print(f"Successfully updated {profiles.count()} user profiles and {donations.count()} donation records to Tamil Nadu cities.")

if __name__ == "__main__":
    update_addresses()
