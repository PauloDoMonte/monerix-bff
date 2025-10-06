# ============================
# Etapa 1 — Build do projeto
# ============================
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS builder

WORKDIR /app

# Define cache do uv em diretório que podemos montar
ENV UV_CACHE_DIR=/app/.cache/uv

# Copia lockfile e pyproject para instalar dependências antes do código
COPY pyproject.toml uv.lock ./

# Instala dependências (sem instalar o projeto)
RUN --mount=type=cache,target=$UV_CACHE_DIR \
    uv sync --frozen --no-install-project

# Copia o restante do código
COPY . .

# Instala o projeto
RUN --mount=type=cache,target=$UV_CACHE_DIR \
    uv sync --frozen

# ============================
# Etapa 2 — Runner final
# ============================
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS runner

WORKDIR /app

# Cria usuário não-root com home válido
RUN addgroup --system --gid 1001 appuser && \
    adduser --system --uid 1001 --home /home/appuser --ingroup appuser appuser

# Copia arquivos necessários do builder
COPY --from=builder /app /app

# Define cache do uv no home do usuário
ENV UV_CACHE_DIR=/home/appuser/.cache/uv
RUN mkdir -p $UV_CACHE_DIR && chown -R appuser:appuser $UV_CACHE_DIR

# Define usuário não-root
USER appuser

# Porta padrão da aplicação
EXPOSE 8000

# Reset do entrypoint
ENTRYPOINT []

# Rodando aplicação
CMD ["sh", "-c", "uv run uvicorn main:app --host 0.0.0.0 --port 8000"]
