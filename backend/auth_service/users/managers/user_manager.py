from django.contrib.auth.models import BaseUserManager

class GestionnaireUtilisateur(BaseUserManager):
    """
    🧩 Gestionnaire personnalisé pour le modèle Utilisateur.
    Permet de créer des comptes utilisateurs et super-utilisateurs
    avec email ou téléphone comme identifiant unique.
    """

    def creer_utilisateur(self, email=None, telephone=None, mot_de_passe=None, **autres_champs):
        """
        Crée et retourne un utilisateur classique.
        - Email ou téléphone obligatoire.
        - Le mot de passe est automatiquement haché.
        """
        if not email and not telephone:
            raise ValueError("Un email ou un numéro de téléphone est requis pour créer un compte.")

        email = self.normalize_email(email) if email else None
        utilisateur = self.model(email=email, telephone=telephone, **autres_champs)
        utilisateur.set_password(mot_de_passe)
        utilisateur.save(using=self._db)
        return utilisateur

    def creer_superutilisateur(self, email, mot_de_passe=None, **autres_champs):
        """
        Crée un administrateur avec les droits complets.
        """
        autres_champs.setdefault('est_staff', True)
        autres_champs.setdefault('est_superutilisateur', True)
        autres_champs.setdefault('statut_actif', True)

        return self.creer_utilisateur(email=email, mot_de_passe=mot_de_passe, **autres_champs)
