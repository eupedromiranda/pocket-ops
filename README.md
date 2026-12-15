# Pocket-Ops

**Portable Offline & Contingency Kit for Operations** — ambiente Linux portátil executado diretamente de um pendrive, projetado para contingência, diagnóstico em campo e anotações locais sem dependência de internet, com assistente LLM rodando localmente via terminal.

## Objetivo
Transformar um pendrive comum em uma estação de trabalho portátil, leve e autônoma para cenários de contingência, manutenção ou locais sem conectividade, reunindo sistema operacional Linux com persistência, inferência local e armazenamento rápido de notas técnicas.

## Principais características
- **Sistema Linux portátil:** inicialização direta via USB em modo live com persistência para manter arquivos, scripts e configurações entre reinicializações.
- **Operação 100% offline:** funciona integralmente sem acesso à internet para consulta local e execução do assistente.
- **IA local no terminal (CLI):** execução offline baseada no modelo **Llama 3.2 1B**, otimizado para baixo consumo de recursos e interação direta em linha de comando.
- **Bloco de notas de campo:** armazenamento local simples e persistente para registrar diagnósticos, comandos, IPs e procedimentos durante atendimentos.

## Arquitetura prevista
```text
pocket-ops/
├── boot/          # Configurações de inicialização e persistência do sistema live
├── llm/           # Runtime local e configurações do modelo Llama 3.2 1B
├── notes/         # Diretório persistente para anotações locais em texto/Markdown
└── scripts/       # Utilitários CLI para inicialização do assistente e manutenção
```

## Requisitos de hardware
- **Armazenamento:** pendrive de **16 GB ou superior** recomendado (8 GB como mínimo para configuração enxuta com persistência reduzida).
- **Compatibilidade:** computador com suporte a boot via USB (BIOS Legacy ou UEFI).
- **Memória RAM:** **8 GB ou mais** recomendados para acomodar o sistema operacional em memória e garantir respostas fluidas do modelo local.

## Roadmap e status
**Status:** Em desenvolvimento.

- [x] Definição da arquitetura base e requisitos de sistema portátil
- [ ] Configuração da imagem Linux leve com persistência em USB
- [ ] Integração do runtime local com Llama 3.2 1B via CLI
- [ ] Script unificado de menu para notas locais e consulta ao assistente
