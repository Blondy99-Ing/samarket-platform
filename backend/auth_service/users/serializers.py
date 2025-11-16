from rest_framework import serializers
from .models.user_model import UtilisateurPlateforme
from django.contrib.auth.hashers import make_password


class UtilisateurCreateSerializer(serializers.ModelSerializer):
    """
    🧩 Serializer pour la création d’un utilisateur SAMarket.
    - Valide les champs requis (email ou téléphone obligatoire)
    - Gère les doublons avec messages personnalisés
    - Hash le mot de passe avant sauvegarde
    """

    class Meta:
        model = UtilisateurPlateforme
        fields = [
            "id",
            "unique_user_id",
            "nom",
            "prenom",
            "email",
            "phone",
            "password",
            "photo_profil",
            "pays",
            "ville",
            "role",
            "statut_premium",
            "email_verifie",
            "phone_verifie",
            "statut_actif",
            "est_staff",
            "est_superutilisateur",
            "date_creation",
        ]
        read_only_fields = [
            "id",
            "unique_user_id",
            "date_creation",
            "email_verifie",
            "phone_verifie",
            "statut_actif",
            "est_staff",
            "est_superutilisateur",
        ]
        extra_kwargs = {
            "password": {
                "write_only": True,
                "min_length": 6,
                "error_messages": {
                    "blank": "Le mot de passe est obligatoire.",
                    "min_length": "Le mot de passe doit contenir au moins 6 caractères.",
                },
            },
            "email": {
                "required": False,
                "allow_null": True,
                "allow_blank": True,
                "error_messages": {
                    "unique": "Cet e-mail est déjà utilisé par un autre utilisateur.",
                    "invalid": "Veuillez entrer une adresse e-mail valide.",
                },
            },
            "phone": {
                "required": False,
                "allow_null": True,
                "allow_blank": True,
                "error_messages": {
                    "unique": "Ce numéro de téléphone est déjà associé à un autre compte.",
                },
            },
            "nom": {"error_messages": {"blank": "Le nom est obligatoire."}},
            "prenom": {"error_messages": {"blank": "Le prénom est obligatoire."}},
        }

    # -------------------------------------------------------------
    # 🔍 Validation personnalisée
    # -------------------------------------------------------------
    def validate(self, data):
        """
        Vérifie qu’au moins un identifiant de contact est fourni :
        - email ou téléphone obligatoire
        """
        if not data.get("email") and not data.get("phone"):
            raise serializers.ValidationError({
                "contact": "Veuillez renseigner au moins un e-mail ou un numéro de téléphone."
            })
        return data

    # -------------------------------------------------------------
    # 🔑 Hash du mot de passe avant sauvegarde
    # -------------------------------------------------------------
    def create(self, validated_data):
        password = validated_data.pop("password", None)
        utilisateur = UtilisateurPlateforme(**validated_data)
        if password:
            utilisateur.password = make_password(password)
        utilisateur.save()
        return utilisateur


class UtilisateurListSerializer(serializers.ModelSerializer):
    """
    🔍 Serializer pour la liste / affichage des utilisateurs.
    (lecture seule)
    """
    class Meta:
        model = UtilisateurPlateforme
        fields = [
            "id",
            "unique_user_id",
            "nom",
            "prenom",
            "email",
            "phone",
            "role",
            "statut_premium",
            "pays",
            "ville",
            "photo_profil",
            "statut_actif",
            "date_creation",
        ]
        read_only_fields = fields
