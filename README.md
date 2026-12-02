
# Vivero360 - Sistema de Gestión de Inventario

## 1. Descripción del proyecto

Vivero360 es una aplicación web orientada a la gestión de productos e inventario de un vivero. Permite administrar plantas, semillas, macetas, sustratos y herramientas de jardinería mediante una interfaz web integrada con una API REST.

El proyecto fue desarrollado en el marco de la Guía Práctica de la Semana 14 de la asignatura Desarrollo de Aplicaciones Web de la Facultad de Ingeniería de Sistemas de la Universidad Nacional del Centro del Perú.

La implementación utiliza Docker y Docker Compose para separar el servicio web del servicio de base de datos, incorporando buenas prácticas de seguridad, persistencia de información, monitoreo y escalabilidad.

## 2. Tecnologías utilizadas

- Python 3.11.
- Django 5.2.
- Django REST Framework 3.16.
- PostgreSQL 15 en Docker.
- HTML5, CSS3 y JavaScript.
- Gunicorn.
- WhiteNoise.
- Docker y Docker Compose.
- Git y GitHub.

## 3. Funcionalidades

- Registro de productos.
- Consulta del inventario.
- Actualización de productos.
- Eliminación de registros.
- Búsqueda por nombre.
- Filtrado por categoría.
- Identificación de productos agotados.
- Alertas de stock bajo.
- Indicadores generales del inventario.
- Cálculo del valor total del inventario.
- Verificación de disponibilidad mediante Health Check.
- Persistencia de información.
- Escalado horizontal del servicio web.

## 4. Arquitectura del sistema

El proyecto utiliza dos servicios independientes conectados mediante una red Docker de tipo bridge.

```mermaid
flowchart TD
    A[Navegador del usuario] --> B[Frontend HTML CSS JavaScript]
    B --> C[API REST - Django]
    C --> D[PostgreSQL 15]
    E[Health Check] --> C
    D --> F[Volumen postgres_data]

    subgraph Docker Compose
        C
        D
        E
        F
    end
```

### 4.1. Servicio web

Contenedor encargado de ejecutar Django REST Framework mediante Gunicorn, procesar las solicitudes HTTP y proporcionar la interfaz web del sistema.

### 4.2. Servicio de base de datos

Contenedor PostgreSQL 15 encargado del almacenamiento de los productos registrados.

### 4.3. Red de comunicación

La red vivero_network permite la comunicación entre los servicios web y db utilizando el nombre del servicio como host.

### 4.4. Volumen persistente

El volumen postgres_data conserva la información de PostgreSQL independientemente del ciclo de vida de los contenedores.

## 5. Estructura del proyecto

```text
Vivero360/
├── api/
│   ├── management/
│   │   └── commands/
│   │       └── seed.py
│   ├── migrations/
│   ├── static/
│   │   ├── app.js
│   │   └── style.css
│   ├── templates/
│   │   └── dashboard.html
│   ├── admin.py
│   ├── health.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── product_service/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── manage.py
├── requirements.txt
└── README.md
```

## 6. Requisitos previos

- Python 3.11 o superior.
- Docker Desktop.
- Docker Compose v2.
- Git.
- Visual Studio Code.
- PostgreSQL para ejecución local sin Docker.
- Navegador web.
- Postman o Django REST Framework Browsable API.

## 7. Instalación del proyecto

### 7.1. Clonar el repositorio

```bash
git clone https://github.com/Ittany/VIVERO-360.git
cd VIVERO-360
```

### 7.2. Crear el entorno virtual

```bash
python -m venv .venv
```

Activar el entorno virtual en Git Bash:

```bash
source .venv/Scripts/activate
```

### 7.3. Instalar las dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 7.4. Configurar las variables de entorno

```bash
cp .env.example .env
```

Configurar las siguientes variables en el archivo .env:

```ini
DJANGO_SECRET_KEY=replace-with-a-random-secret
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
POSTGRES_DB=vivero
POSTGRES_USER=postgres
POSTGRES_PASSWORD=replace-with-a-strong-password
DB_HOST=localhost
DB_PORT=5432
```

Los valores de las credenciales deben reemplazarse por los correspondientes al entorno de ejecución.

El archivo .env no debe publicarse en GitHub.

## 8. Ejecución local

Crear previamente la base de datos vivero en PostgreSQL.

```sql
CREATE DATABASE vivero;
```

Ejecutar las migraciones:

```bash
python manage.py migrate
```

Cargar los productos de ejemplo:

```bash
python manage.py seed
```

Crear un usuario administrador, si se requiere:

```bash
python manage.py createsuperuser
```

Iniciar el servidor:

```bash
python manage.py runserver
```

