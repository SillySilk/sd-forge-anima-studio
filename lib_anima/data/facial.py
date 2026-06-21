"""Cranial/facial archetypes. Ported verbatim from
anima_facial_morphology_synthesizer.html:356-382. Stdlib data only."""

TAXONOMY = {
    "oval_balanced": {
        "name": "Oval / Balanced Canonical",
        "desc": "Proportionate facial thirds, smooth jawline, neutral almond eyes. Highly stable base.",
        "settings": {"faceShape": "oval", "eyeShape": "almond", "cheekbone": 40,
                     "jawline": 45, "eyeSize": 50, "browThick": 50},
    },
    "striking_diamond": {
        "name": "High-Fashion Striking (Diamond)",
        "desc": "Sharp, high cheekbones, angular tapered jawline, intense feline upturned eyes.",
        "settings": {"faceShape": "diamond", "eyeShape": "feline", "cheekbone": 85,
                     "jawline": 75, "eyeSize": 45, "browThick": 65},
    },
    "soft_doe": {
        "name": "Soft Delicate (Round/Doe)",
        "desc": "Soft lateral curves, indistinct jawline, large wide-open ocular cavities.",
        "settings": {"faceShape": "round", "eyeShape": "doe", "cheekbone": 20,
                     "jawline": 15, "eyeSize": 85, "browThick": 40},
    },
    "angular_square": {
        "name": "Angular & Defined (Square)",
        "desc": "Broad, sharp mandible structure, defined cheekbones, slightly downturned heavy-lidded eyes.",
        "settings": {"faceShape": "square", "eyeShape": "downturned", "cheekbone": 60,
                     "jawline": 90, "eyeSize": 40, "browThick": 80},
    },
    "heart_delicate": {
        "name": "Delicate Pointed (Heart)",
        "desc": "Wide temporal span tapering drastically to a sharp, narrow chin. Almond-monolid eyes.",
        "settings": {"faceShape": "heart", "eyeShape": "monolid", "cheekbone": 70,
                     "jawline": 30, "eyeSize": 55, "browThick": 35},
    },
}
