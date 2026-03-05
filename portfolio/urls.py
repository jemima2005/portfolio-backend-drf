"""
URL configuration for portfolioAngularBackend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from .views import (
    ProjetListCreateView,
    ProjetDetailView,
    ExperienceListCreateView,
    ExperienceDetailView,
    ServiceListCreateView,
    ServiceDetailView,
    PriseDeContactListCreateView,
    PriseDeContactDetailView,
    ReseauSocialListCreateView,
    ReseauSocialDetailView,
    LocalisationListCreateView,
    LocalisationDetailView,
)

urlpatterns = [
    # Projets
    path("projets/", ProjetListCreateView.as_view(), name="projet-list-create"),
    path("projets/<int:pk>/", ProjetDetailView.as_view(), name="projet-detail"),

    # Experiences
    path("experiences/", ExperienceListCreateView.as_view(), name="experience-list-create"),
    path("experiences/<int:pk>/", ExperienceDetailView.as_view(), name="experience-detail"),

    # Services
    path("services/", ServiceListCreateView.as_view(), name="service-list-create"),
    path("services/<int:pk>/", ServiceDetailView.as_view(), name="service-detail"),

    # Contacts
    path("contacts/", PriseDeContactListCreateView.as_view(), name="contact-list-create"),
    path("contacts/<int:pk>/", PriseDeContactDetailView.as_view(), name="contact-detail"),

    # Réseaux sociaux
    path("reseaux-sociaux/", ReseauSocialListCreateView.as_view(), name="reseausocial-list-create"),
    path("reseaux-sociaux/<int:pk>/", ReseauSocialDetailView.as_view(), name="reseausocial-detail"),

    # Localisations
    path("localisations/", LocalisationListCreateView.as_view(), name="localisation-list-create"),
    path("localisations/<int:pk>/", LocalisationDetailView.as_view(), name="localisation-detail"),
]