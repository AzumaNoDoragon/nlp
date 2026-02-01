# Bot de Letramento Digital sobre Deepfakes

Bot desenvolvido em **Python**, utilizando a biblioteca **python-telegram-bot**, com foco em **letramento digital** e **educação crítica**, explicando **critérios visuais para identificação de deepfakes**.  
Possui suporte a **múltiplos idiomas** (PT, EN, ES) e integra minha **pesquisa de Iniciação Científica**.

> **Observação:** o projeto **não realiza detecção automática** de deepfakes. O objetivo é capacitar o usuário a **analisar criticamente** conteúdos visuais.

---

## Funcionalidades

- Seleção de idioma
- Explicação conceitual sobre:
  - Deepfakes
  - Fake News
- Módulo de **letramento visual**, com critérios como:
  - Olhos
  - Boca e dentes
  - Orelhas
  - Cabelo
  - Iluminação
  - Fundo
  - Pequenos detalhes
- Envio de **imagens exemplificativas** com legendas explicativas
- Navegação por **botões interativos** (InlineKeyboard)
- Botões de **voltar** (menu e idioma)
- Estrutura **modular**, organizada por idioma
- Conclusão com **reflexão crítica**

---

## Como Executar

1. Clone o repositório
2. Crie e ative um ambiente virtual (recomendado):
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
3. Instale as dependências:
   ```bash
   pip install python-telegram-bot
4. Configure o `TOKEN` do bot no arquivo `config.py`
   ```bash
   TOKEN = "SEU_TOKEN_AQUI"
5. Execute:
   ```bash
   python bot.py

---

## Tecnologias Utilizadas

- **Python (v3.11.9)**
- **python-telegram-bot (v20.7)**
- Async/Await (asyncio)
- HTML parse mode (Telegram)
- Arquitetura modular

---

## Estrutura do Projeto
```
    .
    ├── bot.py
    ├── config.py
    ├── orquestrador/
    │ └── botFunc.py
    ├── idiomas/
    │ ├── geral.py
    │ ├── pt.py
    │ ├── en.py
    │ └── es.py
    ├── img/
    │ ├── olhos/
    │ ├── boca/
    │ ├── orelhas/
    │ ├── cabelo/
    │ ├── iluminacao/
    │ ├── fundo/
    │ └── detalhes/
    └── README.md
```

---

## Idiomas Suportados

- 🇧🇷 Português
- 🇺🇸 English
- 🇪🇸 Español

A troca de idioma é dinâmica e persiste durante a sessão do usuário.

---

## Objetivo Educacional

O bot tem como objetivo desenvolver senso crítico humano, ensinando critérios visuais observáveis para análise de imagens potencialmente falsas, sem depender exclusivamente de ferramentas automáticas.
As imagens utilizadas no módulo de letramento foram geradas a partir do site
https://thispersondoesnotexist.com
, que utiliza StyleGAN, tecnologia desenvolvida pela NVIDIA (2018).

- As imagens são sintéticas
- De uso livre
- Não representam pessoas reais

---

## Limitações

- Não realiza detecção automática de deepfakes.
- Critérios visuais podem se tornar obsoletos com a evolução das técnicas de geração.
- Alguns deepfakes modernos apresentam detalhes imperceptíveis ao olho humano.

---

## Possíveis Extensões Futuras

- Integração com modelos de detecção automática
- Persistência de progresso do usuário
- Estatísticas de interação
- Interface Web ou App complementar
- Integração com WhatsApp

---

## Contribuição

Contribuições são bem-vindas, **especialmente para**:
- Novos critérios visuais.
- Melhorias nos textos educacionais.
- Novos idiomas.
- Refatorações arquiteturais.