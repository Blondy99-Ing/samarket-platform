from django.db import models
from uuid import uuid4
from .user_model import UtilisateurPlateforme


class Appareil(models.Model):
    """
    📱 Représente un appareil utilisé par un utilisateur pour accéder à son compte SAMarket.
    Sert à :
    - identifier les connexions multi-appareils
    - gérer les notifications push (via FCM)
    - tracer les activités et localisations
    """

    # -------------------------------------------------------------
    # 🔑 Identifiants
    # -------------------------------------------------------------
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False,
        verbose_name="Identifiant unique de l'appareil"
    )

    user = models.ForeignKey(
        UtilisateurPlateforme,
        on_delete=models.CASCADE,
        related_name="appareils",
        verbose_name="Utilisateur associé"
    )

    # -------------------------------------------------------------
    # 📲 Informations sur l’appareil
    # -------------------------------------------------------------
    nom_appareil = models.CharField(
        max_length=100,
        verbose_name="Nom de l'appareil"
    )

    TYPE_APPAREIL_CHOICES = [
        ("android", "Android"),
        ("ios", "iOS"),
        ("web", "Web"),
        ("autre", "Autre"),
    ]

    type_appareil = models.CharField(
        max_length=25,
        choices=TYPE_APPAREIL_CHOICES,
        default="autre",
        verbose_name="Type d'appareil"
    )

    systeme_exploitation = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name="Système d'exploitation (Android 14, iOS 18, etc.)"
    )

    # -------------------------------------------------------------
    # 🌍 Connexion et activité
    # -------------------------------------------------------------
    adresse_ip = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="Adresse IP utilisée lors de la connexion"
    )

    jeton_notification = models.TextField(
        null=True,
        blank=True,
        verbose_name="Jeton de notification (FCM / WebPush / etc.)"
    )

    derniere_activite = models.DateTimeField(
        auto_now=True,
        verbose_name="Dernière activité"
    )

    actif = models.BooleanField(
        default=True,
        verbose_name="Appareil actif actuellement ?"
    )

    localisation = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name="Dernière position connue (ville/pays)"
    )

    # -------------------------------------------------------------
    # 🕒 Métadonnées
    # -------------------------------------------------------------
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date d'enregistrement de l'appareil"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Dernière mise à jour"
    )

    # -------------------------------------------------------------
    # ⚙️ Meta & affichage
    # -------------------------------------------------------------
    class Meta:
        verbose_name = "Appareil utilisateur"
        verbose_name_plural = "Appareils utilisateurs"
        db_table = "user_devices"
        ordering = ["-derniere_activite"]

    def __str__(self):
        return f"{self.utilisateur.nom_utilisateur} - {self.nom_appareil}"
