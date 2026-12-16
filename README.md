# PyBot RAG

API de chatbot que utiliza **Retrieval-Augmented Generation (RAG)** para responder a perguntas com base em documentos enviados pelo usuário.

O projeto permite enviar arquivos, extrair e dividir seu conteúdo em trechos (*chunks*), gerar embeddings e armazená-los em um banco vetorial. Durante uma conversa, a pergunta é convertida em embedding e usada para recuperar trechos relevantes, que são enviados ao modelo de linguagem como contexto.

## Funcionalidades

- Upload de documentos nos formatos PDF, DOCX e TXT.
- Extração e divisão do texto em chunks.
- Geração de embeddings com Ollama.
- Armazenamento e busca por similaridade com ChromaDB.
- Geração de respostas com um modelo de linguagem local via Ollama.
- API REST construída com FastAPI.

## Tecnologias

- Python
- FastAPI e Uvicorn
- Ollama
- ChromaDB
- Sentence Transformers (dependência disponível no projeto)
- LangChain Text Splitters
- PyPDF e python-docx

## Pré-requisitos

- Python 3.14 ou superior.
- [uv](https://docs.astral.sh/uv/) para gerenciamento do ambiente e das dependências.
- [Ollama](https://ollama.com/) instalado e em execução.
- Os modelos configurados no projeto disponíveis no Ollama:
  - `llama3.2:3b` — modelo de linguagem.
  - `nomic-embed-text:latest` — modelo de embeddings.

Baixe os modelos com:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

## Instalação e execução

Clone o repositório e entre na pasta:

```bash
git clone https://github.com/eduzx-afk/python-chatbot-rag.git
cd python-chatbot-rag
```

Instale as dependências:

```bash
uv sync
```

Inicie a API:

```bash
uv run python -m pybot
```

Por padrão, a aplicação fica disponível em `http://localhost:8000`.

A documentação interativa da API pode ser acessada em `http://localhost:8000/docs`.

## Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| `POST` | `/upload` | Envia um documento para processamento e armazenamento. |
| `POST` | `/chat` | Envia uma mensagem e recebe uma resposta gerada com o contexto recuperado. |

### Enviar um documento

O endpoint `/upload` recebe um arquivo no campo `file` como `multipart/form-data`.

Exemplo com cURL:

```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@documento.pdf"
```

### Enviar uma mensagem

O endpoint `/chat` recebe um JSON com o campo `msg`.

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"msg": "Sobre o que trata o documento?"}'
```

A resposta inclui o texto gerado, a indicação de uso de contexto (`context_used`) e os nomes dos arquivos recuperados (`sources`).

## Configuração

As configurações ficam em `src/config.py` e podem ser sobrescritas por variáveis de ambiente ou por um arquivo `.env` na raiz do projeto.

| Variável | Valor padrão | Descrição |
|---|---|---|
| `MODEL_NAME` | `llama3.2:3b` | Modelo usado para gerar respostas. |
| `MODEL_URL` | `http://localhost:11434/api/chat` | Endpoint de chat do Ollama. |
| `EMBEDDING_MODEL` | `nomic-embed-text:latest` | Modelo usado para gerar embeddings. |
| `EMBEDDING_URL` | `http://localhost:11434/api/embeddings` | Endpoint de embeddings do Ollama. |
| `CHUNK_SIZE` | `500` | Tamanho dos trechos de texto. |
| `CHUNK_OVERLAP` | `50` | Sobreposição entre trechos consecutivos. |

## Testes

Para executar os testes:

```bash
uv run pytest
```

---
