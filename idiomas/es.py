APRESENTACAO = "Hola, soy un <b>bot de alfabetización digital sobre deepfakes</b>.\n"

ESCOLHAS = {
    "escolha": "<b>Elige una opción:</b>",
    "deepfake": "¿Qué es un Deepfake?",
    "fakenews": "¿Qué son las Fake News?",
    "letramento": "Deepfake: Aprendizaje de Criterios Visuales",
    "idioma": "🌍 Cambiar idioma",
    "voltar": "⬅️ Volver al menú anterior"
}

DEEPFAKE = (
    "<b>DEEPFAKE</b> es una forma de inteligencia artificial (IA) utilizada para crear imágenes, audios y videos falsos "
    "extremadamente realistas, que muestran a personas diciendo o haciendo cosas que nunca dijeron o hicieron en la realidad."
)

FAKENEWS = (
    "<b>FAKE NEWS</b> son informaciones falsas, inexactas o engañosas, producidas y difundidas de forma intencional "
    "con el objetivo de simular noticias periodísticas reales, manipular la opinión pública, generar polémica "
    "u obtener ventajas financieras o políticas."
)

LETRAMENTO = {
    "inicio": "<b>CRITERIOS VISUALES</b> Aquí explicaré los principales criterios visuales que son fáciles de verificar por humanos, "
        "ya que las herramientas de detección no siempre son precisas. Por ello, la construcción del pensamiento crítico humano "
        "para estos análisis es fundamental.\n",
    "escolha": "Elige qué opción deseas ver:"
}

LET_ESCOLHAS = {
    "olhos": "Ojos",
    "boca": "Boca y dientes",
    "orelhas": "Orejas",
    "cabelo": "Cabello",
    "iluminacao": "Iluminación",
    "fundo": "Fondo",
    "detalhes": "Detalles",
    "conclusao": "Reflexión Crítica Final"
}

CONCLUSAO = (
    "<b>REFLEXIÓN CRÍTICA FINAL</b>: Los criterios presentados a lo largo de este proceso de alfabetización son relevantes "
    "porque ayudan a desarrollar el pensamiento crítico necesario para analizar contenidos visuales de manera más consciente.\n\n"
    "La observación de detalles como ojos, boca, iluminación, fondo y pequeñas incoherencias puede ayudar "
    "a identificar posibles señales de manipulación o generación sintética.\n\n"
    "Sin embargo, es importante destacar que las tecnologías de generación de imágenes y videos están evolucionando rápidamente. "
    "Como consecuencia, tanto los criterios visuales como las herramientas automatizadas de detección pueden volverse obsoletos "
    "en poco tiempo.\n\n"
    "Actualmente, ya existen técnicas capaces de generar contenidos con un nivel de realismo en el que muchos detalles "
    "no son fácilmente perceptibles para el ojo humano.\n\n"
    "Por ello, la alfabetización digital debe entenderse como un proceso continuo que combina pensamiento crítico, "
    "conocimiento actualizado y, siempre que sea posible, el uso consciente de múltiples fuentes y herramientas de verificación."
)

