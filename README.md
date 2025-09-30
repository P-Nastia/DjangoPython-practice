# Simple MVT
```
py --version
py -m venv .venv
```

## Activate venv
```
.venv\Scripts\activate.bat
python.exe -m pip install --upgrade pip
py -m pip install Django
py

>>>import django
>>>print(django.get_version())
>>>quit()

python -m django --version
mkdir djangomvt
django-admin startproject mysite djangomvt
cd djangomvt
py manage.py runserver 9581

py manage.py startapp categories
py manage.py migrate

py manage.py startapp users


deactivate
```

## Clone Project
```
.venv\Script\activate.bat
pip freeze
pip freeze > requirements.txt
pip install -r requirements.txt


git clone https://github.com/P-Nastia/DjangoPython-practice.git
cd DjangoPython-practice
py -m venv .venv
.venv\Scripts\activate.bat

python.exe -m pip install --upgrade pip
#py -m pip install Django
pip install -r requirements.txt
cd djangomvt
py manage.py runserver 4892
```

## Create model and make migration
```
pip install Pillow (for photos)
py manage.py makemigrations categories
py manage.py migrate
```

## Add superuser
```
py manage.py createsuperuser
admin
123456

```

## Add products and their photos
```
py manage.py startapp products
py manage.py makemigrations products
py manage.py migrate
```