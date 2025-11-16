from django.db import models
from uuid import uuid4
from .user_model import UtilisateurPlateforme


class VerificationOTP(models.Model):
    """
    📲 Gère les codes OTP (One-Time Password) envoyés pour vérifier une identité :
    - validation de compte,
    - réinitialisation de mot de passe,
    - connexion depuis un nouvel appareil.
    """

    # -------------------------------------------------------------
    # 🔑 Identifiants
    # -------------------------------------------------------------
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False,
        verbose_name="Identifiant unique du code OTP"
    )

    user = models.ForeignKey(
        UtilisateurPlateforme,
        on_delete=models.CASCADE,
        related_name="otp_envoyes",
        null=True,
        blank=True,
        verbose_name="Utilisateur associé"
    )

    # -------------------------------------------------------------
    # 📡 Informations d’envoi
    # -------------------------------------------------------------
    canal = models.CharField(
        max_length=20,
        choices=[
            ("email", "Email"),
            ("sms", "SMS"),
            ("whatsapp", "WhatsApp"),
        ],
        verbose_name="Canal d'envoi"
    )

    cible = models.CharField(
        max_length=255,
        verbose_name="Cible (adresse e-mail ou numéro de téléphone)",
        help_text="Destination du code OTP (email ou téléphone)."
    )

    adresse_ip = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="Adresse IP d'origine"
    )

    # -------------------------------------------------------------
    # 🔐 Données du code
    # -------------------------------------------------------------
    code_otp = models.CharField(
        max_length=10,
        verbose_name="Code OTP envoyé"
    )

    date_envoi = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date d'envoi du code"
    )

    date_expiration = models.DateTimeField(
        verbose_name="Date d'expiration du code"
    )

    utilise = models.BooleanField(
        default=False,
        verbose_name="Code utilisé ?"
    )

    date_utilisation = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Date d'utilisation"
    )

    # -------------------------------------------------------------
    # ⚙️ Métadonnées
    # -------------------------------------------------------------
    class Meta:
        verbose_name = "Vérification OTP"
        verbose_name_plural = "Vérifications OTP"
        db_table = "verifications_otp"
        ordering = ["-date_envoi"]

    def __str__(self):
        statut = "✅ Utilisé" if self.utilise else "🕓 En attente"
        return f"OTP {self.code_otp} ({statut}) pour {self.cible}"

    # -------------------------------------------------------------
    # 🧩 Méthodes utilitaires
    # -------------------------------------------------------------
    def est_valide(self, maintenant):
        """
        Vérifie si le code est encore valide :
        - non expiré
        - non utilisé
        """
        return (not self.utilise) and (self.date_expiration > maintenant)
