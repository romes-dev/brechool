# Guia de Instalação do Django

## Pré-requisitos
- Python 3.x instalado
- pip (gerenciador de pacotes do Python)

## Passo a Passo

1. Criar ambiente virtual
```bash
python -m venv venv
```

2. Ativar ambiente virtual
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Instalar Django
```bash
pip install django
pip install -r requirements.txt
```

4. Verificar instalação
```bash
python -m django --version
```

5. Criar novo projeto
```bash
django-admin startproject meuprojeto
```
6. Criar um app
```python manage.py startapp store```

6. Testar servidor
```bash
cd meuprojeto
python manage.py runserver
```

Acesse http://127.0.0.1:8000/ para verificar se a instalação foi bem-sucedida.