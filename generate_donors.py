import os
import django
import random
from datetime import datetime, timedelta

# Initialize Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Blood_Bank.settings')
django.setup()

from django.contrib.auth.models import User
from blood_app.models import Category, UserProfile, Blood_Donation

def generate_donors(count=105):
    # Ensure some blood groups exist
    groups = ['A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+', 'AB-']
    categories = []
    for g in groups:
        cat, created = Category.objects.get_or_create(name=g)
        categories.append(cat)
    
    cities = ['Chennai', 'Coimbatore', 'Madurai', 'Tiruchirappalli', 'Salem', 'Tirunelveli', 'Erode', 'Vellore', 'Thoothukudi', 'Dindigul']
    first_names = ['John', 'Jane', 'Michael', 'Emily', 'David', 'Sarah', 'James', 'Jessica', 'Robert', 'Ashley']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']

    print(f"Starting to generate {count} donors...")
    
    success_count = 0
    for i in range(count):
        username = f"dummy_donor_{i}_{random.randint(1000, 9999)}"
        email = f"{username}@example.com"
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        
        # Create User
        try:
            user = User.objects.create_user(
                username=username, 
                email=email, 
                password="password123",
                first_name=first_name,
                last_name=last_name
            )
        except Exception as e:
            print(f"Failed to create user {username}: {e}")
            continue

        # Create UserProfile
        blood_group = random.choice(categories)
        dob = datetime.now() - timedelta(days=random.randint(18*365, 60*365))
        contact = f"+1{random.randint(1000000000, 9999999999)}"
        address = f"{random.randint(100, 9999)} Main St, {random.choice(cities)}"
        
        try:
            user_profile = UserProfile.objects.create(
                user=user,
                contact=contact,
                address=address,
                blood_group=blood_group,
                dob=dob.date()
                # Assuming image is null for defaults since we don't have files
            )
        except Exception as e:
            print(f"Failed to create profile for {username}: {e}")
            continue

        # Create Blood_Donation
        place = random.choice(cities)
        
        try:
            Blood_Donation.objects.create(
                user=user_profile,
                blood_group=blood_group,
                place=place,
                purpose="Blood Donor",
                status="Approved",
                active=True
            )
            success_count += 1
        except Exception as e:
            print(f"Failed to create donation record for {username}: {e}")
    
    print(f"Successfully generated {success_count} donors!")

if __name__ == "__main__":
    generate_donors()
