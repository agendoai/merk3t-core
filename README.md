# M4RK3T-core

Modular data processing and analytics engine.

## Stack inicial
- Python 3.12
- FastAPI
- PostgreSQL com TimescaleDB
- Redis
- Docker Compose

## Estrutura
```
backend/
  app/
    routes/
infrastructure/
models/
datasets/
scripts/
```

## Executar localmente

1. Copie `.env.example` para `.env`.
2. Ajuste as credenciais locais, se necessário.
3. Inicie os serviços:

```bash
docker compose -f infrastructure/docker-compose.yml up --build -d
```

4. Verifique a API:

```bash
curl http://localhost:8000/api/v1/health
```

Documentação interativa: http://localhost:8000/docs

## Segurança
Não versione o arquivo `.env`, tokens, senhas ou chaves de API. O arquivo `.env.example` contém apenas valores de desenvolvimento demonstrativos. Não use essas credenciais em produção.

## Escopo da primeira etapa
Esta etapa entrega a base de infraestrutura e o endpoint de saúde. A integração com provedores de dados financeiros e os modelos de IA serão implementados em componentes posteriores, após validar esta base.
