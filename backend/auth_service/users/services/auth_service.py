from django.contrib.auth.hashers import check_password
from django.utils import timezone
from .otp_service import OTPService
from .session_service import SessionService
from .activity_service import ActivityService
from .device_service import DeviceService
from .log_service import LogService
from ..models.user_model import UtilisateurPlateforme
from ..models.loginattempt_model import TentativeConnexion


MAX_LOGIN_ATTEMPTS = 5  # 🧱 constante de sécurité


class AuthService:
    """
    🔐 Service central gérant toute la logique d’authentification.
    """

    @staticmethod
    def connexion(identifiant, mot_de_passe, ip, plateforme="web", navigateur=None):
        """Tente une connexion et gère les logs + sécurité."""
        user = UtilisateurPlateforme.objects.filter(
            email=identifiant
        ).first() or UtilisateurPlateforme.objects.filter(phone=identifiant).first()

        if not user:
            TentativeConnexion.objects.create(
                identifiant_utilise=identifiant,
                adresse_ip=ip,
                plateforme=plateforme,
                navigateur=navigateur,
                reussie=False,
                raison_echec="Utilisateur introuvable"
            )
            return None, "Identifiant ou mot de passe incorrect."

        # Vérifier le nombre de tentatives échouées
        recent_failures = TentativeConnexion.objects.filter(
            user=user,
            reussie=False,
            date_tentative__gte=timezone.now() - timezone.timedelta(hours=1)
        ).count()

        if recent_failures >= MAX_LOGIN_ATTEMPTS:
            LogService.send_security_alert(user, "Trop de tentatives de connexion échouées.")
            return None, "Compte temporairement bloqué. Réessayez plus tard."

        # Vérification du mot de passe
        if not check_password(mot_de_passe, user.password):
            TentativeConnexion.objects.create(
                user=user,
                identifiant_utilise=identifiant,
                adresse_ip=ip,
                plateforme=plateforme,
                navigateur=navigateur,
                reussie=False,
                raison_echec="Mot de passe incorrect"
            )
            return None, "Identifiant ou mot de passe incorrect."

        # ✅ Connexion réussie
        TentativeConnexion.objects.create(
            user=user,
            identifiant_utilise=identifiant,
            adresse_ip=ip,
            plateforme=plateforme,
            navigateur=navigateur,
            reussie=True
        )

        ActivityService.enregistrer(user, "Connexion", ip=ip, canal=plateforme)

        # Simulation OTP de connexion
        otp = OTPService.envoyer_otp(user, canal="email")
        return user, f"Connexion réussie — code OTP envoyé à {otp.cible}."
