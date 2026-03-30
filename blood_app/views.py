from ast import Or
from email import message
import imp
import re
import json
import os
import urllib.request
import urllib.error
from tokenize import group
from unicodedata import category
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import *
from django.contrib import messages
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from decouple import config

# Create your views here.
def Home(request):
    return render(request,'carousel.html')

def About(request):
    return render(request,'about.html')

def Contact(request):
    return render(request,'contact.html')

def Gallery(request):
    return render(request,'gallery.html')

def Login_User(request):
    if request.method == "POST":
        u = request.POST['uname']
        p = request.POST['pwd']
        user = authenticate(username=u, password=p)
        sign = ""
        if not user.is_staff and user:
            login(request, user)
            messages.success(request, "Logged in Successfully")
            return redirect('home')
        else:
            messages.success(request, "Invalid user")
    return render(request, 'login.html')

def admin_login(request):
    if request.method == "POST":
        u = request.POST['uname']
        p = request.POST['pwd']
        user = authenticate(username=u, password=p)
        sign = ""
        if user.is_staff:
            login(request, user)
            messages.success(request, "Logged in Successfully")
            return redirect('admin_home')
        else:
            messages.success(request, "Invalid user")
    return render(request, 'admin_login.html')

def Signup_User(request):
    cat = Category.objects.all()
    if request.method == 'POST':
        f = request.POST['fname']
        l = request.POST['lname']
        u = request.POST['uname']
        e = request.POST['email']
        p = request.POST['pwd']
        d = request.POST['dob']
        con = request.POST['contact']
        add = request.POST['add']
        group = request.POST['group']
        im = request.FILES['image']
        cat = Category.objects.get(id=group)
        if User.objects.filter(username=u).exists():
            messages.error(request, "Username already exists. Please choose a different one.")
            return render(request,'register.html', {'cat':cat})
        user = User.objects.create_user(email=e, username=u, password=p, first_name=f,last_name=l)
        UserProfile.objects.create(user=user,contact=con,address=add,image=im,dob=d, blood_group=cat)
        messages.success(request, "Registration Successful")
        return redirect('login')
    return render(request,'register.html', {'cat':cat})

def Logout(request):
    logout(request)
    return redirect('home')

def Change_Password(request):
    user = User.objects.get(username=request.user.username)
    if request.method=="POST":
        n = request.POST['pwd1']
        c = request.POST['pwd2']
        o = request.POST['pwd3']
        if c == n:
            u = User.objects.get(username__exact=request.user.username)
            u.set_password(n)
            u.save()
            messages.success(request, "Password changed successfully")
        else:
            messages.success(request, "New password and confirm password are not same.")
        return redirect('home')
    return render(request,'change_password.html')


def view_user(request):
    data = UserProfile.objects.all()
    d = {'data':data}
    return render(request,'view_user.html',d)

def edit_profile(request,pid):
    data = UserProfile.objects.get(id=pid)
    cat = Category.objects.all()
    if request.method == 'POST':
        f = request.POST['fname']
        l = request.POST['lname']
        e = request.POST['email']
        con = request.POST['contact']
        add = request.POST['add']
        cat = request.POST['group']
        try:
            im = request.FILES['image']
            data.image=im
            data.save()
        except:
            pass
        data.user.first_name = f
        data.user.last_name = l
        data.user.email = e
        data.contact = con
        bl = Category.objects.get(id=cat)
        data.blood_group = bl
        data.address = add
        data.user.save()
        data.save()
        messages.success(request, "User Profile updated")
        if request.user.is_staff:
            return redirect('view_user')
        else:
            return redirect('profile')
    d = {'data':data, 'cat':cat}
    return render(request,'edit_profile.html',d)

def profile(request):
    pro = UserProfile.objects.get(user=request.user)
    return render(request, "profile.html", {'pro':pro})

