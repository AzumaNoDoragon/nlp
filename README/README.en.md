# Digital Literacy Bot on Deepfakes

Educational bot developed in **Python** to empower users to identify deepfakes through **critical analysis of visual criteria**.

> **Important note:** This bot does not perform automatic detection. The goal is to develop human critical thinking through the teaching of observable techniques.

---

## Key Features

### Educational Content
- Explanations about **Deepfakes** and **Fake News**
- **Visual literacy** module with 7 analysis criteria:
  - Eyes
  - Mouth and teeth
  - Ears
  - Hair
  - Lighting
  - Background
  - Small details

### Multilingual Support
- 🇧🇷 Português
- 🇺🇸 English
- 🇪🇸 Español

### User Experience
- Intuitive interface with **interactive buttons** (InlineKeyboard)
- Exemplary images with explanatory captions
- Simple navigation with back buttons
- Critical reflection at the end of the module

---

## Quick Start

### Prerequisites
- Python 3.11.9 or higher
- pip

### Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repository>
   cd nlp
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install python-telegram-bot
   ```

5. **Configure your TOKEN:**
   - Create a `config.py` file
   - Add: `TOKEN = "YOUR_TOKEN_HERE"`

6. **Run the bot:**
   ```bash
   python bot.py
   ```

---

## Project Structure

```
nlp/
├── bot.py                 # Main file
├── config.py              # Configuration (TOKEN)
├── orquestrador/
│   └── botFunc.py         # Bot logic
├── idiomas/
│   ├── geral.py           # Shared functions
│   ├── pt.py              # Portuguese
│   ├── en.py              # English
│   └── es.py              # Spanish
├── img/                   # Exemplary images
│   ├── olhos/
│   ├── boca/
│   ├── orelhas/
│   ├── cabelo/
│   ├── iluminacao/
│   ├── fundo/
│   └── detalhes/
└── README.en.md
```

---

## Technologies Used

| Technology | Version |
|-----------|---------|
| Python | 3.11.9 |
| python-telegram-bot | 20.7 |
| Asyncio | Native |
| HTML Parse Mode | Telegram |

**Architecture:** Modular and scalable

---

## About the Project

### Origin
This project integrates **Scientific Initiation** research with a focus on critical digital education.

### Images Used
The images in the literacy module were generated through:
- **Source:** https://thispersondoesnotexist.com
- **Technology:** StyleGAN (NVIDIA, 2018)
- **Characteristics:**
  - Synthetic and free to use
  - Do not represent real people
  - Perfect for educational purposes

### Educational Goal
Develop human critical thinking through observable analysis of visual criteria, without depending exclusively on automatic tools.

---

## Deployment Infrastructure

### Provider: Oracle Cloud (Free Tier)

| Aspect | Details |
|--------|---------|
| **Cost** | Free |
| **OS** | Ubuntu Server 22.04 LTS |
| **CPU** | 1 OCPU |
| **RAM** | ~1 GB |
| **Access** | SSH with private key |

### Security Configuration
- SSH authentication with private key
- Root disabled
- UFW Firewall active:
  - Port 22 (OpenSSH): Allowed
  - Other ports: Blocked

### Management
- **Type:** systemd service (daemon)
- Automatic startup on boot
- Automatic restart on failure
- Background execution

### Deployment Note
Currently, deployment is **manual via SSH**. Updates are made directly on the server.

---

## Limitations

- Does not perform automatic deepfake detection
- Visual criteria may become obsolete with the evolution of techniques
- Some modern deepfakes have imperceptible details to the human eye

---

## Future Extensions

### Short Term
- [ ] User progress persistence
- [ ] Interaction statistics
- [ ] New languages

### Medium Term
- [ ] Integration with automatic detection models
- [ ] Complementary web interface
- [ ] Automated deployment via GitHub CI/CD

### Long Term
- [ ] WhatsApp integration
- [ ] Mobile app
- [ ] Centralized log monitoring
- [ ] Automated backup
- [ ] Reverse proxy (Nginx)

---

## Contributing

Contributions are welcome! Priority areas:

- New visual analysis criteria
- Improvements in educational texts
- New languages
- Architectural refactorings
- Infrastructure improvements

---

## License

This project is licensed under the **MIT License** - see the [LICENSE](./LICENSE) file for complete details.

**Copyright (c) 2026 Gabriel Santos Afini da Silva**

---