from pathlib import Path
from getpass import getpass
from werkzeug.security import generate_password_hash
from cryptography.fernet import Fernet
import secrets
p=Path('.env')
if p.exists():raise SystemExit('.env existe déjà')
pw=getpass('Mot de passe administrateur (12 caractères minimum) : ')
if len(pw)<12:raise SystemExit('Mot de passe trop court')
p.write_text('SECRET_KEY='+secrets.token_hex(32)+'\nENCRYPTION_KEY='+Fernet.generate_key().decode()+'\nADMIN_USER=admin\nADMIN_HASH='+generate_password_hash(pw)+'\nHTTPS=0\nOLLAMA_MODEL=qwen2.5:3b\n')
print('Configuration créée.')