def add_category(request):
    if request.method == 'POST':
        n = request.POST['name']
        Category.objects.create(name=n)
        messages.success(request, "Category created successfully")
        return redirect('view_category')
    return render(request, 'add_category.html')

def edit_category(request, pid):
    data = Category.objects.get(id=pid)
    if request.method == 'POST':
        n = request.POST['name']
        data.name=n
        data.save()
        messages.success(request, "Category Updated successfully")
        return redirect('view_category')
    return render(request, 'edit_category.html',{'data':data})

def view_category(request):
    data = Category.objects.all()
    return render(request, 'view_category.html', {'data':data})

def delete_category(request, pid):
    data = Category.objects.get(id=pid)
    data.delete()
    messages.success(request, "Category deleted successfully")
    return redirect('view_category')

def search_blood(request):
    userprofile = UserProfile.objects.get(user=request.user)
    data = Blood_Donation.objects.filter(status="Approved").exclude(purpose="Request for Blood", user=userprofile)
    if request.method == "POST":
        bg = request.POST['group']
        place = request.POST['place']
        cat = Category.objects.get(id=bg)
        user = UserProfile.objects.get(user=request.user)
        Blood_Donation.objects.create(blood_group=cat, user=user, purpose="Request for Blood", status="Approved", place=place)
        messages.success(request, "Request Generated.")
        return redirect('search_blood')
    all_cat = Category.objects.all()
    return render(request, 'search_blood.html', {'data':data, 'cat':all_cat})

def donate_blood(request):
    if request.method == "POST":
        bg = request.POST['group']
        place = request.POST['place']
        cat = Category.objects.get(id=bg)
        user = UserProfile.objects.get(user=request.user)
        data = Blood_Donation.objects.create(blood_group=cat, user=user, purpose="Blood Donor", status="Approved", place=place)
        messages.success(request, "Added Your Detail.")
        return redirect('donate_blood')
    all_cat = Category.objects.all()
    return render(request, 'donate_blood.html', {'cat':all_cat})

def request_blood(request):
    mydata = request.GET.get('action',0)
    data = Blood_Donation.objects.filter(purpose="Request for Blood")
    if mydata:
        data = data.filter(status=mydata)
    return render(request, 'request_blood.html', {'data':data})

def donator_blood(request):
    mydata = request.GET.get('action',0)
    data = Blood_Donation.objects.filter(purpose="Blood Donor")
    if mydata:
        data = data.filter(status=mydata)
    return render(request, 'donator_blood.html', {'data':data})

def change_status(request,pid):
    data = Blood_Donation.objects.get(id=pid)
    url = request.GET.get('data')
    if data.status == "Approved":
        data.status = "Pending"
        data.save()
    else:
        data.status = "Approved"
        data.save()
    return HttpResponseRedirect(url)

def admin_home(request):
    data = UserProfile.objects.all()
    order = Order.objects.all()
    donate = Blood_Donation.objects.filter(purpose="Blood Donor")
    req = Blood_Donation.objects.filter(purpose="Request for Blood")

    d = {'data':data.count(), 'order':order.count(), 'req':req.count(), 'donate':donate.count()}
    return render(request,'admin_home.html',d)

def history(request):
    user = UserProfile.objects.get(user=request.user)
    data = Blood_Donation.objects.filter(user=user)
    return render(request, "history.html", {'data':data})

def pay_now(request, pid):
    total = 2000
    user = UserProfile.objects.get(user=request.user)
    blood = Blood_Donation.objects.get(id=pid)
    if request.method == "POST":
        Order.objects.create(user=user, blood_donation=blood, amount=total, status="Pending")
        messages.success(request, "Ordered Succesfully")
        return redirect("my_order")
    if request.GET.get('get') == "1":
        Order.objects.create(user=user, blood_donation=blood, amount=total, status="Pending")
        messages.success(request, "Ordered Succesfully")
        return redirect("my_order")
    return render(request, "payment2.html",{'total':total})

