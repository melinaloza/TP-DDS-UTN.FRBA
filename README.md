# 🐾 Mascotas Perdidas

Trabajo práctico de la materia **Diseño de Sistemas - UTN FRBA**, realizado en el 2026.

Es una aplicación web para ayudar a reunir perros y gatos perdidos con sus familias. Funciona como una red social: quien perdió una mascota o encontró una puede publicar un aviso con fotos y ubicación, buscar avisos por zona en una lista o en un mapa, y comentar. Un servicio de IA identifica mascotas parecidas entre las publicaciones.

<img width="1299" height="916" alt="image" src="https://github.com/user-attachments/assets/073f28f4-8276-4b6b-a7ee-850b9e1b6823" />
<img width="1218" height="930" alt="image" src="https://github.com/user-attachments/assets/18571c0a-d4ca-4681-a141-344922936009" />
<img width="1128" height="924" alt="image" src="https://github.com/user-attachments/assets/936ed194-4d5f-43a0-a43f-6c71114c5fd5" />
<img width="1403" height="892" alt="image" src="https://github.com/user-attachments/assets/754e4bfa-e648-48b2-9b83-81f342ab27e7" />



## Funcionalidades

- Registro, confirmación por mail e inicio de sesión con JWT.
- Publicación de mascotas perdidas o encontradas con fotos y ubicación en el mapa.
- Búsqueda por zona, tipo de animal, situación y fecha, con vista de lista y de mapa.
- Búsqueda de mascotas similares con IA.
- Comentarios, notificaciones y mensajes entre usuarios.
- Cierre de avisos, cartel con código QR para imprimir y panel de administración.

## Tecnologías

| Parte | Stack |
|---|---|
| **Frontend** | React 19, Vite, React Router, Leaflet, Google Maps |
| **Backend** | Java 17, Spring Boot 3.5, Spring Data JPA, PostgreSQL 17, Flyway, Docker |
| **IA** | Python 3.12, FastAPI, ONNX Runtime: detecta al perro o gato en la foto (RF-DETR) y compara *embeddings* para encontrar coincidencias |

## Integrantes

<table align="center">
  <tr>
    <td align="center" width="150"><h1>🧑‍💻</h1><b>Melina<br>Loza Flores</b></td>
    <td align="center" width="150"><h1>🧑‍💻</h1><b>Santiago<br>Dopazo</b></td>
    <td align="center" width="150"><h1>🧑‍💻</h1><b>Julián<br>Fajardo</b></td>
    <td align="center" width="150"><h1>🧑‍💻</h1><b>Gastón<br>Ramírez</b></td>
    <td align="center" width="150"><h1>🧑‍💻</h1><b>Aylén<br>Chalco</b></td>
  </tr>
</table>


## Estructura del repositorio

```
├── frontend/   Aplicación web (React + Vite)
├── backend/    API REST (Spring Boot + PostgreSQL)
└── ia/         Servicio de identificación de mascotas (Python + FastAPI)
```

Cada carpeta tiene su propio README con los pasos para ejecutarla en local:
[frontend](frontend/README.md) · [backend](backend/README.md) · [ia](ia/README.md)

## Ejecutar en local (resumen)

1. **Backend:** seguí [backend/README.md](backend/README.md) para crear la base de datos y levantar Spring Boot en el puerto 8080.
2. **IA:** seguí [ia/README.md](ia/README.md) y levantá la API con `uvicorn Controller.api:app --app-dir src` (puerto 8000). El backend la encuentra en `PYTHON_API_BASE_URL`.
3. **Frontend:**
   ```sh
   cd frontend
   yarn install --frozen-lockfile
   yarn dev
   ```
   Abrí [localhost:5173](http://localhost:5173).

## Créditos

El servicio de identificación de mascotas ([`ia/`](ia/)) proviene de [julienf04/pet-identification](https://github.com/julienf04/pet-identification), de Julian Fajardo, bajo [licencia MIT](ia/LICENSE).
