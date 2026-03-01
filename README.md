# auto-service-app

Monorepo pentru aplicația **auto-service-app**:
- `services/api` — Django + DRF (JWT auth, RBAC, multi-locație)
- `apps/web` — Next.js (admin/sales)
- `apps/mobile` — Next.js PWA (client/mechanic)
- `infra/docker` — Docker Compose pentru dev (PostgreSQL + servicii)
- `docs` — specificații produs și contract API

## Structură
```text
.
├── apps/
│   ├── mobile/
│   └── web/
├── docs/
│   ├── API_CONTRACT.md
│   └── PRODUCT.md
├── infra/
│   └── docker/
│       └── docker-compose.yml
└── services/
    └── api/
```

## Ce include etapa 1
1. Docker compose de dev (db + api + web + mobile)
2. API JWT (`/api/v1/auth/token/`, `/api/v1/auth/token/refresh/`) + healthcheck (`/api/v1/health`)
3. Modele minime multi-locație: `Company`, `Location`, `UserLocation` + roluri RBAC
4. Seed data inițială
5. Teste de scope pe locație:
   - `SUPER_ADMIN` vede toate locațiile
   - `LOCATION_ADMIN` vede doar locația sa

## Rulare locală
1. Copiază variabilele de mediu:
   ```bash
   cp .env.example .env
   ```
2. Pornește stack-ul:
   ```bash
   docker compose -f infra/docker/docker-compose.yml up --build
   ```
3. Rulează migrare + seed:
   ```bash
   docker compose -f infra/docker/docker-compose.yml run --rm api python manage.py migrate --run-syncdb
   docker compose -f infra/docker/docker-compose.yml run --rm api python manage.py seed_initial_data
   ```
4. Verifică:
   - API health: http://localhost:8000/api/v1/health
   - Web: http://localhost:3000
   - Mobile: http://localhost:3001

## Comenzi test
```bash
docker compose -f infra/docker/docker-compose.yml run --rm api python manage.py test
```

## Utilizatori seed (parolă: `pass1234`)
- `super_admin` (SUPER_ADMIN)
- `location_admin` (LOCATION_ADMIN)
- `mechanic` (MECHANIC)
- `sales` (SALES)
- `customer` (CUSTOMER)
