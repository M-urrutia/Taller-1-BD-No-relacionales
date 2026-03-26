# 🚀 CRUD API con Base de Datos Clave-Valor (Dockerizada)

Este proyecto implementa una API REST con operaciones CRUD utilizando una base de datos **NoSQL clave-valor**, persistida en disco mediante `shelve`, y completamente dockerizada.

Además, incluye carga automática de datos desde la API pública Star Wars API (SWAPI) al iniciar el sistema.

---

# 📦 Tecnologías utilizadas

* Python 3.9
* Flask
* Shelve (DB clave-valor)
* Docker & Docker Compose
* Requests (para consumo de API externa)

---

# 🧠 Arquitectura

```text
Cliente → API Flask → Shelve (Key-Value DB en archivo)
                      ↑
                Seed automático desde SWAPI
```

---

# 🗄️ Base de datos

Se utiliza `shelve`, que implementa un almacenamiento persistente tipo:

```text
clave → valor
```

Ejemplo:

```text
person:1 → { datos del personaje }
```

📁 Ubicación en el sistema:

```
/data/data.db
```

Gracias a Docker, esta carpeta está montada como volumen, por lo que los datos **persisten aunque el contenedor se elimine**.

---

# ⚙️ Inicialización automática

Al iniciar la aplicación:

1. Se verifica si la base de datos existe
2. Si no existe:

   * Se consumen datos desde SWAPI
   * Se almacenan automáticamente
3. Si ya existe:

   * No se vuelve a cargar (evita duplicados)

✔ No requiere intervención manual
✔ No necesita endpoint `/fetch`

---

# 🐳 Cómo ejecutar el proyecto

## 1. Clonar o posicionarse en el proyecto

```bash
cd proyecto
```

---

## 2. Crear carpeta de datos

```bash
mkdir data
```

---

## 3. Levantar el sistema

```bash
docker-compose up --build
```

---

## 4. Acceder a la API

```
http://localhost:5000
```

---

# 🧪 Endpoints disponibles

## 🔍 Health check

```http
GET /health
```

Respuesta:

```json
{
  "status": "ok"
}
```

---

## 📥 Obtener todos los elementos

```http
GET /items
```

## 🔎 Obtener un elemento

```http
GET /item/<key>
```

Ejemplo:

```http
GET /item/person:1
```

## 🔎 Obtener un campo de un elemento

```http
GET /item/<key>/<field>
```

Ejemplo:

```http
GET /item/person:1/name
```

---

## ➕ Crear elemento

```http
POST /item
Content-Type: application/json
```

```json
{
  "id": 999,
  "name": "test"
}
```

---

## ✏️ Actualizar elemento

```http
PUT /item/<key>
```

---

## ❌ Eliminar elemento

```http
DELETE /item/<key>
```

---

# 🔑 Estructura de claves

Las claves siguen el formato:

```text
person:<id>
```

Ejemplo:

```text
person:1
person:2
person:999
```

Esto permite organizar los datos como un sistema clave-valor real.

---

# 📁 Estructura del proyecto

```text
proyecto/
│
├── app/
│   └── main.py
├── data/              # Base de datos persistente
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

---

# ⚠️ Consideraciones

* `shelve` no es apto para alta concurrencia
* No es una base distribuida
* Está orientada a proyectos educativos o prototipos

✔ Cumple con el modelo clave-valor requerido
✔ Persistencia en disco
✔ Integración con Docker

---

# 🏁 Conclusión

Este proyecto implementa correctamente:

✔ CRUD completo
✔ Base de datos NoSQL clave-valor
✔ Persistencia mediante volumen Docker
✔ Integración con API externa
✔ Inicialización automática

---

# 👨‍💻 Autor

Maximiliano Urrutia