def my_order(request):
    user = UserProfile.objects.get(user=request.user)
    data = Order.objects.filter(user=user)
    return render(request, "my_order.html",{'data':data})

def all_order(request):
    data = Order.objects.filter()
    return render(request, "all_order.html",{'data':data})

def delete_order(request, pid):
    data = Order.objects.get(id=pid)
    data.delete()
    messages.success(request, "Order deleted successfully")
    return redirect('my_order')

def delete_user(request, pid):
    data = UserProfile.objects.get(id=pid)
    data.delete()
    messages.success(request, "User deleted successfully")
    return redirect('view_user')


def change_order_status(request,pid):
    data = Order.objects.get(id=pid)
    if data.status == "Delivered":
        data.status = "Pending"
        data.save()
    else:
        data.status = "Delivered"
        data.save()
    messages.success(request, "Order Status changed successfully")
    return redirect('all_order')


# ─────────────────────────────────────────────
#  Blood Bank Chatbot (Rule-Based, No API Key)
# ─────────────────────────────────────────────
CHAT_RULES = [
    {
        'keywords': ['hello', 'hi', 'hey', 'greet', 'good morning', 'good afternoon', 'good evening'],
        'reply': "👋 Hello! Welcome to HealthBridge Blood Bank.\nI can help you with:\n• Blood donation information\n• Blood group compatibility\n• Eligibility to donate\n• Iron & nutrition tips\n• Emergency first-aid\nHow can I assist you today?"
    },
    {
        'keywords': ['donate', 'donation', 'donor', 'give blood'],
        'reply': "🩸 Blood Donation Information:\n• You must be 18–65 years old\n• Minimum weight: 50 kg\n• Hemoglobin: ≥ 12.5 g/dL\n• You can donate every 3 months (whole blood)\n• Stay hydrated and eat well before donating\n• Rest for 10–15 minutes after donation\nThank you for considering donating blood — you save lives! 💪"
    },
    {
        'keywords': ['blood group', 'blood type', 'a positive', 'a negative', 'b positive', 'b negative',
                     'ab positive', 'ab negative', 'o positive', 'o negative', 'rh factor', 'compatible'],
        'reply': "🧬 Blood Group Compatibility:\n• O− is the universal donor (all groups can receive)\n• AB+ is the universal recipient (can receive all groups)\n• Always match blood type before transfusion\n• Rh factor (+ or −) must also be considered\nCommon groups: A, B, AB, O — each with + or − Rh factor.\nConsult your doctor for transfusion decisions."
    },
    {
        'keywords': ['anemia', 'anaemia', 'low hemoglobin', 'low haemoglobin', 'iron deficiency', 'iron'],
        'reply': "💊 Anemia & Iron Deficiency:\n• Symptoms: fatigue, pale skin, dizziness, shortness of breath\n• Eat iron-rich foods: spinach, beans, red meat, lentils\n• Vitamin C helps absorb iron (e.g., orange juice with meals)\n• Take iron supplements only as prescribed by a doctor\n• Get a blood test (CBC) to confirm anemia\nPlease consult a doctor for proper diagnosis and treatment."
    },
    {
        'keywords': ['eligib', 'can i donate', 'who can donate', 'qualif', 'allowed to donate'],
        'reply': "✅ Eligibility to Donate Blood:\n• Age: 18–65 years\n• Weight: at least 50 kg\n• Good general health\n• No recent surgery or illness\n• No tattoo/piercing in the last 6 months\n• Not pregnant or breastfeeding\n• No hepatitis, HIV, or serious infections\nIf unsure, visit your nearest blood bank for a free check-up!"
    },
    {
        'keywords': ['after donation', 'post donation', 'after giving blood', 'after donate'],
        'reply': "🧃 After Donating Blood:\n• Drink plenty of water and fluids\n• Avoid heavy exercise for 24 hours\n• Eat a nutritious meal\n• Keep the bandage on for at least 1 hour\n• If you feel dizzy, lie down and raise your legs\n• Avoid alcohol for 24 hours\nFull blood volume is usually replenished within 48 hours."
    },
    {
        'keywords': ['fever', 'temperature', 'flu', 'cold', 'infection', 'sick', 'illness'],
        'reply': "🌡️ Fever & Common Illness:\n• Normal body temperature: 36–37.5°C (97–99.5°F)\n• Stay hydrated — drink 8+ glasses of water\n• Rest and avoid strenuous activity\n• Take paracetamol for mild fever (as directed)\n• See a doctor if fever exceeds 39°C or lasts more than 3 days\n• Do NOT donate blood if you are unwell\nAlways consult a healthcare professional for medical advice."
    },
    {
        'keywords': ['emergency', 'bleeding', 'accident', 'shock', 'first aid', 'first-aid', 'wound'],
        'reply': "🚑 Emergency First-Aid:\n• **Bleeding**: Apply firm pressure with a clean cloth. Don't remove it — add more cloth on top.\n• **Shock**: Lay the person down, elevate legs, keep warm.\n• **Unconscious**: Check breathing. Place in recovery position.\n• **Burns**: Cool with running water for 10+ minutes.\n⚠️ CALL EMERGENCY SERVICES (108 / 112) IMMEDIATELY for serious emergencies!\nDo not delay — every second counts."
    },
    {
        'keywords': ['hemophilia', 'sickle cell', 'thalassemia', 'leukemia', 'blood disorder', 'clotting'],
        'reply': "🔬 Blood Disorders:\n• **Hemophilia**: Blood doesn't clot properly — avoid injury, use prescribed clotting factors.\n• **Sickle Cell Disease**: Abnormal red blood cells — stay hydrated, avoid cold/stress.\n• **Thalassemia**: Genetic disorder — may require regular transfusions.\n• **Leukemia**: Blood cancer — requires immediate specialist care.\nAll blood disorders require specialist medical management. Please consult a hematologist."
    },
    {
        'keywords': ['nutrition', 'food', 'diet', 'eat', 'vitamin', 'b12', 'folate', 'folic acid'],
        'reply': "🥗 Nutrition for Blood Health:\n• **Iron**: Red meat, spinach, lentils, beans, tofu\n• **Vitamin B12**: Eggs, dairy, fish, fortified cereals\n• **Folate**: Leafy greens, oranges, whole grains\n• **Vitamin C**: Citrus fruits (boosts iron absorption)\n• Stay hydrated — 8–10 glasses of water daily\nA balanced diet keeps your blood healthy and improves haemoglobin levels!"
    },
    {
        'keywords': ['thank', 'thanks', 'bye', 'goodbye', 'see you'],
        'reply': "😊 You're welcome! Stay healthy and take care.\nRemember, donating blood saves lives. 🩸\nFeel free to return anytime you have questions. Goodbye!"
    },
]

DEFAULT_REPLY = (
    " 🤔 I'm not sure about that specific question.\n\n"
    "I can help you with:\n"
    "• 🩸 Blood donation eligibility & tips\n"
    "• 🧬 Blood group types & compatibility\n"
    "• 💊 Iron deficiency & anemia\n"
    "• 🌡️ Common symptoms & first-aid\n"
    "• 🥗 Nutrition for blood health\n\n"
    "Please rephrase your question or choose a topic above!"
)


@csrf_exempt
def doctor_chat(request):
    """Simple rule-based chatbot — no API key needed."""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    try:
        body = json.loads(request.body)
        user_message = body.get('message', '').strip().lower()

        if not user_message:
            return JsonResponse({'reply': 'Please type a question.'}, status=200)

        for rule in CHAT_RULES:
            if any(kw in user_message for kw in rule['keywords']):
                return JsonResponse({'reply': rule['reply']})

        return JsonResponse({'reply': DEFAULT_REPLY})

    except Exception as e:
        return JsonResponse({'reply': f'Sorry, an error occurred: {str(e)}'}, status=200)