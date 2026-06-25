# DEPLOY_CHECKLIST.md

## Checklist técnico de preparação para deploy

Preencha o status com: OK, PENDENTE ou NÃO APLICÁVEL.

| Nº | Item | Status | Evidência |
|---:|---|---|---|
| 1 | Projeto possui estrutura organizada |  |  |
| 2 | `requirements.txt` atualizado |  |  |
| 3 | API executa localmente com Uvicorn |  |  |
| 4 | Rota `/health` disponível |  |  |
| 5 | Endpoint `/predict` disponível |  |  |
| 6 | Modelo treinado salvo em `models/` |  |  |
| 7 | `model_registry.json` disponível |  |  |
| 8 | `.gitignore` protege arquivos sensíveis |  |  |
| 9 | `.env.example` criado sem segredos reais |  |  |
| 10 | Logs básicos previstos |  |  |
| 11 | Testes automatizados previstos |  |  |
| 12 | README possui instruções de execução |  |  |
| 13 | Comando de start definido |  |  |
| 14 | Riscos de segurança identificados |  |  |
| 15 | Limitações de cloud/custo identificadas |  |  |

## Comando local sugerido


```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000
```

## Observações

Este checklist prepara o projeto para a próxima etapa: containerização com Docker.
