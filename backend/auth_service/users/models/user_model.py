from django.db import models
from uuid import uuid4
import secrets


def generer_user_id():
    """
    Génère un identifiant public unique pour chaque utilisateur.
    Exemple : 'UserSAMKT-7F9C4A2B'
    """
    prefix = "UserSAMKT-"
    random_part = secrets.token_hex(4).upper()
    return f"{prefix}{random_part}"


class UtilisateurPlateforme(models.Model):
    """
    👥 Modèle représentant les utilisateurs finaux de la plateforme SAMarket.

    Cette table `users` contient :
    - Identité (nom d’utilisateur)
    - Coordonnées (email, téléphone)
    - Sécurité (mot de passe, vérifications)
    - Profil (photo, pays, ville)
    - Statut (rôle, premium, actif, staff)
    - Métadonnées (dates)
    """

    # -------------------------------------------------------------
    # 🔑 Identité principale
    # -------------------------------------------------------------
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False,
        verbose_name="Identifiant interne unique"
    )

    unique_user_id = models.CharField(
        max_length=30,
        unique=True,
        default=generer_user_id,
        editable=False,
        verbose_name="Identifiant public unique (SAMarket ID)"
    )

    nom = models.CharField(
        max_length=150,
        verbose_name="Nom d'utilisateur / affichage"
    )

    prenom = models.CharField(
        max_length=150,
        verbose_name="prenom d'utilisateur / affichage"
    )


    # -------------------------------------------------------------
    # 📞 Coordonnées
    # -------------------------------------------------------------
    email = models.EmailField(
        unique=True,
        null=True,
        blank=True,
        verbose_name="Adresse e-mail"
    )

    phone = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True,
        verbose_name="Numéro de téléphone"
    )

    # -------------------------------------------------------------
    # 🔐 Sécurité
    # -------------------------------------------------------------
    password = models.CharField(
        max_length=255,
        verbose_name="Mot de passe haché"
    )

    email_verifie = models.BooleanField(
        default=False,
        verbose_name="E-mail vérifié ?"
    )

    phone_verifie = models.BooleanField(
        default=False,
        verbose_name="Téléphone vérifié ?"
    )

    statut_actif = models.BooleanField(
        default=True,
        verbose_name="Compte actif ?"
    )

    # -------------------------------------------------------------
    # ⚙️ Rôle & statut
    # -------------------------------------------------------------
    ROLE_CHOICES = [
        ("utilisateur", "Utilisateur"),
        ("administrateur", "Administrateur"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="utilisateur",
        verbose_name="Rôle de l'utilisateur"
    )

    PREMIUM_CHOICES = [
        ("gratuit", "Gratuit"),
        ("pro", "Pro"),
        ("business", "Business"),
        ("elite", "Élite"),
    ]

    statut_premium = models.CharField(
        max_length=20,
        choices=PREMIUM_CHOICES,
        default="gratuit",
        verbose_name="Niveau d'abonnement"
    )

    est_staff = models.BooleanField(
        default=False,
        verbose_name="Membre du staff ?"
    )

    est_superutilisateur = models.BooleanField(
        default=False,
        verbose_name="Superutilisateur (administrateur principal) ?"
    )

    # -------------------------------------------------------------
    # 🌍 Profil
    # -------------------------------------------------------------
    photo_profil = models.URLField(
        null=True,
        blank=True,
        verbose_name="Photo de profil"
    )

    pays = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name="Pays de résidence"
    )

    ville = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name="Ville de résidence"
    )

    # -------------------------------------------------------------
    # 🕒 Métadonnées
    # -------------------------------------------------------------
    date_creation = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date d'inscription"
    )

    derniere_connexion = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Dernière connexion"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date de création (en base)"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Dernière mise à jour"
    )


    # -------------------------------------------------------------
    # ⚙️ Meta & affichage
    # -------------------------------------------------------------
    class Meta:
        verbose_name = "Utilisateur de la plateforme"
        verbose_name_plural = "Utilisateurs de la plateforme"
        db_table = "users"  # ✅ nom explicite
        ordering = ["-date_creation"]

    def __str__(self):
        """
        Retourne une représentation lisible de l'utilisateur.
        """
        return self.nom_utilisateur or self.email or self.telephone or self.unique_user_id
