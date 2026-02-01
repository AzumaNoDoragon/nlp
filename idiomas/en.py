APRESENTACAO = "Hello, I am a <b>digital literacy bot about deepfakes</b>.\n"

ESCOLHAS = {
    "escolha": "<b>Choose an option:</b>",
    "deepfake": "What is a Deepfake",
    "fakenews": "What is Fake News",
    "letramento": "Deepfake: Learning Visual Criteria",
    "idioma": "🌍 Change language",
    "voltar": "⬅️ Return to previous menu"
}

DEEPFAKE = (
    "<b>DEEPFAKE</b> is a form of artificial intelligence (AI) used to create fake images, audio, and videos "
    "that are extremely realistic, showing people saying or doing things they never actually said or did."
)

FAKENEWS = (
    "<b>FAKE NEWS</b> are false, inaccurate, or misleading pieces of information, deliberately produced and spread "
    "to simulate real journalistic news, manipulate public opinion, cause controversy, or obtain financial or political advantages."
)

LETRAMENTO = {
    "inicio": "<b>VISUAL CRITERIA</b> Here I will explain the main visual criteria that are easy for humans to verify, "
        "since detection tools are not always accurate. Therefore, building human critical thinking for these analyses is essential.\n",
    "escolha": "Choose which option you want to see:"
}

LET_ESCOLHAS = {
    "olhos": "Eyes",
    "boca": "Mouth and teeth",
    "orelhas": "Ears",
    "cabelo": "Hair",
    "iluminacao": "Lighting",
    "fundo": "Background",
    "detalhes": "Details",
    "conclusao": "Final Critical Reflection"
}

CRITERIOS = {
    "olhos": {
        "text": [
            "<b>EYES</b>: Look closely at the eye region.\n"
            "Deepfakes may show unusual shine, different reflections between each eye, or inconsistent gaze direction.\n"
            "Sometimes one eye may appear more glazed, blurred, or artificially moving."
        ],
        "img": [
            ("img/olhos/1.jpg", "Observe how the irises show inconsistent shapes and reflections."),
            ("img/olhos/2.jpg", "Notice how the eyes appear blurred and lack natural sharpness.")
        ]
    },
    "boca": {
        "text": [
            "<b>MOUTH AND TEETH</b>: Pay attention to the mouth and teeth.\n"
            "Excessively perfect teeth, overly aligned shapes, or irregular forms are common signs of manipulation."
        ],
        "img": [
            ("img/boca/1.jpeg", "Notice how the teeth appear to merge together."),
            ("img/boca/2.jpg", "Observe the combination of blur, fusion, and inconsistent highlights on the teeth.")
        ]
    },
    "orelhas": {
        "text": [
            "<b>EARS</b>: Observe the ears carefully.\n"
            "They may have incompatible shapes, different sizes, or poorly defined contours.\n"
            "Earrings and accessories may appear deformed or seemingly floating."
        ],
        "img": [
            ("img/orelhas/1.jpg", "Observe the difference in shape and size between the ears."),
            ("img/orelhas/2.jpeg", "Notice inconsistent size and earrings that appear to float.")
        ]
    },
    "cabelo": {
        "text": [
            "<b>HAIR</b>: Analyze the hair.\n"
            "It may appear blurred, mixed with the background, or show strange gaps.\n"
            "Hair texture may change abruptly across different areas."
        ],
        "img": [
            ("img/cabelo/1.jpg", "Notice the hair passing through the cap and floating in some areas."),
            ("img/cabelo/2.jpeg", "Observe texture differences and areas where the hair appears to float.")
        ]
    },
    "iluminacao": {
        "text": [
            "<b>LIGHTING</b>: Check the facial lighting.\n"
            "The face may be lit differently from the background.\n"
            "Inconsistent or missing shadows may indicate artificial generation."
        ],
        "img": [
            ("img/iluminacao/1.jpg", "Notice lighting coming from multiple angles and inconsistencies in the eyes and teeth."),
            ("img/iluminacao/2.jpg", "The lighting is more uniform, but natural shadows are still missing, such as in the hair.")
        ]
    },
    "fundo": {
        "text": [
            "<b>BACKGROUND</b>: Pay attention to the image background.\n"
            "Strange patterns, deformed objects, or repetitive elements may indicate manipulation."
        ],
        "img": [
            ("img/fundo/1.jpeg", "Observe objects with repetitive and deformed patterns."),
            ("img/fundo/2.jpg", "The attempt to represent a beach and sky results in strange and unrealistic shapes.")
        ]
    },
    "detalhes": {
        "text": [
            "<b>DETAILS</b>: Look for small inconsistencies.\n"
            "Clothing, glasses, necklaces, or body parts may appear slightly distorted."
        ],
        "img": [
            ("img/detalhes/1.jpeg", "Notice how the earrings appear to float and merge with the ears."),
            ("img/detalhes/2.jpeg", "Observe the necklace fused to the skin and deformed earrings.")
        ]
    },
    "conclusao": {
        "text": [
            "<b>FINAL CRITICAL REFLECTION</b>\n\n"
            "The criteria presented throughout this media literacy process are relevant because they help develop "
            "the critical thinking necessary to analyze visual content more consciously.\n\n"
            "Observing details such as eyes, mouth, lighting, background, and small inconsistencies can assist "
            "in identifying possible signs of manipulation or synthetic generation.\n\n"
            "However, it is important to emphasize that image and video generation technologies are evolving rapidly. "
            "As a result, both visual criteria and automated detection tools may become obsolete in a short period of time.\n\n"
            "Currently, there are already techniques capable of generating content with a level of realism in which many "
            "details are not easily perceptible to the human eye.\n\n"
            "All images used in this media literacy content were generated through the website "
            "<code>https://thispersondoesnotexist.com/</code>, which uses the StyleGAN architecture developed by NVIDIA in 2018. "
            "These images are licensed for free use, as they are fully synthetic and do not represent real individuals.\n\n"
            "Therefore, digital literacy should be understood as a continuous process that combines critical thinking, "
            "up-to-date knowledge, and, whenever possible, the conscious use of multiple sources and verification tools."
        ],
        "img": []
    }
}