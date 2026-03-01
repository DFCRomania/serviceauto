# API CONTRACT (etapa 1)

Base path: `/api/v1`

## Auth
- `POST /api/v1/auth/token/`
- `POST /api/v1/auth/token/refresh/`

## Health
- `GET /api/v1/health`

## Locations
- `GET /api/v1/locations/`
  - SUPER_ADMIN: vede toate locațiile
  - LOCATION_ADMIN/MECHANIC/SALES/CUSTOMER: vede doar locațiile mapate prin `UserLocation`