CRITERIOS = {
    "olhos": {
        "text": [
            "<b>OJOS</b>: Observa atentamente la región de los ojos.\n"
            "Los deepfakes pueden presentar brillos extraños, reflejos diferentes entre cada ojo o una dirección de la mirada incoherente.\n"
            "A veces, uno de los ojos puede parecer más vidrioso, desenfocado o con movimiento artificial."
        ],
        "img": [
            ("img/olhos/1.jpg", "Observa cómo los iris presentan formas incoherentes y reflejos diferentes."),
            ("img/olhos/2.jpg", "Observa cómo los ojos están desenfocados y carecen de nitidez natural.")
        ]
    },
    "boca": {
        "text": [
            "<b>BOCA Y DIENTES</b>: Presta atención a la boca y los dientes.\n"
            "Dientes excesivamente perfectos, demasiado alineados o con formas irregulares son señales comunes de manipulación."
        ],
        "img": [
            ("img/boca/1.jpeg", "Observa cómo los dientes parecen fusionarse entre sí."),
            ("img/boca/2.jpg", "Nota la combinación de desenfoque, fusión y brillos incoherentes en los dientes.")
        ]
    },
    "orelhas": {
        "text": [
            "<b>OREJAS</b>: Observa atentamente las orejas.\n"
            "Pueden presentar formas incompatibles, tamaños diferentes o contornos mal definidos.\n"
            "Pendientes y accesorios pueden aparecer deformados o aparentemente flotando."
        ],
        "img": [
            ("img/orelhas/1.jpg", "Observa la diferencia de forma y tamaño entre las orejas."),
            ("img/orelhas/2.jpeg", "Nota tamaños incoherentes y pendientes que parecen flotar.")
        ]
    },
    "cabelo": {
        "text": [
            "<b>CABELLO</b>: Analiza el cabello.\n"
            "Puede verse borroso, mezclado con el fondo o presentar fallos extraños.\n"
            "La textura del cabello puede cambiar de forma abrupta entre distintas zonas."
        ],
        "img": [
            ("img/cabelo/1.jpg", "Observa el cabello atravesando la gorra y flotando en algunas zonas."),
            ("img/cabelo/2.jpeg", "Nota diferencias de textura y áreas donde el cabello parece flotar.")
        ]
    },
    "iluminacao": {
        "text": [
            "<b>ILUMINACIÓN</b>: Verifica la iluminación del rostro.\n"
            "El rostro puede estar iluminado de manera diferente al fondo.\n"
            "Sombras incoherentes o ausentes pueden indicar generación artificial."
        ],
        "img": [
            ("img/iluminacao/1.jpg", "Observa la iluminación desde varios ángulos e incoherencias en ojos y dientes."),
            ("img/iluminacao/2.jpg", "La iluminación es más uniforme, pero aún faltan sombras naturales, como en el cabello.")
        ]
    },
    "fundo": {
        "text": [
            "<b>FONDO</b>: Observa el fondo de la imagen.\n"
            "Patrones extraños, objetos deformados o repetitivos pueden indicar manipulación."
        ],
        "img": [
            ("img/fundo/1.jpeg", "Observa objetos con patrones repetitivos y deformados."),
            ("img/fundo/2.jpg", "El intento de representar una playa y el cielo resulta en formas extrañas e irreales.")
        ]
    },
    "detalhes": {
        "text": [
            "<b>DETALLES</b>: Busca pequeñas incoherencias.\n"
            "Ropa, gafas, collares o partes del cuerpo pueden aparecer ligeramente distorsionadas."
        ],
        "img": [
            ("img/detalhes/1.jpeg", "Observa cómo los pendientes parecen flotar y fusionarse con las orejas."),
            ("img/detalhes/2.jpeg", "Nota el collar fusionado con la piel y pendientes deformados.")
        ]
    },
    "conclusao": {
        "text": [
            "<b>REFLEXIÓN CRÍTICA FINAL</b>\n\n"
            "Los criterios presentados a lo largo de este proceso de alfabetización mediática son relevantes porque "
            "ayudan a desarrollar el pensamiento crítico necesario para analizar contenidos visuales de manera más consciente.\n\n"
            "La observación de detalles como los ojos, la boca, la iluminación, el fondo y pequeñas incoherencias puede ayudar "
            "a identificar posibles señales de manipulación o generación sintética.\n\n"
            "Sin embargo, es importante destacar que las tecnologías de generación de imágenes y videos están evolucionando "
            "rápidamente. Como consecuencia, tanto los criterios visuales como las herramientas automatizadas de detección "
            "pueden volverse obsoletos en poco tiempo.\n\n"
            "Actualmente, ya existen técnicas capaces de generar contenidos con un nivel de realismo en el que muchos "
            "detalles no son fácilmente perceptibles para el ojo humano.\n\n"
            "Todas las imágenes utilizadas en este contenido de alfabetización mediática fueron generadas a través del sitio "
            "<code>https://thispersondoesnotexist.com/</code>, que utiliza la arquitectura StyleGAN, desarrollada por NVIDIA en 2018. "
            "Las imágenes tienen licencia de uso libre, ya que son completamente sintéticas y no representan a personas reales.\n\n"
            "Por ello, la alfabetización digital debe entenderse como un proceso continuo que combina pensamiento crítico, "
            "conocimiento actualizado y, siempre que sea posible, el uso consciente de múltiples fuentes y herramientas de verificación."
        ],
        "img": []
    }
}