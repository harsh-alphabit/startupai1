"""
PythonAnywhere WSGI configuration file.

Copy the contents of this file into the WSGI configuration file on PythonAnywhere:
  Dashboard → Web tab → Code section → WSGI configuration file

Replace 'yourusername' with your actual PythonAnywhere username.
"""

import os
import sys

# ─── Path to your project on PythonAnywhere ───
# Replace 'yourusername' with your PythonAnywhere username
project_path = '/home/yourusername/startup'
if project_path not in sys.path:
    sys.path.insert(0, project_path)

# ─── Environment variables for production ───
os.environ['DJANGO_SETTINGS_MODULE'] = 'startup.settings'
os.environ['DJANGO_DEBUG'] = 'False'

# Generate a real secret key and paste it here:
# python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
os.environ['DJANGO_SECRET_KEY'] = 'CHANGE-ME-to-a-real-secret-key'

# ─── MySQL Database on PythonAnywhere ───
# PythonAnywhere gives you a MySQL database named: yourusername$startup
# Host is: yourusername.mysql.pythonanywhere-services.com
os.environ['DB_NAME'] = 'yourusername$startup'
os.environ['DB_USER'] = 'yourusername'
os.environ['DB_PASSWORD'] = 'your-mysql-password'
os.environ['DB_HOST'] = 'yourusername.mysql.pythonanywhere-services.com'
os.environ['DB_PORT'] = '3306'

# ─── Activate virtualenv (if using one) ───
# Uncomment the lines below if you created a virtualenv
# virtualenv_path = '/home/yourusername/.virtualenvs/startup-env'
# activate_this = os.path.join(virtualenv_path, 'bin', 'activate_this.py')
# exec(open(activate_this).read(), {'__file__': activate_this})

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
