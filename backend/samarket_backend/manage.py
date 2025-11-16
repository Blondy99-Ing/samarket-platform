#!/usr/bin/env python
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

# ============================================================
# ✅ Correction : ajouter le dossier 'backend' au PYTHONPATH
# ============================================================
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(CURRENT_DIR)
sys.path.append(BACKEND_DIR)

# (Optionnel) vérifie que 'auth_service' est bien visible
if os.path.isdir(os.path.join(BACKEND_DIR, "auth_service")):
    print("✅ auth_service visible dans le PYTHONPATH")
else:
    print("⚠️  auth_service introuvable dans", BACKEND_DIR)

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'samarket_backend.settings')
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
