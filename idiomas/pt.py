APRESENTACAO = "Olá, sou um bot de <b>letramento digital sobre deepfake</b>.\n"

ESCOLHAS = {
    "escolha": "<b>Escolha uma opção:</b>",
    "deepfake": "O que é Deepfake",
    "fakenews": "O que é Fake News",
    "letramento": "Deepfake: Aprendizado de critérios visuais",
    "idioma": "🌍 Trocar idioma",
    "voltar": "⬅️ Voltar ao menu anterior"
}

DEEPFAKE = (
    "<b>DEEPFAKE</b> é uma forma de inteligência artificial (IA) utilizada para criar imagens, áudios e vídeos falsos, "
    "porém extremamente realistas, que mostram pessoas dizendo ou fazendo coisas que nunca disseram ou fizeram na realidade"
)

FAKENEWS = (
    "<b>FAKE NEWS</b> (notícias falsas, em inglês) são informações falsas, imprecisas ou enganosas, produzidas e disseminadas propositalmente"
    ", com o objetivo de simular notícias jornalísticas reais, manipular a opinião pública, causar polêmica ou obter vantagens financeiras e políticas."
)

LETRAMENTO = {
    "inicio": "<b>CRITÉRIOS VISUAIS</b> Aqui vou ensinar os principais criterios visuais que são de facil verificação por humanos, pois nem sempre as ferramentas"
        "de detecção são precisas, com isso, a construção do senso criticio humano para essas analises são imprescindiveis.\n",
    "escolha": "Escolha qual opção deseja ver:"
}

LET_ESCOLHAS = {
    "olhos": "Olhos",
    "boca": "Boca e dentes",
    "orelhas": "Orelhas",
    "cabelo": "Cabelo",
    "iluminacao": "Iluminação",
    "fundo": "Fundo",
    "detalhes": "Detalhes",
    "conclusao": "Reflexão Crítica Final"
}

CRITERIOS = {
    "olhos": {
        "text": [
            "<b>OLHOS</b>: Olhe atentamente para a região dos olhos.\n"
            "Deepfakes podem apresentar brilho estranho, reflexos diferentes entre um olho e outro ou direção do olhar incoerente.\n"
            "Às vezes, um dos olhos parece mais vidrado, desfocado ou com movimento artificial."
        ],
        "img": [
            ("img/olhos/1.jpg", "Observe como as íris apresentam formatos incoerentes e reflexos diferentes."),
            ("img/olhos/2.jpg", "Observe como os olhos estão desfocados e sem nitidez natural.")
        ]
    },
    "boca": {
        "text": [
            "<b>BOCA E DENTES</b>: Repare na boca e nos dentes.\n"
            "Dentes excessivamente perfeitos, alinhados demais ou com formatos irregulares são sinais comuns de manipulação."
        ],
        "img": [
            ("img/boca/1.jpeg", "Observe como os dentes parecem se fundir entre si."),
            ("img/boca/2.jpg", "Note a combinação de desfoque, fusão e brilhos incoerentes nos dentes.")
        ]
    },
    "orelhas": {
        "text": [
            "<b>ORELHAS</b>: Observe atentamente as orelhas.\n"
            "Elas podem apresentar formatos incompatíveis, tamanhos diferentes ou contornos mal definidos.\n"
            "Brincos e acessórios podem aparecer deformados ou aparentemente flutuando."
        ],
        "img": [
            ("img/orelhas/1.jpg", "Observe a diferença de formato e tamanho entre as orelhas."),
            ("img/orelhas/2.jpeg", "Note o tamanho incoerente e brincos aparentando flutuar.")
        ]
    },
    "cabelo": {
        "text": [
            "<b>CABELO</b>: Analise o cabelo.\n"
            "Ele pode parecer borrado, misturado ao fundo ou apresentar falhas estranhas.\n"
            "A textura do cabelo pode mudar de forma abrupta entre regiões."
        ],
        "img": [
            ("img/cabelo/1.jpg", "Observe o cabelo atravessando o boné e flutuando em algumas partes."),
            ("img/cabelo/2.jpeg", "Note a diferença de textura e áreas onde o cabelo parece flutuar.")
        ]
    },
    "iluminacao": {
        "text": [
            "<b>ILUMINAÇÃO</b>: Verifique a iluminação do rosto.\n"
            "O rosto pode estar iluminado de forma diferente do fundo.\n"
            "Sombras incoerentes ou ausentes podem indicar geração artificial."
        ],
        "img": [
            ("img/iluminacao/1.jpg", "Observe a iluminação vindo de vários ângulos e incoerências nos olhos e dentes."),
            ("img/iluminacao/2.jpg", "A iluminação é mais uniforme, mas ainda faltam sombras naturais, como no cabelo.")
        ]
    },
    "fundo": {
        "text": [
            "<b>FUNDO</b>: Repare no fundo da imagem.\n"
            "Padrões estranhos, objetos deformados ou repetitivos podem indicar manipulação."
        ],
        "img": [
            ("img/fundo/1.jpeg", "Observe objetos com padrões repetitivos e deformados."),
            ("img/fundo/2.jpg", "A tentativa de representar uma praia e céu resulta em formas estranhas e irreais.")
        ]
    },
    "detalhes": {
        "text": [
            "<b>DETALHES</b>: Busque pequenas incoerências.\n"
            "Roupas, óculos, colares ou partes do corpo podem aparecer levemente distorcidos."
        ],
        "img": [
            ("img/detalhes/1.jpeg", "Observe como os brincos parecem flutuar e se fundir às orelhas."),
            ("img/detalhes/2.jpeg", "Note o colar fundido à pele e brincos deformados.")
        ]
    },
    "conclusao": {
        "text": [
            "<b>REFLEXÃO CRÍTICA FINAL</b>\n\n"
            "Os critérios apresentados ao longo deste letramento são relevantes porque auxiliam no desenvolvimento "
            "do senso crítico necessário para analisar conteúdos visuais de forma mais consciente.\n\n"
            "A observação de detalhes como olhos, boca, iluminação, fundo e pequenas incoerências pode ajudar "
            "na identificação de possíveis sinais de manipulação ou geração sintética.\n\n"
            "No entanto, é importante destacar que as tecnologias de geração de imagens e vídeos estão evoluindo "
            "rapidamente. Como consequência, tanto critérios visuais quanto ferramentas automatizadas de detecção "
            "podem se tornar obsoletos em pouco tempo.\n\n"
            "Atualmente, já existem técnicas capazes de gerar conteúdos com um nível de realismo em que muitos "
            "detalhes não são facilmente perceptíveis ao olho humano.\n\n"
            "Todas as imagens utilizadas neste letramento foram geradas por meio do site "
            "<code>https://thispersondoesnotexist.com/</code>, que utiliza a arquitetura StyleGAN, desenvolvida pela NVIDIA em 2018. "
            "As imagens possuem licença livre de uso, por serem totalmente sintéticas e não representarem pessoas reais.\n\n"
            "Por isso, o letramento digital deve ser entendido como um processo contínuo, que combina senso crítico, "
            "conhecimento atualizado e, sempre que possível, o uso consciente de múltiplas fontes e ferramentas de verificação."
        ],
        "img": []
    }
}