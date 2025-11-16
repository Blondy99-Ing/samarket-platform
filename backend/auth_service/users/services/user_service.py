from django.db import transaction
from django.contrib.auth.hashers import make_password
from rest_framework.exceptions import ValidationError
from ..models.user_model import UtilisateurPlateforme


class UserService:
    """
    🧩 Service de gestion des utilisateurs SAMarket.
    Contient la logique métier pour :
      - la création d'un utilisateur,
      - la validation des doublons,
      - et les opérations futures (activation, mot de passe oublié, etc.)
    """

    @staticmethod
    @transaction.atomic
    def creer_utilisateur(data: dict) -> UtilisateurPlateforme:
        """
        Crée un nouvel utilisateur après validation des champs.
        """
        email = data.get("email")
        phone = data.get("phone")
        password = data.get("password")

        # -----------------------------
        # 1️⃣ Validation des identifiants
        # -----------------------------
        if not email and not phone:
            raise ValidationError("Veuillez renseigner au moins un e-mail ou un numéro de téléphone.")

        if email and UtilisateurPlateforme.objects.filter(email=email).exists():
            raise ValidationError(f"L'adresse e-mail '{email}' est déjà utilisée.")

        if phone and UtilisateurPlateforme.objects.filter(phone=phone).exists():
            raise ValidationError(f"Le numéro de téléphone '{phone}' est déjà utilisé.")

        if not password or len(password) < 6:
            raise ValidationError("Le mot de passe doit contenir au moins 6 caractères.")

        # -----------------------------
        # 2️⃣ Création de l'utilisateur
        # -----------------------------
        utilisateur = UtilisateurPlateforme(
            nom=data.get("nom"),
            prenom=data.get("prenom"),
            email=email,
            phone=phone,
            password=make_password(password),
            pays=data.get("pays"),
            ville=data.get("ville"),
            photo_profil=data.get("photo_profil"),
            role=data.get("role", "utilisateur"),
            statut_premium=data.get("statut_premium", "gratuit"),
        )

        utilisateur.save()

        # -----------------------------
        # 3️⃣ Résultat
        # -----------------------------
        return utilisateur

    @staticmethod
    def lister_utilisateurs():
        """
        Retourne la liste de tous les utilisateurs actifs.
        """
        return UtilisateurPlateforme.objects.filter(statut_actif=True).order_by("-date_creation")