Dirección de acceso:

http://127.0.0.1:8000/

## 9. Contenedorización con Docker

### 9.1. Dockerfile multi-stage

El Dockerfile utiliza dos etapas de construcción:

- Builder: preparación de las dependencias de Python.
- Runtime: instalación de dependencias y ejecución de la aplicación.

Se utiliza python:3.11-slim como imagen base para reducir el tamaño de la imagen.

### 9.2. Usuario no-root

El servicio web se ejecuta mediante un usuario denominado django, evitando la ejecución de la aplicación con privilegios de administrador.

### 9.3. Optimización de dependencias

Se utiliza la opción --no-cache-dir para evitar almacenar archivos innecesarios durante la instalación de paquetes.

El archivo requirements.txt se copia antes del código fuente para aprovechar la caché de construcción de Docker.

### 9.4. Exclusión de archivos

El archivo .dockerignore evita incorporar elementos innecesarios o sensibles en la imagen:

- Entornos virtuales.
- Archivos temporales de Python.
- Repositorio Git.
- Variables de entorno.
- Bases de datos locales.

## 10. Despliegue con Docker Compose

### 10.1. Verificar la instalación

```bash
docker --version
docker compose version
docker info
```

### 10.2. Validar la configuración

```bash
docker compose config --quiet
```

### 10.3. Construir la imagen

```bash
docker compose build
```

### 10.4. Ejecutar las migraciones

```bash
docker compose run --rm web python manage.py migrate
```

### 10.5. Cargar datos de ejemplo

```bash
docker compose run --rm web python manage.py seed
```

### 10.6. Iniciar los servicios

```bash
docker compose up --build
```

Para ejecutar los servicios en segundo plano:

```bash
docker compose up -d --build
```

### 10.7. Verificar los contenedores

```bash
docker compose ps
```

### 10.8. Consultar el puerto asignado

```bash
docker compose port web 8000
```

Docker asigna dinámicamente un puerto disponible al servicio web. Se debe utilizar el puerto obtenido para acceder a la aplicación.

Ejemplo:

```text
http://localhost:35920/
```

El puerto puede variar después de recrear los contenedores.

## 11. Modelo de datos

El modelo Product representa los productos administrados por el sistema.

| Campo | Tipo | Descripción |
|---|---|---|
| id | BigAutoField | Identificador único |
| nombre | CharField | Nombre del producto |
| precio | DecimalField | Precio unitario |
| stock | PositiveIntegerField | Cantidad disponible |
| categoria | CharField | Categoría del producto |

Las categorías disponibles son:

- Plantas.
- Semillas.
- Macetas.
- Sustratos.
- Herramientas.

El precio debe ser mayor o igual a 0.01 y el stock no puede ser negativo.

## 12. Endpoints de la API REST

| Método | Endpoint | Descripción | Estado esperado |
|---|---|---|---|
| GET | / | Interfaz principal | 200 |
| GET | /api/products/ | Listar productos | 200 |
| GET | /api/products/{id}/ | Consultar producto | 200 |
| POST | /api/products/ | Registrar producto | 201 |
| PUT | /api/products/{id}/ | Actualizar producto | 200 |
| PATCH | /api/products/{id}/ | Actualización parcial | 200 |
| DELETE | /api/products/{id}/ | Eliminar producto | 204 |
| GET | /health/ | Verificar disponibilidad | 200 o 503 |
| GET | /admin/ | Administración Django | 200 o redirección |

### 12.1. Registro de un producto

Método POST:

```text
/api/products/
```

Cuerpo de la solicitud:

```json
{
    "nombre": "Lavanda aromática",
    "precio": "18.50",
    "stock": 25,
    "categoria": "Plantas"
}
```

Respuesta esperada: HTTP 201 Created.

### 12.2. Actualización de un producto

Método PUT:

```text
/api/products/9/
```

```json
{
    "nombre": "Lavanda aromática",
    "precio": "20.00",
    "stock": 30,
    "categoria": "Plantas"
}
```

Respuesta esperada: HTTP 200 OK.

### 12.3. Eliminación de un producto

Método DELETE:

```text
/api/products/9/
```

Respuesta esperada: HTTP 204 No Content.

Los identificadores utilizados deben corresponder a productos existentes.

### 12.4. Búsqueda y ordenamiento

Búsqueda por nombre o categoría:

```text
/api/products/?search=Lavanda
```

Ordenamiento ascendente por precio:

```text
/api/products/?ordering=precio
```

Ordenamiento descendente por stock:

```text
/api/products/?ordering=-stock
```

## 13. Health Check

El endpoint /health/ comprueba la disponibilidad de PostgreSQL mediante la ejecución de la consulta SELECT 1.

