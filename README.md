<!-- # Docker: Optimize, Persist, Observe

## Project Overview
A Python web application containerized using Docker best practices for multi-stage builds, persistent storage, and observability.

## Objectives Completed ✅

### 1. Multi-Stage Build Optimization
| Image Version | Size | Status |
|---------------|------|--------|
| Naive (Single-Stage) | ~400MB | ❌ Large |
| Optimized (Multi-Stage) | ~65MB | ✅ Small |

**Result:** Image reduced by ~85%!

### 2. Persistent Storage with Volumes
- Logs saved in named Docker volume
- Logs survive container restart/delete
- Stored outside container filesystem

### 3. Bind Mount for Log Inspection
- Host directory mapped to container
- Real-time log visibility on host machine
- `/app/logs` → `./logs`

### 4. Observability via Logs
Both methods work:
- `docker logs [container-name]` ✅
- `cat ./logs/app.log` ✅

## Bonus Features
- [x] Non-root user execution (security)
- [x] Health check endpoint (`/health`)
- [x] Proper `.dockerignore` setup
- [x] Docker Compose orchestration

## Commands Reference

```bash
# Build optimized image
docker build -t myapp:optimized -f Dockerfile.optimized .

# Build naive image
docker build -t myapp:naive -f Dockerfile.naive .

# Check sizes
docker images myapp

# Run with Docker Compose
docker compose up -d

# View logs
docker logs docker-demo-app
cat ./logs/app.log

# Check health status
docker compose ps -->