from django.contrib import admin
from django.urls import path
from hindushakti_app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('causes/', views.causes, name='causes'),
    path('contact/', views.contact, name='contact'),
    path('volunteer/', views.volunteer, name='volunteer'),
    path('blog/', views.blog, name='blog'),
    path('main/', views.main, name='main'),
    path('donate/', views.donate, name='donate'),
    path('events/', views.events, name='events'),
    path('newsletter/', views.newsletter, name='newsletter'),

    path("become-volunteer/", views.become_volunteer, name="become_volunteer"),
    path("campaigns/", views.campaigns, name="campaigns"),
    path("blood_donation/", views.blood_donation, name="blood_donation"),
    path("food_donation/", views.food_donation, name="food_donation"),
    path("donation_of_knowledge/", views.donation_of_knowledge, name="donation_of_knowledge"),
    path("tree_plantation/", views.tree_plantation, name="tree_plantation"),
    path("medical_help/", views.medical_help, name="medical_help"),
    path("board_directors/", views.board_directors, name="board_directors"),

    # Membership URLs - MUST come before slug
    path("member/", views.member, name="member"),
    path("india_history/", views.india_history, name="india_history"),
    path("become-member/", views.become_member, name="become_member"),

    # Catch-all slug URL - LAST
    path("<slug:slug>/", views.blog_single, name="blog_single"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