Cuando la conexión es correcta, retorna HTTP 200:

```json
{
    "status": "healthy",
    "database": "connected",
    "service": "Vivero360"
}
```

Cuando la conexión falla, retorna HTTP 503:

```json
{
    "status": "unhealthy",
    "database": "disconnected",
    "service": "Vivero360"
}
```

El Dockerfile incorpora una comprobación periódica de este endpoint para determinar el estado del contenedor web.

## 14. Monitoreo de contenedores

### 14.1. Logs de ejecución

```bash
docker compose logs web
```

Consultar los últimos 30 registros:

```bash
docker compose logs --tail=30 web
```

Consultar los registros de PostgreSQL:

```bash
docker compose logs db
```

### 14.2. Consumo de recursos

```bash
docker stats
```

Obtener una lectura fija:

```bash
docker stats --no-stream
```

Este comando permite observar:

- Uso del procesador.
- Consumo de memoria RAM.
- Tráfico de red.
- Operaciones de lectura y escritura.
- Cantidad de procesos activos.

## 15. Escalado horizontal

Para ejecutar dos instancias del servicio web:

```bash
docker compose up -d --scale web=2
```

Verificar los contenedores:

```bash
docker compose ps
```

Consultar el puerto de cada instancia:

```bash
docker compose port --index 1 web 8000
docker compose port --index 2 web 8000
```

Las dos instancias utilizan la misma base de datos PostgreSQL, permitiendo acceder a la información desde diferentes contenedores.

Para regresar a una instancia:

```bash
docker compose up -d --scale web=1
```

## 16. Persistencia de información

El servicio PostgreSQL utiliza el volumen postgres_data.

Para verificar la persistencia:

1. Registrar un producto.
2. Reiniciar los contenedores.
3. Consultar nuevamente el inventario.
4. Comprobar que el producto permanece registrado.

Comando de reinicio:

```bash
docker compose restart
```

Consultar los volúmenes:

```bash
docker volume ls
```

Para detener los servicios conservando los datos:

```bash
docker compose down
```

No utilizar docker compose down -v si se desea conservar la información almacenada.

## 17. Buenas prácticas de seguridad

- Ejecución del servicio web con usuario no-root.
- Separación del servicio web y la base de datos.
- Gestión de credenciales mediante variables de entorno.
- Exclusión del archivo .env del repositorio.
- Uso de imágenes ligeras.
- Verificación periódica de disponibilidad.
- Base de datos sin publicación directa de puertos al host.
- Validación de los datos mediante serializers.
- Ejecución mediante Gunicorn.

El proyecto está destinado a un entorno académico y de desarrollo local. La API permite acceso sin autenticación, por lo que antes de un despliegue público se requiere implementar autenticación, autorización, HTTPS y desactivar el modo DEBUG.

## 18. Decisiones técnicas

| Decisión | Justificación |
|---|---|
| Django REST Framework | Facilita la implementación de operaciones CRUD |
| PostgreSQL | Proporciona almacenamiento relacional persistente |
| Docker Compose | Simplifica la administración de servicios |
| Multi-stage build | Separa la construcción de la ejecución |
| Gunicorn | Proporciona un servidor WSGI para Django |
| Usuario no-root | Reduce los privilegios del servicio web |
| Puertos dinámicos | Permiten ejecutar varias instancias web |
| Volumen persistente | Conserva los registros de PostgreSQL |
| Health Check | Permite comprobar la disponibilidad del sistema |
| JavaScript nativo | Evita dependencias adicionales en el frontend |

## 19. Solución de problemas

### Docker no reconocido en la terminal

Reiniciar Visual Studio Code después de instalar Docker Desktop y comprobar:

```bash
docker --version
```

### Servicio web no disponible

Verificar el estado de los contenedores:

```bash
docker compose ps
docker compose logs web
```

### Error de conexión con PostgreSQL

Comprobar las variables de entorno y verificar que el host de la base de datos dentro de Docker sea db.

```bash
docker compose logs db
```

### Puerto de acceso diferente

Consultar el puerto dinámico asignado:

```bash
docker compose port --index 1 web 8000
```

## 20. Repositorio

https://github.com/Ittany/VIVERO-360

## 21. Información académica

- Universidad Nacional del Centro del Perú.
- Facultad de Ingeniería de Sistemas.
- Asignatura: Desarrollo de Aplicaciones Web.
- Unidad II: Desarrollo Web Fullstack.
- Guía práctica: Semana 14.
- Tema: Contenedorización de aplicaciones Django con Docker, Docker Compose, buenas prácticas de seguridad y despliegue local.
- Año: 2026.
