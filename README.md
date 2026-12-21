# CIDEPINT Service Portal

**Vue 3 · Flask · PostgreSQL · SQLAlchemy · OpenLayers · Chart.js**

Researchers and companies can find a laboratory service, locate the institution on a map and submit a request. Institution staff use the Flask dashboard to manage the catalog, reply to questions and update request status.

[Run the backend](admin/README.md) · [Start the portal](portal/README.md)

![CIDEPINT dashboard with demo data showing request volume by institution, the five most requested services and average resolution times](docs/images/statistics.png)

## Try a request

1. Sign in as `john@example.org` with the password set during [database setup](admin/README.md#demo-database).
2. Open **Buscar servicios**, search for `Algebra` and choose **Visualizar** on the **Matematica** result.
3. Select **Solicitar servicio**, enter a description and submit without an attachment. The confirmation shows the request ID and its initial status, `inicial`.
4. Open **Ver Solicitudes** to check the status or add a note.

## How it works

The [Vue portal](portal/src/router/index.js) calls the [Flask API](admin/src/web/api) with JWTs for personal requests. The [staff dashboard](admin/src/web/controllers/services_requests.py) uses server-side sessions and institution permissions. Both use the same [request model](admin/src/core/service_requests/service_request.py), so status updates and messages appear in the same record.

The [statistics queries](admin/src/core/service_requests/__init__.py) calculate average resolution time from requests marked `finalizada`, keeping open requests out of the ranking.

## Team

Gastón Alejandro Amantea · Ramiro Gutiérrez Paulos · Ignacio Javier Mariano · Nicolás Panico
