"""Female anatomical archetypes + posture dynamics. Ported verbatim from
anima_female_anatomy_synthesizer.html:399-493. The `sliders`/`metrics` fields
are retained for a possible later visual pass. Stdlib data only."""

ANATOMY_TAXONOMY = {
    "slim": {
        "name": "Slim / Thin / Petite", "tag": "SLIM",
        "summary": "Narrow shoulders, flat stomach, slender limbs, and a delicate anatomical frame with minimal muscle tone.",
        "tags": ["slim", "petite", "slender", "narrow shoulders", "flat chest", "slender thighs"],
        "prose": "A petite geometric structure presenting narrow shoulders, a flat abdomen, and elongated slender limbs. The spatial footprint is delicate and highly constrained.",
        "sliders": {"shoulder": 30, "bust": 25, "waist": 40, "hip": 40, "limb": 75, "tissue": 15},
        "metrics": {"l2": "10.12", "drift": "0.012", "similarity": "0.965", "scale": "0.312", "sampler": "er_sde", "scheduler": "Simple", "steps": "35 steps"},
    },
    "average": {
        "name": "Average / Balanced", "tag": "AVERAGE",
        "summary": "Proportional, medium frame representing an everyday body structure. Softly contoured but neutral.",
        "tags": ["average build", "natural body", "medium breasts", "proportional shoulders"],
        "prose": "A balanced anatomical frame showcasing a proportional torso, neutral shoulder width, and naturally shaped hip vectors.",
        "sliders": {"shoulder": 45, "bust": 50, "waist": 50, "hip": 52, "limb": 55, "tissue": 40},
        "metrics": {"l2": "10.32", "drift": "0.022", "similarity": "0.962", "scale": "0.320", "sampler": "euler_a", "scheduler": "Simple", "steps": "40 steps"},
    },
    "athletic": {
        "name": "Athletic / Toned", "tag": "ATHLETIC",
        "summary": "Highly toned limbs, strong core, defined abdominals, and a lean, powerful frame.",
        "tags": ["athletic female", "toned", "defined abs", "toned arms", "strong thighs"],
        "prose": "A lean, powerful biomechanical frame with highly visible structural mechanics, rigid posture, and pronounced core stability.",
        "sliders": {"shoulder": 55, "bust": 40, "waist": 35, "hip": 50, "limb": 60, "tissue": 20},
        "metrics": {"l2": "10.45", "drift": "0.045", "similarity": "0.958", "scale": "0.332", "sampler": "euler_a", "scheduler": "Simple", "steps": "45 steps"},
    },
    "curvy": {
        "name": "Curvy", "tag": "CURVY",
        "summary": "Prominent bust-to-waist and hip-to-waist ratio. Narrow waist paired with wider hips.",
        "tags": ["curvy", "wide hips", "small waist", "big breasts"],
        "prose": "A sharply defined silhouette displaying an extreme transition from a contracted narrow waist out to broad, rounded hip contours.",
        "sliders": {"shoulder": 40, "bust": 70, "waist": 30, "hip": 75, "limb": 55, "tissue": 45},
        "metrics": {"l2": "10.60", "drift": "0.054", "similarity": "0.955", "scale": "0.340", "sampler": "euler_a", "scheduler": "Simple", "steps": "45 steps"},
    },
    "curvaceous": {
        "name": "Curvaceous", "tag": "CURVACEOUS",
        "summary": "Soft, elongated hourglass curves. Focuses on elegant modeling angles and slender torso lines.",
        "tags": ["curvaceous", "hourglass", "slender waist", "elegant posture"],
        "prose": "An elongated structural geometry tracing soft, sweeping hourglass lines. The torso transitions are gradual and refined.",
        "sliders": {"shoulder": 45, "bust": 60, "waist": 35, "hip": 70, "limb": 65, "tissue": 35},
        "metrics": {"l2": "10.65", "drift": "0.062", "similarity": "0.957", "scale": "0.345", "sampler": "euler_a", "scheduler": "Simple", "steps": "45 steps"},
    },
    "voluptuous": {
        "name": "Voluptuous", "tag": "VOLUPTUOUS",
        "summary": "Fuller overall figure with rounded thighs, full bust, wide hips, and plump proportions.",
        "tags": ["voluptuous", "plump", "full bust", "full hips", "thick thighs", "soft belly"],
        "prose": "A high-volume topography displaying pronounced subcutaneous depth, thick thighs, and heavy, soft transitions across the midsection.",
        "sliders": {"shoulder": 50, "bust": 85, "waist": 45, "hip": 85, "limb": 50, "tissue": 65},
        "metrics": {"l2": "10.82", "drift": "0.078", "similarity": "0.952", "scale": "0.355", "sampler": "dpmpp_2m_sde_gpu", "scheduler": "beta57", "steps": "50 steps"},
    },
    "rubinesque": {
        "name": "Rubinesque", "tag": "RUBINESQUE",
        "summary": "Substantial, fleshy build with heavy limbs, natural abdominal curves, and deep soft contours.",
        "tags": ["rubinesque", "chubby", "heavy thighs", "thick arms", "soft rounded belly"],
        "prose": "A substantial, mass-heavy build exhibiting maximum volume across the torso and limbs, forming deep natural tissue folds and a broad, fleshy foundation.",
        "sliders": {"shoulder": 55, "bust": 90, "waist": 60, "hip": 95, "limb": 45, "tissue": 85},
        "metrics": {"l2": "11.10", "drift": "0.095", "similarity": "0.945", "scale": "0.370", "sampler": "dpmpp_2m_sde_gpu", "scheduler": "beta57", "steps": "50 steps"},
    },
}

POSTURE_DYNAMICS = {
    "none": {"prose": "", "tags": [], "tilt": 0},
    "symmetrical": {
        "prose": "The figure stands in perfect bilateral symmetry, distributing mass perfectly evenly down the central plumb line.",
        "tags": ["symmetrical pose", "balanced posture", "straight posture"],
        "tilt": 0,
    },
    "contrapposto": {
        "prose": "Weight is shifted onto a single primary leg in a classic contrapposto, tilting the pelvic axis and causing an opposing downward slant in the shoulder line.",
        "tags": ["contrapposto", "weight shift", "asymmetrical posture", "hip tilted"],
        "tilt": 8,
    },
    "elongated_tension": {
        "prose": "The torso is fully stretched in high-tension articulation, arching the spine and elongating the distance between the ribcage and pelvis.",
        "tags": ["elongated posture", "high-tension pose", "arched back", "stretching"],
        "tilt": 4,
    },
    "dynamic_twist": {
        "prose": "The upper thoracic region rotates aggressively against the axis of the hips, generating clear torsional strain across the core.",
        "tags": ["twisting pose", "looking over shoulder", "torso twist", "dynamic angle"],
        "tilt": 12,
    },
    "slouched_compressed": {
        "prose": "The skeletal structure relaxes into a slouched compression, shortening the torso and allowing natural abdominal tissue to fold and overlap.",
        "tags": ["slouched posture", "relaxed pose", "compressed torso", "hunched"],
        "tilt": -6,
    },
}
