# 🌍 SAMarket Platform

> [!IMPORTANT]
> **Statut réel : prototype exploratoire, non prêt pour la production.** Ce README contient des fonctionnalités **envisagées** et des choix d'architecture, pas uniquement des fonctions implémentées. Le service d'authentification contient du code métier mais doit faire l'objet d'une revue de sécurité ; plusieurs autres services Django sont principalement des squelettes. L'application Flutter incluse dans ce dépôt est encore le compteur de démonstration généré par Flutter. Ne pas exposer l'API publiquement ni utiliser de données réelles tant que l'authentification, les autorisations, les OTP, les secrets et les tests n'ont pas été corrigés.
>
> **À distinguer de** [SAMarketFrontend](https://github.com/Blondy99-Ing/SAMarketFrontend), dépôt séparé présentant des interfaces Flutter avec des données largement simulées. L'intégration entre les deux dépôts n'est pas démontrée.

![Platform Logo](https://via.placeholder.com/150)  

**SAMarket Platform** est une application moderne qui permet de vendre et acheter des articles d’occasion, proposer des services professionnels, et gérer la location ou vente de biens immobiliers.  
L’objectif est de connecter les vendeurs, acheteurs, prestataires et bailleurs dans une plateforme fluide, intuitive et responsive.

---

## 🧠 Stack Technique

| Partie | Technologie |
|--------|------------|
| Frontend | Flutter (cross-platform mobile) |
| Backend | Django REST Framework (Python) |
| Base de données | PostgreSQL |
| Authentification | JWT / Token-based Auth |
| Déploiement | Docker & CI/CD GitHub Actions *(à venir)* |
| Contrôle de version | Git & GitHub |

---

## 🎨 Fonctionnalités

### 1️⃣ Articles d’occasion
- Publier des articles (vêtements, meubles, télévisions, chaussures…)
- Ajouter jusqu’à 10 photos par article
- Scroller, rechercher par catégorie ou mot-clé
- Contacter directement le vendeur via chat intégré ou téléphone

### 2️⃣ Services professionnels
- Proposer des services (électricien, mécanicien, coiffeur, etc.)
- Système de messagerie pour contacter le prestataire

### 3️⃣ Immobilier
- Publier ou rechercher des maisons à louer ou à vendre
- Contacter les bailleurs et agents immobiliers via chat ou téléphone
- Gestion des terrains, boutiques ou espaces à louer

### 4️⃣ Gestion des utilisateurs
- Création de compte avec email et mot de passe
- Profil utilisateur avec historique des publications
- Sécurité via Django REST Framework et JWT

### 5️⃣ UI/UX
- Application **moderne et intuitive**
- Responsive et compatible toutes tailles d’écran
- Police principale des titres : **Orbitron**

---

## 🧱 Structure du projet


samarket-platform/
│
├── backend/
│   ├── samarket_backend/      ← ⚙️ API Gateway
│   │   ├── manage.py
│   │   ├── samarket_backend/
│   │   │   ├── settings.py
│   │   │   ├── urls.py
│   │   │   └── wsgi.py
│   │   └── ...
│   │
│   ├── auth_service/          ← 🔐 Authentification et utilisateurs
│   │   ├── manage.py
│   │   └── auth_service/
│   │       ├── models.py
│   │       ├── urls.py
│   │       └── views.py
│   │
│   ├── marketplace_service/   ← 🛒 Marché général
│   ├── boutique_service/      ← 🏪 Gestion des boutiques
│   ├── immobilier_service/    ← 🏘️ Vente et location immobilière
│   ├── chat_service/          ← 💬 Messagerie instantanée
│   └── migration_service/     ← 🔄 Outils internes, synchronisation, etc.
│
└── frontend/
    └── samarket_flutter/



---

## 🔀 Branches GitHub

- **main** → branche principale (fusion backend + frontend)  
- **backend** → code Django uniquement  
- **frontend** → code Flutter uniquement  

---

## 🚀 Installation et exécution

### 🐍 Backend (Django)

1. Aller dans le dossier backend :

```bash
cd backend/samarket_backend

#Créer un environnement virtuel :
python -m venv venv
# Sur Windows
venv\Scripts\activate
# Sur Mac/Linux
source venv/bin/activate


#Installer les dépendances :
pip install -r requirements.txt

#Appliquer les migrations
python manage.py migrate

#Lancer le serveur Django :
python manage.py runserver


#Aller dans le dossier frontend :

cd frontend/samarket_flutter


#Installer les packages Flutter :

flutter pub get


#Lancer l’application :

flutter run



#Variables d’environnement
#Créer un fichier .env dans backend/samarket_backend

#Exemple :

SECRET_KEY=ton_secret_django
DEBUG=True
DATABASE_NAME=samarket_db
DATABASE_USER=postgres
DATABASE_PASSWORD=motdepasse
DATABASE_HOST=localhost
DATABASE_PORT=5432

#📂 Déploiement

#La branche main contiendra la fusion du backend et frontend prête pour le déploiement.

#Prévu pour Docker + CI/CD GitHub Actions.

#Serveur backend exposé via API REST pour Flutter.











🧾 Cahier des Charges Littéral – SAMarket Platform (version monétisée et intelligente)
1. 🎯 Contexte Général

SAMarket Platform est une application multi-services, multi-marchés et multi-secteurs conçue pour :

vendre des articles d’occasion ou neufs,

proposer des services professionnels,

gérer et visiter des boutiques en ligne,

publier des offres immobilières (location, vente, terrain, boutiques),

tout en maintenant une sécurité, une fiabilité et une croissance économique durable.

L’objectif est de devenir la plateforme africaine de référence pour le commerce et les services, soutenue par une architecture microservices évolutive et robuste.

2. 🧱 Architecture Globale

L’application est construite autour de plusieurs microservices indépendants, chacun avec sa propre base de données, pour garantir la résilience et la scalabilité :

Microservice	Fonction principale
Auth Service	Gestion des comptes, sécurité, connexions, abonnements et rôles.
Product & Service Service	Gestion des ventes, annonces, produits, et services.
Shop Service	Création et gestion de boutiques en ligne.
Real Estate Service	Gestion des logements, terrains et espaces commerciaux.
Chat Service	Messagerie instantanée entre utilisateurs.
Migration & DB Service	Gestion centralisée des bases et migrations.
Analytics & Billing Service	Suivi des performances, monétisation, recommandations premium.
Frontend Service (Flutter)	Interface utilisateur fluide et responsive.
3. 👤 Gestion des Utilisateurs et Comptes
3.1. Inscription et Authentification

Inscription via email, téléphone, ou réseaux sociaux.

Vérification par OTP (email/SMS).

Authentification par JWT, avec :

Limitation du nombre d’appareils connectés simultanément.

Blocage automatique après plusieurs tentatives de connexion.

Gestion des rôles : utilisateur standard, premium, administrateur, agent commercial.

3.2. Profil Utilisateur

Informations : nom, pays, ville, photo, bio, catégorie d’activité.

Vérification d’identité (badge vérifié ✅).

Historique complet des publications, messages, ventes et achats.

Suivi de la fréquence de contact (combien de fois un utilisateur est sollicité).

4. 💎 Système de Comptes Premium & Monétisation

SAMarket introduit un modèle de revenus intelligent et progressif, basé sur la valeur réelle d’activité des utilisateurs.

4.1. Freemium intelligent

Chaque utilisateur démarre avec un compte gratuit limité, et plus il est actif, plus la plateforme lui propose intelligemment de passer au premium selon :

le nombre de contacts reçus (chat, appels, visites de profil),

le nombre d’annonces créées ou vendues,

la fréquence de publication,

le trafic sur sa boutique,

la popularité de ses services.

4.2. Niveaux d’Abonnement
Niveau	Description	Avantages
Gratuit (Basic)	Pour débutants	Nombre limité d’annonces, 1 boutique max, pas de badge vérifié
Pro (Premium)	Pour vendeurs actifs	Plus d’annonces, 3 boutiques, badge vérifié, mise en avant automatique
Business (Elite)	Pour entreprises	Annonces illimitées, visibilité accrue, statistiques détaillées, priorisation dans les recherches
Agent Immobilier Pro	Pour agences	Publication illimitée de biens, statistiques de visites, badge certifié
Boutique Premium	Pour vendeurs performants	Gestion avancée de la boutique, options marketing et fidélité client
5. 📈 Analytics & Rentabilité Intelligente
5.1. Évaluation Automatique des Activités

Un microservice d’analyse collecte et évalue les données suivantes :

nombre de visites sur les annonces, boutiques et profils,

nombre de discussions reçues,

fréquence de réponse,

nombre de produits vendus ou réservés,

nombre de connexions mensuelles.

Ces données permettent :

de détecter les utilisateurs à fort potentiel commercial,

de leur proposer automatiquement un plan premium adapté,

ou de limiter certaines fonctionnalités (ex. bloquer la publication de nouvelles annonces tant que l’utilisateur ne passe pas en premium).

5.2. Scénarios de monétisation intelligente

Limitation dynamique : si un utilisateur dépasse un seuil (ex. 10 ventes/mois), il doit passer en premium.

Offres personnalisées : système qui propose un plan d’abonnement adapté selon son activité.

Paiement à la performance : possibilité de payer uniquement lorsque certaines actions sont accomplies (ex. mise en avant d’un produit, visibilité régionale).

Publicité interne : permettre aux boutiques premium de promouvoir leurs produits sur la page d’accueil.

Marketplace Ads : vente d’espaces publicitaires à d’autres entreprises (en haut des listes, bannières, stories sponsorisées).

6. 🏪 Module Boutique

Création de boutiques personnalisées (logo, bannière, nom, description, coordonnées).

Catégorisation des boutiques (mode, tech, alimentation, etc.).

Système de notation et d’avis clients.

Possibilité d’activer un badge boutique vérifiée après contrôle de documents.

Statistiques en temps réel : visites, ventes, contacts, taux de conversion.

Notification automatique : “Votre boutique attire beaucoup d’attention ! Passez en Premium pour plus de visibilité.”

7. 🏘️ Module Immobilier

Publication de maisons, appartements, terrains, boutiques à louer/vendre.

Filtres : localisation, prix, type, superficie.

Chat direct avec le bailleur ou agent immobilier.

Abonnement “Pro Immobilier” pour :

publier plusieurs biens à la fois,

obtenir des statistiques de consultation,

avoir un badge d’agence certifiée.

8. 🛍️ Module Articles et Services

Publication d’annonces (jusqu’à 10 photos).

Définition du prix, catégorie, état, localisation.

Section “Services” : permet aux professionnels (mécaniciens, électriciens, coiffeurs, etc.) de proposer leurs prestations.

Classement par popularité et géolocalisation.

Statistiques par annonce : vues, messages, appels.

9. 💬 Chat et Notifications

Messagerie en temps réel (WebSocket).

Indicateurs de lecture, statut en ligne.

Notifications push (mobile/web) :

nouveaux messages,

nouvelles annonces,

promotions et suggestions premium.

Possibilité de bloquer ou signaler un utilisateur.

10. 🗃️ Microservice Migration & Base de Données

Centralise les migrations des schémas de tous les microservices.

Synchronise les changements de structure entre services.

Gère la sauvegarde automatique et la restauration.

Fournit une interface interne d’audit des tables et index.

11. 🧠 Fonctionnalités Futures Possibles

Paiement intégré (Mobile Money, carte, crypto).

Système d’affiliation et de parrainage.

Score de crédibilité utilisateur basé sur ses interactions.

Livraison intégrée (via API avec des transporteurs).

AI Recommandation Engine :

suggestions d’articles similaires,

prédiction de prix du marché,

analyse comportementale des acheteurs.

Programme de fidélité et récompenses.

Tableau de bord admin complet avec :

statistiques globales,

suivi de revenus,

détection de fraude.

12. 🌍 Frontend Flutter

Design épuré, moderne, et fluide.

Police Orbitron pour les titres.

Interface responsive (mobile, tablette, web).

Navigation modulaire : Accueil, Articles, Services, Boutiques, Immobilier, Chat, Profil.

13. 🔐 Sécurité et Conformité

Données chiffrées (AES, JWT).

Audit des connexions.

Journalisation des actions sensibles.

Détection de comportement suspect (IA).

Suppression automatique des comptes frauduleux.















communication des microservices 

                    ┌──────────────────────────┐
                    │  FRONTEND (Flutter)      │
                    │  samarket-app            │
                    └────────────┬─────────────┘
                                 │
                  API Gateway / Reverse Proxy
                                 │
┌────────────────────────────────┼────────────────────────────────┐
│                                │                                │
▼                                ▼                                ▼
AUTH SERVICE               BOUTIQUE SERVICE                IMMOBILIER SERVICE
(Users, Auth, Roles)       (Boutiques, Produits)           (Maisons, Terrains)
Base : auth_db             Base : boutique_db              Base : immo_db
│                          │                              │
│                          │                              │
│        ┌─────────────────┼────────────────┐              │
│        ▼                 ▼                ▼              │
│   CHAT SERVICE       MARKET SERVICE   PAYMENT SERVICE    │
│   (Messages)         (Annonces, Offres) (Paiement/Premium) │
│   Base : chat_db      Base : market_db   Base : pay_db     │
│                                                        │
└────────────────────────────────────────────────────────┘
                  ▼
        MIGRATION / SYNC SERVICE
        (Supervise bases et migrations)


Description fonctionnelle de chaque microservice
🧩 1. Auth Service (auth.samarket.com)

🔐 Gère tout ce qui concerne les comptes utilisateurs et la sécurité.

Rôles principaux :

Création, authentification et vérification des utilisateurs.

Gestion des rôles (user, seller, admin).

Comptes premium (durée, niveau, avantages).

Limitation du nombre d’appareils connectés.

Détection de tentatives de connexion multiples.

Gestion des pays, villes et langues.

Communication avec les autres services via API (user info).

Tables principales :

users (id, name, email, password, phone, verified, country, city, premium_status)

devices (user_id, device_id, last_login)

roles (id, name)

user_roles (user_id, role_id)

sessions (token, expiration, connected_devices)

login_attempts (user_id, timestamp, ip_address)

🧩 2. Boutique Service (boutique.samarket.com)

🏪 Gère les boutiques virtuelles créées par les utilisateurs.

Rôles principaux :

Création de boutiques par utilisateur (owner_id venant du Auth Service).

Publication de produits.

Gestion du stock, des ventes et de la réputation.

Messagerie intégrée entre vendeur et client (intégration Chat Service).

Évaluation automatique pour passage en compte Premium.

Classement par catégorie de boutique.

Tables principales :

boutiques (id, owner_id, name, description, category, verified, premium_required)

produits (id, boutique_id, name, description, price, quantity, images)

ventes (id, produit_id, buyer_id, date, montant)

evaluations (id, boutique_id, note, commentaire)

categories (id, name, description)

🔗 Lien inter-service :

owner_id ← référence à user_id dans Auth Service (pas de clé étrangère réelle).

🧩 3. Immobilier Service (immo.samarket.com)

🏠 Gère les maisons, terrains, boutiques physiques à louer ou vendre.

Rôles principaux :

Publication d’annonces immobilières par bailleurs ou agents.

Recherche filtrée par type, ville, prix, etc.

Contact direct via chat ou appel.

Possibilité de lier à un compte Premium (ex. annonces mises en avant).

Tables principales :

annonces (id, owner_id, type, description, price, location, status, verified)

photos (id, annonce_id, image_url)

favoris (id, annonce_id, user_id)

transactions (id, annonce_id, buyer_id, montant, statut)

🧩 4. Chat Service (chat.samarket.com)

💬 Gère toute la messagerie interne entre les utilisateurs.

Rôles principaux :

Chat en temps réel entre utilisateurs (vendeur ↔ acheteur, bailleur ↔ locataire).

Notifications push via WebSocket.

Historique des messages stocké.

Support d’envoi de fichiers (photo, audio, etc.).

Tables principales :

conversations (id, participant_1, participant_2, last_message, last_timestamp)

messages (id, conversation_id, sender_id, message_text, timestamp, read)

🔗 Référence croisée :

sender_id et participant_x → viennent du Auth Service.

🧩 5. Marketplace / Services (market.samarket.com)

🛍️ Gère la vente d’articles d’occasion et de services.

Rôles principaux :

Publication de produits d’occasion (chaussures, télé, etc.).

Publication de services (électricien, mécanicien, etc.).

Recherche, tri, et mise en avant payante.

Comptage des contacts par produit/service pour détecter les profils Premium.

Tables principales :

articles (id, seller_id, title, description, price, category, image, views, contact_count)

services (id, provider_id, title, description, price, category, contact_count)

categories (id, name)

transactions (id, article_id, buyer_id, date, montant)

boosts (id, article_id, type, start_date, end_date, cost)

💡 Un utilisateur trop sollicité ou trop actif → suggestion automatique de passer à Premium.

🧩 6. Payment Service (pay.samarket.com)

💳 Centralise les paiements et les abonnements premium.

Rôles principaux :

Achat d’abonnements Premium.

Paiement des “boosts” (mise en avant d’annonce, de boutique, etc.).

Gestion des devises (locale et internationale).

Historique des paiements et remboursements.

Tables principales :

payments (id, user_id, service_type, amount, currency, status, date)

subscriptions (id, user_id, plan_type, start_date, end_date, active)

plans (id, name, price, duration, features)

🧩 7. Migration / Sync Service (migrate.samarket.com)

🧱 Supervise les schémas de base de données et leur cohérence.

Rôles principaux :

Exécuter automatiquement les migrations de chaque service.

Maintenir une trace des versions des schémas.

Synchroniser les changements de structure entre environnements.

Émettre des événements de migration réussie ou échouée.

Tables principales :

migrations (id, service_name, version, applied_at, status)

schemas (id, service_name, schema_hash, last_sync)

💰 3️⃣ Monétisation intelligente intégrée
Fonction	Type de revenu
Comptes Premium	Abonnement mensuel ou annuel
Mise en avant d’annonces	Paiement ponctuel
Mise en avant de boutique	Paiement Premium
Frais de transaction	% sur vente via plateforme
Limitation gratuite	Seuils de publication, de messages ou de connexions
Publicités ciblées	Revenus publicitaires par catégorie
Statistiques avancées	Payant pour les vendeurs pros
🚀 4️⃣ Relations inter-microservices (logiques)
Source	Cible	Type de lien	Description
Auth	Boutique	owner_id	L’utilisateur qui possède une boutique
Auth	Market	seller_id, provider_id	L’utilisateur qui vend ou propose un service
Auth	Chat	sender_id, participant_x	Les utilisateurs qui discutent
Auth	Immobilier	owner_id	Le bailleur ou agent immobilier
Payment	Auth	user_id	Le paiement appartient à un utilisateur
Payment	Boutique/Market/Immo	service_type, service_id	Paiement lié à un service donné




Architecture technique – Modèle de données détaillé (Vue 2)
🧩 1️⃣ AUTH SERVICE (auth.samarket.com)

Base : auth_db
Gère les utilisateurs, les rôles, la sécurité et la vérification.

Tables :
users
Champ	Type	Rôle
id	UUID (PK)	Identifiant unique utilisateur
username	String	Nom d’utilisateur
email	String	Email unique
phone	String	Numéro de téléphone
password_hash	String	Mot de passe chiffré
country	String	Pays
city	String	Ville
verified	Boolean	Statut de vérification
premium_status	Enum(free, silver, gold, pro)	Niveau d’abonnement
created_at	DateTime	Date d’inscription
last_login	DateTime	Dernière connexion
devices
Champ	Type	Rôle
id	UUID (PK)	Identifiant du périphérique
user_id	UUID	Lien logique vers users
device_name	String	Nom du périphérique
device_ip	String	IP utilisée
last_seen	DateTime	Dernière activité
active	Boolean	Indique si la session est active
roles
Champ	Type	Rôle
id	UUID	Identifiant du rôle
name	String	ex: user, admin, seller
user_roles
Champ	Type	Rôle
id	UUID	ID
user_id	UUID	Lien utilisateur
role_id	UUID	Lien rôle
login_attempts
Champ	Type	Rôle
id	UUID	Identifiant tentative
user_id	UUID	Utilisateur ciblé
ip_address	String	IP utilisée
timestamp	DateTime	Moment de la tentative
success	Boolean	Si la tentative a réussi
🧩 2️⃣ BOUTIQUE SERVICE (boutique.samarket.com)

Base : boutique_db
Gère les boutiques et produits vendus sur la plateforme.

Tables :
boutiques
Champ	Type	Rôle
id	UUID	Identifiant boutique
owner_id	UUID	ID utilisateur (du Auth Service)
name	String	Nom de la boutique
description	Text	Description
category_id	UUID	Catégorie
verified	Boolean	Vérification
premium_required	Boolean	Si Premium obligatoire
created_at	DateTime	Création
produits
Champ	Type	Rôle
id	UUID	Identifiant produit
boutique_id	UUID	Lien vers la boutique
name	String	Nom produit
description	Text	Détails
price	Decimal	Prix
quantity	Int	Stock
image_url	String	Lien image principale
created_at	DateTime	Création
views	Int	Nombre de vues
contact_count	Int	Nombre de contacts reçus
categories
Champ	Type	Rôle
id	UUID	Identifiant catégorie
name	String	Nom
description	Text	Description
ventes
Champ	Type	Rôle
id	UUID	Vente
produit_id	UUID	Produit vendu
buyer_id	UUID	ID utilisateur acheteur (Auth Service)
date	DateTime	Date de vente
montant	Decimal	Montant total
evaluations
Champ	Type	Rôle
id	UUID	Identifiant
boutique_id	UUID	Boutique notée
user_id	UUID	Utilisateur ayant noté
note	Float	Note sur 5
commentaire	Text	Commentaire
🧩 3️⃣ IMMOBILIER SERVICE (immo.samarket.com)

Base : immo_db
Publie et gère les maisons, terrains, appartements à vendre/louer.

Tables :
annonces
Champ	Type	Rôle
id	UUID	Identifiant annonce
owner_id	UUID	Utilisateur (Auth)
type	Enum(maison, terrain, boutique, studio, etc.)	Type
title	String	Titre
description	Text	Description
price	Decimal	Prix
location	String	Adresse
city	String	Ville
verified	Boolean	Annonce vérifiée
status	Enum(disponible, loué, vendu)	État
contact_count	Int	Nombre de fois contacté
created_at	DateTime	Date création
photos
Champ	Type	Rôle
id	UUID	Identifiant photo
annonce_id	UUID	Lien vers annonce
image_url	String	URL image
favoris
Champ	Type	Rôle
id	UUID	ID
annonce_id	UUID	Annonce mise en favori
user_id	UUID	Utilisateur concerné
transactions
Champ	Type	Rôle
id	UUID	Transaction
annonce_id	UUID	Annonce concernée
buyer_id	UUID	Utilisateur acheteur
montant	Decimal	Montant
date	DateTime	Date transaction
🧩 4️⃣ CHAT SERVICE (chat.samarket.com)

Base : chat_db
Gère la messagerie interne entre utilisateurs.

Tables :
conversations
Champ	Type	Rôle
id	UUID	Conversation
participant_1	UUID	Utilisateur 1
participant_2	UUID	Utilisateur 2
last_message	Text	Dernier message
last_timestamp	DateTime	Date du dernier message
messages
Champ	Type	Rôle
id	UUID	Identifiant message
conversation_id	UUID	Lien vers conversation
sender_id	UUID	Utilisateur émetteur
message_text	Text	Contenu
read	Boolean	Statut lu
timestamp	DateTime	Date
🧩 5️⃣ MARKET SERVICE (market.samarket.com)

Base : market_db
Gère la vente d’articles d’occasion et les services.

Tables :
articles
Champ	Type	Rôle
id	UUID	Produit
seller_id	UUID	Utilisateur vendeur
title	String	Titre
description	Text	Description
price	Decimal	Prix
category_id	UUID	Catégorie
image_url	String	Image principale
contact_count	Int	Fréquence de contact
created_at	DateTime	Création
services
Champ	Type	Rôle
id	UUID	Service
provider_id	UUID	Prestataire
title	String	Nom du service
description	Text	Détail
price	Decimal	Tarif
category_id	UUID	Catégorie
contact_count	Int	Nombre de contacts
boosts
Champ	Type	Rôle
id	UUID	Identifiant
article_id	UUID	Article boosté
type	Enum(boost_home, boost_category, premium)	Type boost
start_date	DateTime	Début
end_date	DateTime	Fin
cost	Decimal	Coût
🧩 6️⃣ PAYMENT SERVICE (pay.samarket.com)

Base : pay_db
Gère tous les paiements et abonnements.

Tables :
plans
Champ	Type	Rôle
id	UUID	Plan
name	String	Nom
price	Decimal	Tarif
duration_days	Int	Durée
features	JSON	Avantages inclus
subscriptions
Champ	Type	Rôle
id	UUID	Abonnement
user_id	UUID	Utilisateur
plan_id	UUID	Plan souscrit
start_date	DateTime	Début
end_date	DateTime	Fin
active	Boolean	Actif ?
payments
Champ	Type	Rôle
id	UUID	Paiement
user_id	UUID	Utilisateur
service_type	String	Ex: boost, subscription, transaction
service_id	UUID	ID du service associé
amount	Decimal	Montant
currency	String	Devise
status	Enum(pending, success, failed)	Statut
created_at	DateTime	Date
🧩 7️⃣ MIGRATION SERVICE (migrate.samarket.com)

Base : migration_db
Supervise les bases et assure la cohérence entre services.

Tables :
migrations
Champ	Type	Rôle
id	UUID	Migration
service_name	String	Service concerné
version	String	Version appliquée
applied_at	DateTime	Date d’application
status	Enum(success, failed)	État
schemas
Champ	Type	Rôle
id	UUID	ID
service_name	String	Nom du service
schema_hash	String	Signature du schéma
last_sync	DateTime	Dernière synchronisation


#service auth_microservice
auth_service/
│
├── manage.py
├── auth_service/
│   ├── settings.py
│   ├── urls.py
│   └── asgi.py
│
└── users/
    ├── __init__.py
    ├── apps.py
    ├── models/
    │   ├── __init__.py
    │   ├── user_model.py          ← modèle principal User
    │   ├── device_model.py        ← gestion des appareils
    │   ├── session_model.py       ← sessions JWT
    │   ├── loginattempt_model.py  ← tentatives de connexion
    │   ├── otp_model.py           ← OTP et vérifications
    │   └── activity_model.py      ← journal des actions
    │
    ├── managers/
    │   ├── __init__.py
    │   └── user_manager.py        ← gestionnaire personnalisé des utilisateurs
    │
    ├── services/
    │   ├── __init__.py
    │   └── security_service.py    ← méthodes de sécurité (blocage, vérif, hash, etc.)
    │
    ├── serializers.py
    ├── views.py
    ├── urls.py
    └── tests/
        ├── __init__.py
        └── test_user_model.py





auth_service/
│
├── users/
│   ├── services/
│   │   ├── auth_service.py           ← logique principale d’authentification
│   │   ├── otp_service.py            ← génération / validation OTP
│   │   ├── device_service.py         ← gestion des appareils
│   │   ├── session_service.py        ← gestion des sessions JWT
│   │   ├── activity_service.py       ← journalisation des actions
│   │   └── log_service.py            ← simulateur de notifications
│   │
│   └── models/                       ← tes modèles existants
│
└── ...
