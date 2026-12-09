# Calculadora Python - CI/CD con GitHub Actions y Render

## Endpoints
- `GET /` estado de la API
- `GET /health` comprobación de salud
- `GET /api/calculadora?operacion=sumar&a=8&b=2`
- Operaciones: `sumar`, `restar`, `multiplicar`, `dividir`

## Preparar entorno y probar
```bash
bash scripts/prepare_release.sh
bash scripts/test_release.sh
```

## Flujo CI/CD
- CI: GitHub Actions instala dependencias y ejecuta las pruebas en push y pull request hacia `main`.
- CD: Render queda conectado al repositorio GitHub con Auto-Deploy habilitado. Al recibir un cambio en `main`, Render construye y despliega la nueva versión.
- `render.yaml` describe el entorno web, comando de construcción, comando de inicio, health check y auto-deploy.

## Publicación
```bash
bash scripts/deploy.sh
```
El script envía cambios a `main`; Render debe estar vinculado previamente al repositorio.
