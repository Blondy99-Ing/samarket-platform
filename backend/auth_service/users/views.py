from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny, IsAuthenticated

from .serializers import UtilisateurCreateSerializer, UtilisateurListSerializer
from .services.user_service import UserService

# Services d’authentification
from .services.auth_service import AuthService
from .services.otp_service import OTPService
from .services.session_service import SessionService
from .services.activity_service import ActivityService
from .services.log_service import LogService

from .models.user_model import UtilisateurPlateforme


# ============================================================
# 🧰 Helpers pour uniformiser les réponses
# ============================================================

def success(message, data=None, code=status.HTTP_200_OK):
    return Response({
        "status": "success",
        "message": message,
        "data": data
    }, status=code)


def error(message, code=status.HTTP_400_BAD_REQUEST):
    return Response({
        "status": "error",
        "message": message
    }, status=code)


# ============================================================
# 👤 1️⃣ — Création d’un utilisateur (Inscription)
# ============================================================

class UserCreateAPIView(APIView):
    permission_classes = [AllowAny]
    """
    👤 API pour la création d'un utilisateur SAMarket.
    - URL : POST /api/auth/users/create/
    - Corps attendu :
        {
          "nom": "Toche",
          "prenom": "Loic",
          "email": "loic@example.com",
          "phone": "+237699000111",
          "password": "secret123",
          "pays": "Cameroun",
          "ville": "Douala",
          "photo_profil": "https://exemple.com/avatar.png"
        }
    """

    def post(self, request, *args, **kwargs):
        serializer = UtilisateurCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return error(serializer.errors)

        try:
            utilisateur = UserService.creer_utilisateur(serializer.validated_data)
        except ValidationError as e:
            return error(str(e.detail))
        except Exception as e:
            return error(str(e), code=status.HTTP_500_INTERNAL_SERVER_ERROR)

        # Envoi OTP simulé (logué)
        OTPService.envoyer_otp(utilisateur, canal="email")
        LogService.send_security_alert(utilisateur, "Nouveau compte créé.")

        response_data = UtilisateurListSerializer(utilisateur).data
        return success(
            message="Compte créé avec succès ✅. Un code OTP a été envoyé pour vérification.",
            data=response_data,
            code=status.HTTP_201_CREATED
        )


# ============================================================
# 📋 2️⃣ — Liste des utilisateurs
# ============================================================

class UserListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    """
    📋 API pour la liste des utilisateurs.
    - URL : GET /api/auth/users/
    """

    def get(self, request, *args, **kwargs):
        utilisateurs = UserService.lister_utilisateurs()
        serializer = UtilisateurListSerializer(utilisateurs, many=True)
        return success("Liste des utilisateurs récupérée avec succès.", serializer.data)


# ============================================================
# 🔐 3️⃣ — Connexion utilisateur
# ============================================================

class UserLoginAPIView(APIView):
    permission_classes = [AllowAny]
    """
    🔐 Authentifie un utilisateur via e-mail ou téléphone.
    - URL : POST /api/auth/login/
    - Corps attendu :
        {
          "identifiant": "loic@example.com",
          "password": "secret123"
        }
    """

    def post(self, request, *args, **kwargs):
        identifiant = request.data.get("identifiant")
        password = request.data.get("password")
        ip = request.META.get("REMOTE_ADDR", "127.0.0.1")

        if not identifiant or not password:
            return error("Identifiant et mot de passe sont requis.")

        try:
            user, message = AuthService.connexion(
                identifiant=identifiant,
                mot_de_passe=password,
                ip=ip,
                plateforme="web"
            )

            if not user:
                return error(message)

            return success(message, data={"user_id": str(user.id)})

        except ValidationError as e:
            return error(str(e.detail))
        except Exception as e:
            return error(str(e), code=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ============================================================
# 📲 4️⃣ — Vérification du code OTP
# ============================================================

class OTPVerificationAPIView(APIView):
    permission_classes = [AllowAny]
    """
    📲 Vérifie le code OTP reçu par e-mail/SMS.
    - URL : POST /api/auth/verify-otp/
    - Corps attendu :
        {
          "user_id": "uuid",
          "code": "123456"
        }
    """

    def post(self, request, *args, **kwargs):
        user_id = request.data.get("user_id")
        code = request.data.get("code")

        if not user_id or not code:
            return error("Identifiant utilisateur et code OTP requis.")

        try:
            user = UtilisateurPlateforme.objects.get(id=user_id)
        except UtilisateurPlateforme.DoesNotExist:
            return error("Utilisateur introuvable.")

        result = OTPService.verifier_otp(user, code)
        if not result[0]:
            return error(result[1])

        # An email OTP must not also verify the phone number (and vice versa).
        canal = result[2]
        if canal == "email":
            user.email_verifie = True
        elif canal == "sms":
            user.phone_verifie = True
        user.save()

        ActivityService.enregistrer(user, "Vérification OTP réussie")
        return success("Compte vérifié avec succès.")


# ============================================================
# 🔁 5️⃣ — Renvoi OTP
# ============================================================

class ResendOTPAPIView(APIView):
    permission_classes = [AllowAny]
    """
    🔁 Permet de renvoyer un code OTP (ex: après expiration).
    - URL : POST /api/auth/resend-otp/
    - Corps attendu :
        {
          "user_id": "uuid",
          "canal": "email" | "sms" | "whatsapp"
        }
    """

    def post(self, request, *args, **kwargs):
        user_id = request.data.get("user_id")
        canal = request.data.get("canal", "email")

        try:
            user = UtilisateurPlateforme.objects.get(id=user_id)
        except UtilisateurPlateforme.DoesNotExist:
            return error("Utilisateur introuvable.")

        try:
            otp = OTPService.envoyer_otp(user, canal=canal)
            return success(f"Nouveau code OTP envoyé via {canal}.", {"otp_id": str(otp.id)})
        except Exception as e:
            return error(str(e))


# ============================================================
# 🚪 6️⃣ — Déconnexion
# ============================================================

class UserLogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]
    """
    🚪 Déconnecte un utilisateur en révoquant sa session active.
    - URL : POST /api/auth/logout/
    - Corps attendu :
        {
          "session_id": "uuid"
        }
    """

    def post(self, request, *args, **kwargs):
        session_id = request.data.get("session_id")
        if not session_id:
            return error("Identifiant de session requis.")

        from .models.session_model import SessionUtilisateur
        try:
            session = SessionUtilisateur.objects.get(id=session_id)
        except SessionUtilisateur.DoesNotExist:
            return error("Session introuvable.")

        if str(session.user_id) != str(request.user.pk):
            return error("Session non autorisée.", code=status.HTTP_403_FORBIDDEN)

        SessionService.revoquer_session(session)
        ActivityService.enregistrer(session.user, "Déconnexion", ip=session.adresse_ip)
        return success("Déconnexion réussie.")
