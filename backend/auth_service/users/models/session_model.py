from django.db import models
from uuid import uuid4
from .user_model import UtilisateurPlateforme
from .device_model import Appareil


class SessionUtilisateur(models.Model):
    """
    🔐 Représente une session JWT active pour un utilisateur SAMarket.
    Sert à :
      - gérer les connexions multi-appareils
      - révoquer les tokens compromis
      - tracer les connexions actives (sécurité et audit)
    """

    # -------------------------------------------------------------
    # 🔑 Identifiants
    # -------------------------------------------------------------
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False,
        verbose_name="Identifiant unique de la session"
    )

    user = models.ForeignKey(
        UtilisateurPlateforme,
        on_delete=models.CASCADE,
        related_name="sessions",
        verbose_name="Utilisateur associé"
    )

    appareil = models.ForeignKey(
        Appareil,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="sessions",
        verbose_name="Appareil utilisé"
    )

    # -------------------------------------------------------------
    # 🔐 Jetons d’authentification
    # -------------------------------------------------------------
    jeton_acces = models.TextField(
        verbose_name="Jeton d'accès (JWT court)",
        help_text="JWT Access Token, durée courte (ex : 15 minutes)"
    )

    jeton_refresh = models.TextField(
        verbose_name="Jeton de rafraîchissement (JWT long)",
        help_text="JWT Refresh Token, durée longue (ex : 7 jours)"
    )

    # -------------------------------------------------------------
    # 🌍 Informations de contexte
    # -------------------------------------------------------------
    adresse_ip = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="Adresse IP lors de la génération du token"
    )

    # -------------------------------------------------------------
    # 🕒 Gestion de la durée de vie
    # -------------------------------------------------------------
    date_emission = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date d’émission du token"
    )

    date_expiration = models.DateTimeField(
        verbose_name="Date d’expiration du jeton de rafraîchissement"
    )

    revoquee = models.BooleanField(
        default=False,
        verbose_name="Session révoquée ?"
    )

    # -------------------------------------------------------------
    # ⚙️ Meta & affichage
    # -------------------------------------------------------------
    class Meta:
        verbose_name = "Session utilisateur"
        verbose_name_plural = "Sessions utilisateur"
        db_table = "sessions_utilisateur"
        ordering = ["-date_emission"]

    def __str__(self):
        statut = "🟢 Active" if not self.revoquee else "🔴 Révoquée"
        return f"Session {statut} — {self.utilisateur.email or self.utilisateur.phone}"
