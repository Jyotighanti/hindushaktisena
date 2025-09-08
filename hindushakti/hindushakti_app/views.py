from django.shortcuts import render
from hindushakti_app.models import BlogPost,Member
from django.shortcuts import render, get_object_or_404
from django.shortcuts import render, redirect
from django.contrib import messages


# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')




def blog_single(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    return render(request, 'blog_single.html', {'post': post})

def causes(request):
    return render(request, 'causes.html')

def blog(request):
    return render(request, 'blog.html')

def main(request):
    return render(request, 'main.html')

def volunteer(request):
    return render(request, 'volunteer.html')

def contact(request):
    return render(request, 'contact.html')

def donate(request):
    return render(request, 'donate.html')

def become_volunteer(request):
    return render(request, "become_volunteer.html")  # create this template

def campaigns(request):
    # You can pass actual campaign data later
    return render(request, "campaigns.html")  # create this template


def board_directors(request):
    return render(request, 'board_directors.html')

def member(request):
    members = Member.objects.all()  # no ordering by joined_at
    return render(request, 'member.html', {'members': members})

def become_member(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        dob = request.POST.get("dob")
        gender = request.POST.get("gender")
        address = request.POST.get("address")
        area = request.POST.get("area")
        city = request.POST.get("city")
        pincode = request.POST.get("pincode")
        profile_image = request.FILES.get("photo")  # <-- corrected

        Member.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            dob=dob or None,
            gender=gender,
            address=address,
            area=area,
            city=city,
            pincode=pincode,
            profile_image=profile_image
        )
        return redirect("member")  # <-- corrected redirect to match urls.py

    return redirect("member")



def events(request):
    return render(request, 'events.html')

def newsletter(request):
    return render(request, 'newsletter.html')
def india_history(request):
    return render(request, 'india_history.html')


def blood_donation(request):
    return render(request, 'blood_donation.html')
def food_donation(request):
    return render(request, 'food_donation.html')
def donation_of_knowledge(request):
    return render(request, 'donation_of_knowledge.html')
def tree_plantation(request):
    return render(request, 'tree_plantation.html')
def medical_help(request):
    return render(request, 'medical_help.html')