

---

 💻 Desafios DIO — Microsoft Certification Challenge AI-102

Repositório destinado aos projetos e desafios práticos desenvolvidos no **Bootcamp Microsoft Certification Challenge AI-102**, promovido pela [DIO (Digital Innovation One)](https://web.dio.me).  
Aqui são reunidos os experimentos e soluções criadas com **Azure AI**, **Cognitive Services** e **Machine Learning**, com foco em aplicações práticas de inteligência artificial.

---

## 📘 Projeto em Destaque: Tradutor de Artigos Técnicos com Azure AI

### 🎯 Objetivo
Desenvolver uma solução de **tradução automática de artigos técnicos** utilizando os serviços do **Azure AI Translator**, com foco em:
- **Precisão terminológica** (preservar termos técnicos);
- **Contexto de domínio técnico** (como redes neurais, datasets, etc.);
- **Facilidade de acesso** a conteúdos especializados em diferentes idiomas.

---

## 🧠 Tecnologias Utilizadas

| Categoria | Ferramenta |
|------------|-------------|
| Linguagem | Python 3.10+ |
| Framework Web | Flask |
| Serviços de Nuvem | Azure Translator, Azure Cognitive Services |
| DevOps | Docker, GitHub Actions |
| Testes | Pytest |

---

## 🧩 Estrutura do Projeto

```

azureai-translator/
├── app/
│   ├── main.py               # API Flask principal
│   ├── translator.py         # Integração com Azure Translator
│   ├── tm_db.py              # Glossário técnico interno
│   ├── utils.py              # Funções auxiliares
│   └── glossary.csv          # Base de termos técnicos
├── tests/
│   └── test_translate.py     # Teste unitário com mock
├── .github/workflows/ci.yml  # Pipeline de CI
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env.example

````

---

## ⚙️ Configuração do Ambiente

1️⃣ Clonar o Repositório
```bash
git clone https://github.com/Anderson-S-Silva/Desafios-DIO.git
cd Desafios-DIO/azureai-translator
````

### 2️⃣ Criar o arquivo `.env`

Baseie-se no modelo `.env.example`:

```bash
AZURE_KEY=seu_token_aqui
AZURE_ENDPOINT=https://api.cognitive.microsofttranslator.com/
AZURE_REGION=brazilsouth
```

### 3️⃣ Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Executar a API

```bash
python app/main.py
```

A API subirá localmente em:

```
http://127.0.0.1:5000
```

---

## 🌐 Exemplo de Uso

### Usando `curl`:

```bash
curl -X POST http://127.0.0.1:5000/translate \
     -H "Content-Type: application/json" \
     -d "{\"text\":\"machine learning models are powerful\", \"to\":\"pt\"}"
```

**Retorno esperado:**

```json
{
  "translated_text": "os modelos de aprendizado de máquina são poderosos"
}
```

---

## 🧪 Testes Automatizados

Para rodar os testes unitários:

```bash
pytest
```

---

## 🐳 Executar com Docker

```bash
docker-compose up --build
```

---

## 📜 Licença

Este projeto é distribuído sob a licença MIT.
Feito com 💙 por [Anderson S. Silva](https://github.com/Anderson-S-Silva) — Desafios DIO / Microsoft Certification AI-102.
