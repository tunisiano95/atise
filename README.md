# MailPilot AI — prototype économique

Python 3.11+, un seul utilisateur, stockage SQLite. Ne pas exposer directement le serveur de développement à Internet.

## Installation
1. `python -m venv .venv` puis activer l’environnement (`.venv\Scripts\activate` sous Windows ou `source .venv/bin/activate` sous Linux).
2. `pip install -r requirements.txt`
3. `python setup.py` (crée le compte admin et les clés locales).
4. Installer Ollama depuis https://ollama.com puis `ollama pull qwen2.5:3b`. Alternative : ajouter `GEMINI_API_KEY=...` dans .env (les contenus sont alors transmis à Google ; vérifier confidentialité et tarifs).
5. `python app.py` puis ouvrir http://localhost:8000. Le processus doit rester actif pour la synchronisation toutes les cinq minutes.

## Messageries
Utiliser des mots de passe d’application lorsque disponibles, jamais le mot de passe principal. IMAP TLS 993 et SMTP STARTTLS 587. Gmail, Yahoo et iCloud sont préconfigurés, sous réserve des paramètres du compte. OVH et autres fournisseurs peuvent exiger des ports différents. Outlook/Microsoft 365 requiert généralement OAuth2 : cette version ne l’implémente pas, donc ne pas considérer Outlook comme opérationnel. Les comptes sont déconnectables ; les messages déjà importés restent en base. Les 50 derniers messages de la boîte de réception sont examinés à chaque cycle. Les pièces jointes et dossiers envoyés ne sont pas analysés.

## Fonctionnement
Les propositions IA et échéances sont à vérifier. Les tâches peuvent être corrigées ou clôturées manuellement. Rappels J-2, J-1, J et retard, dans le tableau de bord. Notifications navigateur expérimentales uniquement lorsque la page reste ouverte et si le navigateur les accepte ; pas de push iOS en arrière-plan. Aucun envoi sans bouton de validation. Un envoi incertain doit être vérifié manuellement. Pas de relance automatique ni de résumé quotidien programmé dans cette version.

## Avant transmission
Installer sur une machine dédiée ou un serveur privé, configurer HTTPS, un serveur WSGI de production et un worker séparé (le worker intégré ne démarre que via python app.py), limiter les tentatives de connexion, sauvegarder et protéger la base et les clés, définir une politique de conservation et vérifier les exigences RGPD. Les corps de mails sont stockés en clair dans SQLite ; les mots de passe d’application sont chiffrés. Ne jamais publier .env ni la base sur GitHub. Les comptes sont mono-utilisateur, pas d’isolation multi-utilisateur. Les intégrations réelles et la sécurité de production restent à tester.
