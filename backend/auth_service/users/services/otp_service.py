import secrets
from datetime import timedelta, datetime
from django.utils import timezone
from ..models.otp_model import VerificationOTP
from .log_service import LogService


MAX_OTP_PER_HOUR = 5  # 🧱 constante anti-abus
OTP_VALIDITY_MINUTES = 5


class OTPService:
    """
    📲 Gère la génération et la validation des OTP.
    """

    @staticmethod
    def generate_code(length=6):
        return "".join(str(secrets.randbelow(10)) for _ in range(length))

    @classmethod
    def envoyer_otp(cls, user, canal="email"):
        """Génère et log un code OTP pour un utilisateur."""
        # anti-abuse : vérifier le nombre d'OTP récents
        recent_count = VerificationOTP.objects.filter(
            user=user,
            date_envoi__gte=timezone.now() - timedelta(hours=1)
        ).count()

        if recent_count >= MAX_OTP_PER_HOUR:
            raise Exception("Trop de demandes de code OTP. Réessayez plus tard.")

        code = cls.generate_code()
        otp = VerificationOTP.objects.create(
            user=user,
            canal=canal,
            cible=user.email if canal == "email" else user.phone,
            code_otp=code,
            date_expiration=timezone.now() + timedelta(minutes=OTP_VALIDITY_MINUTES),
        )

        # Simulation d’envoi
        LogService.send_otp(otp.cible, code, canal)
        return otp

    @staticmethod
    def verifier_otp(user, code):
        """Valide un code OTP."""
        try:
            otp = VerificationOTP.objects.filter(
                user=user,
                code_otp=code,
                utilise=False
            ).latest("date_envoi")
        except VerificationOTP.DoesNotExist:
            return False, "Code OTP invalide."

        if otp.date_expiration < timezone.now():
            return False, "Code expiré."

        otp.utilise = True
        otp.date_utilisation = timezone.now()
        otp.save()
        return True, "Code vérifié avec succès.", otp.canal
