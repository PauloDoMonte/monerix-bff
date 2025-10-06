# Monerix BFF (Backend For Frontend)

## Visão Geral

O Monerix BFF é um Backend For Frontend construído com FastAPI que segue os princípios da Clean Architecture. Ele serve como uma camada intermediária entre o frontend e os microserviços, agregando dados e fornecendo APIs otimizadas para diferentes versões de telas.

## Arquitetura

### Clean Architecture

O projeto segue a Clean Architecture com as seguintes camadas:

```
app/
├── domain/              # Regras de negócio
│   ├── entities/        # Entidades do domínio
│   ├── repositories/    # Interfaces dos repositórios
│   └── use_cases/       # Casos de uso da aplicação
├── infra/              # Infraestrutura
│   ├── external/       # Clientes de serviços externos
│   ├── repository/     # Implementações dos repositórios
│   └── settings/       # Configurações da aplicação
└── presentation/       # Camada de apresentação
    ├── api/            # Endpoints da API
    │   └── v1/         # Versão 1 da API
    └── schemas/        # Schemas de entrada e saída
```

### Funcionalidades

- **Versionamento de Telas**: Suporte para múltiplas versões de telas (`v1`, `v2`)
- **Agregação de Dados**: Centraliza chamadas para microserviços
- **Clean Architecture**: Separação clara de responsabilidades
- **Health Check**: Monitoramento da saúde da aplicação
- **CORS**: Configurado para múltiplas origens
- **Docker**: Containerização completa

## Endpoints Disponíveis

### Health Check
- `GET /api/v1/health` - Verifica a saúde da aplicação

### Telas
- `GET /api/v1/home?version=v1&user_id=123` - Dados da tela home
- `GET /api/v1/dashboard?version=v1&user_id=123` - Dados do dashboard
- `GET /api/v1/receitas?version=v1&user_id=123` - Dados de receitas
- `GET /api/v1/despesas?version=v1&user_id=123` - Dados de despesas
- `GET /api/v1/investimentos?version=v1&user_id=123` - Dados de investimentos

### Parâmetros
- `version`: Versão da tela (`v1`, `v2`) - padrão: `v1`
- `user_id`: ID do usuário (opcional)

## Configuração

### Variáveis de Ambiente

Copie `.env.example` para `.env` e configure:

```bash
cp .env.example .env
```

### Principais Configurações

```env
MICROSERVICE_BASE_URL=http://localhost:8001  # URL do microserviço principal
CORS_ORIGINS=["http://localhost:3000"]       # Origens permitidas
DEBUG=true                                    # Modo de debug
```

## Instalação e Execução

### Desenvolvimento Local

1. **Instalar dependências:**
```bash
pip install -r requirements.txt
```

2. **Executar aplicação:**
```bash
python main.py
```

3. **Acessar documentação:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Docker

1. **Build e execução:**
```bash
docker-compose up --build
```

2. **Apenas execução:**
```bash
docker-compose up
```

## Versionamento de Telas

O BFF suporta múltiplas versões de telas através do `ScreenVersionManager`:

### V1 (Atual)
- Layout simples e direto
- Dados básicos das telas

### V2 (Futura)
- Layout com widgets customizáveis
- Análises avançadas e insights
- Recomendações personalizadas

### Exemplo de Uso

```python
# Buscar dados da home v1
GET /api/v1/home?version=v1

# Buscar dados da home v2
GET /api/v1/home?version=v2
```

## Integração com Microserviços

### Configuração do Cliente HTTP

O `HttpMicroserviceRepository` gerencia:
- Timeout configurável
- Retry automático
- Health check
- Tratamento de erros

### Adicionando Novos Microserviços

1. Crie uma nova implementação de `MicroserviceRepository`
2. Registre no sistema de injeção de dependência
3. Atualize os casos de uso conforme necessário

## Monitoramento

### Health Check
```bash
curl http://localhost:8000/api/v1/health
```

### Logs
Os logs são enviados para stdout e podem ser coletados pelo Docker.

## Desenvolvimento

### Estrutura de Commits
- `feat:` nova funcionalidade
- `fix:` correção de bug
- `refactor:` refatoração de código
- `docs:` documentação

### Testes
```bash
# Executar testes (quando implementados)
pytest
```

## Próximos Passos

1. **Implementar cache** (Redis/Memcached)
2. **Adicionar testes unitários** e de integração
3. **Implementar autenticação** JWT/OAuth2
4. **Adicionar métricas** (Prometheus)
5. **Implementar rate limiting**
6. **Adicionar logging estruturado**

## Licença

Este projeto está sob licença MIT.