from django.db import models
from uuid import uuid4
from .user_model import UtilisateurPlateforme


class ActiviteUtilisateur(models.Model):
    """
    🧾 Journal des activités utilisateur sur la plateforme SAMarket.

    Ce modèle permet de tracer :
    - les connexions / déconnexions,
    - les modifications de profil,
    - les opérations sensibles (paiement, réinitialisation de mot de passe, etc.),
    - les actions système (abonnement, vérification, etc.)

    Objectif :
    ➤ Sécurité, transparence et historique utilisateur.
    """

    # -------------------------------------------------------------
    # 🔑 Identifiant unique
    # -------------------------------------------------------------
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False,
        verbose_name="Identifiant unique de l'activité"
    )

    # -------------------------------------------------------------
    # 👤 Référence utilisateur
    # -------------------------------------------------------------
    user = models.ForeignKey(
        UtilisateurPlateforme,
        on_delete=models.CASCADE,
        related_name="activites",
        verbose_name="Utilisateur concerné"
    )

    # -------------------------------------------------------------
    # ⚙️ Détails de l’action
    # -------------------------------------------------------------
    action = models.CharField(
        max_length=255,
        verbose_name="Type d'action",
        help_text="Exemple : 'Connexion', 'Changement de mot de passe', 'Modification du profil'."
    )

    details = models.TextField(
        null=True,
        blank=True,
        verbose_name="Détails de l'action"
    )

    adresse_ip = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="Adresse IP d'origine"
    )

    canal = models.CharField(
        max_length=20,
        choices=[
            ("web", "Web"),
            ("mobile", "Mobile"),
            ("api", "API"),
            ("autre", "Autre"),
        ],
        default="web",
        verbose_name="Canal d'origine"
    )

    # -------------------------------------------------------------
    # 🕒 Date de l’action
    # -------------------------------------------------------------
    date_action = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Date de l'action"
    )

    # -------------------------------------------------------------
    # ⚙️ Meta & affichage
    # -------------------------------------------------------------
    class Meta:
        verbose_name = "Activité utilisateur"
        verbose_name_plural = "Activités utilisateur"
        db_table = "activites_utilisateur"
        ordering = ["-date_action"]

    def __str__(self):
        return f"{self.utilisateur.nom or self.utilisateur.email} — {self.action}"
