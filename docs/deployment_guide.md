# Guía de Despliegue y Configuración Final

Esta guía detalla los pasos manuales necesarios para llevar la aplicación `hotel-suite` a producción en AWS.

## 1. Configuración de Secretos (GitHub Actions)

Para que el pipeline de CI/CD funcione, necesitas configurar los siguientes secretos en tu repositorio de GitHub (Settings -> Secrets and variables -> Actions).

| Nombre | Descripción | Ejemplo |
|--------|-------------|---------|
| `AWS_ACCESS_KEY_ID` | ID de clave de acceso de usuario IAM con permisos de Admin/Deploy | `AKIA...` |
| `AWS_SECRET_ACCESS_KEY` | Clave secreta de acceso AWS | `wJalr...` |
| `DOCKER_USERNAME` | Usuario de Docker Hub | `miusuario` |
| `DOCKER_PASSWORD` | Token o contraseña de Docker Hub | `dckr_pat_...` |

### Script de Ayuda
Hemos creado un script en `infra/scripts/setup_secrets.sh` que utiliza el CLI de GitHub (`gh`) para configurar esto automáticamente si lo tienes instalado.

## 2. Aprovisionamiento de Infraestructura (Terraform)

Terraform creará la VPC, el clúster EKS y la base de datos RDS.

### Prerrequisitos
- Tener [Terraform instalado](https://developer.hashicorp.com/terraform/downloads).
- Tener credenciales de AWS configuradas localmente (`aws configure`) o variables de entorno (`AWS_ACCESS_KEY_ID`, etc.).

### Pasos
1. Navegar al directorio:
   ```bash
   cd infra/terraform
   ```
2. Inicializar Terraform (descarga plugins):
   ```bash
   terraform init
   ```
3. Ver el plan de ejecución (qué se va a crear):
   ```bash
   terraform plan
   ```
4. Aplicar los cambios (esto costará dinero en AWS):
   ```bash
   terraform apply
   ```
   *Escribe `yes` cuando se te solicite.*

5. **Importante**: Al finalizar, Terraform mostrará `cluster_endpoint` y `db_endpoint`. Guárdalos.

## 3. Configuración de Kubernetes

Una vez creada la infraestructura, necesitas configurar `kubectl` para conectar con tu nuevo clúster EKS.

```bash
aws eks update-kubeconfig --region us-east-1 --name hotel-suite-cluster
```

Luego, aplica los manifiestos (o deja que el CI/CD lo haga):
```bash
./infra/scripts/deploy.sh
```

## 4. Configuración DNS

El Ingress Controller creará un Load Balancer en AWS (ALB o Classic ELB).

1. Obtén la dirección del Load Balancer:
   ```bash
   kubectl get ingress
   ```
   Busca la columna `ADDRESS` (ej. `k8s-default-hotelsui-....us-east-1.elb.amazonaws.com`).

2. Ve a tu proveedor de dominio (GoDaddy, Namecheap, Route53).
3. Crea registros CNAME:
   - `api.hotel-suite.com` -> `[Dirección del Load Balancer]`
   - `admin.hotel-suite.com` -> `[Dirección del Load Balancer]`

¡Listo! Tu aplicación debería estar accesible en unos minutos.
