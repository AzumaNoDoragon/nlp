# Bot de Letramento Digital sobre Deepfakes

Bot educacional desenvolvido em **Python** para capacitar usuários a identificar deepfakes através de **análise crítica de critérios visuais**.

> **Nota importante:** Este bot não realiza detecção automática. O objetivo é desenvolver o senso crítico humano através do ensino de técnicas observáveis.

---

## Características Principais

### Conteúdo Educacional
- Explicações sobre **Deepfakes** e **Fake News**
- Módulo de **letramento visual** com 7 critérios de análise:
  - Olhos
  - Boca e dentes
  - Orelhas
  - Cabelo
  - Iluminação
  - Fundo
  - Pequenos detalhes

### Suporte Multilíngue
- 🇧🇷 Português
- 🇺🇸 English
- 🇪🇸 Español

### Experiência do Usuário
- Interface intuitiva com **botões interativos** (InlineKeyboard)
- Imagens exemplificativas com legendas explicativas
- Navegação simples com botões de voltar
- Reflexão crítica ao final do módulo

---

## Início Rápido

### Pré-requisitos
- Python 3.11.9 ou superior
- pip

### Instalação

1. **Clone o repositório:**
   ```bash
   git clone <seu-repositorio>
   cd nlp
   ```

2. **Crie um ambiente virtual:**
   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual:**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

4. **Instale as dependências:**
   ```bash
   pip install python-telegram-bot
   ```

5. **Configure seu TOKEN:**
   - Crie um arquivo `config.py`
   - Adicione: `TOKEN = "SEU_TOKEN_AQUI"`

6. **Execute o bot:**
   ```bash
   python bot.py
   ```

---

## Estrutura do Projeto

```
nlp/
├── bot.py                 # Arquivo principal
├── config.py              # Configurações (TOKEN)
├── orquestrador/
│   └── botFunc.py         # Lógica do bot
├── idiomas/
│   ├── geral.py           # Funções compartilhadas
│   ├── pt.py              # Português
│   ├── en.py              # English
│   └── es.py              # Español
├── img/                   # Imagens exemplificativas
│   ├── olhos/
│   ├── boca/
│   ├── orelhas/
│   ├── cabelo/
│   ├── iluminacao/
│   ├── fundo/
│   └── detalhes/
└── README.pt.md
```

---

## Tecnologias Utilizadas

| Tecnologia | Versão |
|-----------|--------|
| Python | 3.11.9 |
| python-telegram-bot | 20.7 |
| Asyncio | Nativa |
| HTML Parse Mode | Telegram |

**Arquitetura:** Modular e escalável

---

## Sobre o Projeto

### Origem
Este projeto integra pesquisa de **Iniciação Científica** com foco em educação digital crítica.

### Imagens Utilizadas
As imagens do módulo de letramento foram geradas através de:
- **Fonte:** https://thispersondoesnotexist.com
- **Tecnologia:** StyleGAN (NVIDIA, 2018)
- **Características:**
  - Sintéticas e de uso livre
  - Não representam pessoas reais
  - Perfeitas para fins educacionais

### Objetivo Educacional
Desenvolver senso crítico humano através da análise observável de critérios visuais, não dependendo exclusivamente de ferramentas automáticas.

---

## Infraestrutura de Deploy

### Provedor: Oracle Cloud (Free Tier)

| Aspecto | Detalhes |
|--------|----------|
| **Custo** | Gratuito |
| **SO** | Ubuntu Server 22.04 LTS |
| **CPU** | 1 OCPU |
| **RAM** | ~1 GB |
| **Acesso** | SSH com chave privada |

### Configuração de Segurança
- Autenticação SSH com chave privada
- Root desabilitado
- UFW Firewall ativo:
  - Porta 22 (OpenSSH): Liberada
  - Demais portas: Bloqueadas

### Gerenciamento
- **Tipo:** Serviço systemd (daemon)
- Inicialização automática no boot
- Reinício automático em caso de falha
- Execução em segundo plano

### Nota sobre Deploy
Atualmente, o deploy é **manual via SSH**. Atualizações são feitas diretamente no servidor.

---

## Limitações

- Não realiza detecção automática de deepfakes
- Critérios visuais podem se tornar obsoletos com evolução das técnicas
- Alguns deepfakes modernos têm detalhes imperceptíveis ao olho humano

---

## Extensões Futuras

### Curto Prazo
- [ ] Persistência de progresso do usuário
- [ ] Estatísticas de interação
- [ ] Novos idiomas

### Médio Prazo
- [ ] Integração com modelos de detecção automática
- [ ] Interface Web complementar
- [ ] Deploy automatizado via GitHub CI/CD

### Longo Prazo
- [ ] Integração com WhatsApp
- [ ] App mobile
- [ ] Monitoramento centralizado de logs
- [ ] Backup automatizado
- [ ] Proxy reverso (Nginx)

---

## Contribuindo

Contribuições são bem-vindas! Áreas prioritárias:

- Novos critérios visuais de análise
- Melhorias nos textos educacionais
- Novos idiomas
- Refatorações arquiteturais
- Melhorias na infraestrutura

---

## Licença

Este projeto está licenciado sob a **MIT License** - veja o arquivo [LICENSE](./LICENSE) para detalhes completos.

**Copyright (c) 2026 Gabriel Santos Afini da Silva**

---