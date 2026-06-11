default: dev-api-server

dev-api-server:
    uv run manage.py runserver 0.0.0.0:7845

dev-web-server:
    cd web && just
