#!/bin/bash
# Script para configurar secretos de GitHub usando 'gh' CLI

if ! command -v gh &> /dev/null; then
    echo "Error: GitHub CLI ('gh') no está instalado."
    echo "Por favor instálalo o configura los secretos manualmente en la web."
    exit 1
fi

echo "Configurando secretos para el repositorio actual..."

read -p "AWS Access Key ID: " aws_key
gh secret set AWS_ACCESS_KEY_ID --body "$aws_key"

read -s -p "AWS Secret Access Key: " aws_secret
echo ""
gh secret set AWS_SECRET_ACCESS_KEY --body "$aws_secret"

read -p "Docker Username: " docker_user
gh secret set DOCKER_USERNAME --body "$docker_user"

read -s -p "Docker Password: " docker_pass
echo ""
gh secret set DOCKER_PASSWORD --body "$docker_pass"

echo "¡Secretos configurados correctamente!"
