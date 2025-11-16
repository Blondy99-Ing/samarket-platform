from django.db import models
from uuid import uuid4
from .user_model import UtilisateurPlateforme


class TentativeConnexion(models.Model):
    """
    🔐 Journal des tentatives de connexion d'un utilisateur.
    Sert à :
      - détecter les tentatives suspectes
      - limiter les échecs répétés (sécurité brute-force)
      - générer des alertes si un appareil inconnu se connecte
    """

    # -------------------------------------------------------------
    # 🔑 Identifiants
    # -------------------------------------------------------------
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False,
        verbose_name="Identifiant unique de la tentative"
    )

    user = models.ForeignKey(
        UtilisateurPlateforme,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="tentatives_connexion",
        verbose_name="Utilisateur concerné"
    )

    # -------------------------------------------------------------
    # 📋 Informations de la tentative
    # -------------------------------------------------------------
    identifiant_utilise = models.CharField(
        max_length=255,
        verbose_name="Identifiant utilisé (email ou téléphone)",
        help_text="Identifiant saisi lors de la tentative de connexion."
    )

    adresse_ip = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="Adresse IP d'origine"
    )

    plateforme = models.CharField(
        max_length=50,
        choices=[
            ("web", "Web"),
            ("mobile", "Mobile"),
            ("api", "API"),
        ],
        default="web",
        verbose_name="Origine de la tentative"
    )

    navigateur = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name="Navigateur ou agent utilisateur"
    )

    # -------------------------------------------------------------
    # ⚙️ Résultat
    # -------------------------------------------------------------
    reussie = models.BooleanField(
        default=False,
        verbose_name="Connexion réussie ?"
    )

    raison_echec = models.TextField(
        null=True,
        blank=True,
        verbose_name="Raison de l'échec (si applicable)"
    )

    # -------------------------------------------------------------
    # 🕒 Horodatage
    # -------------------------------------------------------------
    date_tentative = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date de la tentative"
    )

    # -------------------------------------------------------------
    # ⚙️ Meta & affichage
    # -------------------------------------------------------------
    class Meta:
        verbose_name = "Tentative de connexion"
        verbose_name_plural = "Tentatives de connexion"
        db_table = "tentatives_connexion"
        ordering = ["-date_tentative"]

    def __str__(self):
        statut = "✅ Réussie" if self.reussie else "❌ Échec"
        return f"{self.identifiant_utilise} ({statut})"
