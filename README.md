# simple-rag-project
Un sistema de **Recuperación Aumentada por Generación (RAG)** basado en Python que permite chatear con documentos PDF. La aplicación carga archivos PDF, extrae su contenido, lo almacena en una base de datos vectorial, y utiliza un LLM (modelo de lenguaje) para responder preguntas sobre el documento.

---

### 🛠️ **Stack Técnico**
- **Lenguaje:** Python 3.12+
- **Framework RAG:** LangChain
- **Base de datos vectorial:** ChromaDB (con embeddings de HuggingFace)
- **LLM:** OpenAI (configurable)
- **Carga de PDF:** PyPDF
- **Contenedorización:** Docker + Docker Compose

---

### 📁 **Estructura del Proyecto**

```
documents/
  ├─ domain/           Entidades y excepciones del dominio
  ├─ application/      Casos de uso y puertos (interfaces)
  └─ infrastructure/   Implementaciones concretas y factories

config/
  └─ settings.py      Configuración centralizada (LLM, embeddings, rutas)

main.py               Punto de entrada - interfaz CLI para chatear
```

**Flujo de ejecución:**
1. Usuario ingresa la ruta de un PDF
2. `VectorStoreManagerService` carga el PDF con PyPDF, lo divide en chunks y lo almacena en ChromaDB
3. En cada pregunta del usuario, el servicio recupera los 3 chunks más relevantes
4. El LLM de OpenAI responde basándose solo en el contexto del documento

---

### 🚀 **Cómo ejecutar**

```bash
# Opción 1: Con Docker Compose
docker compose up --build

# Opción 2: Directamente con Python
python main.py
```

**Variables de entorno requeridas:**
- `API_KEY` - API key de OpenAI
- `API_BASE` - URL base de OpenAI
- `MODEL_NAME` - Modelo a usar (ej: gpt-4, gpt-3.5-turbo)

---
