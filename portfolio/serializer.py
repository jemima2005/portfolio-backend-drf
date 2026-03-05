from rest_framework import serializers
from .models import Projet, Experience, Service, PriseDeContact, SocialNetwork, Location


class ProjetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projet
        fields = [
            "id",
            "user",
            "resume",
            "title",
            "image",
            "link",
        ]


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = [
            "id",
            "user",
            "start_date",
            "end_date",
            "role",
            "company_name",
            "description",
            "contract_type",
        ]


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = [
            "id",
            "user",
            "name",
            "details",
            "service_type",
            "tools",
        ]


class PriseDeContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = PriseDeContact
        fields = [
            "id",
            "user",
            "full_name",
            "object",
            "email",
            "message",
            "creation_date",
        ]
        read_only_fields = ["creation_date"]


class ReseauSocialSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialNetwork
        fields = [
            "id",
            "user",
            "platform_name",
            "link",
        ]


class LocalisationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = [
            "id",
            "user",
            "city",
            "country",
            "longitude",
            "latitude",
        ]