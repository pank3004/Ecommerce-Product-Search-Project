CATEGORY_MAP = {
    "shirt": [
        "shirts", "formal shirts", "casual shirts", "shirts,tops&tshirts"
    ],

    "t-shirt": [
        "tshirts", "tops & tshirts", "shirts,tops&tshirts, tshirts"
    ],

    "tshirts": [
        "tshirts", "tops & tshirts", "shirts,tops&tshirts, t-shirt, tshirts"
    ],

    "saree": ["sarees"],

    "kurta": ["kurtas", "kurta pyjama sets", "kurta suit sets"],
    "kurti": ["kurtas & kurtis", "kurtis & tunics", "tops & tunics"],

    "dress": ["dresses", "dresses & frocks", "dresses & gowns"],

    "jumpsuit": [
        "jumpsuits & playsuits",
        "jumpsuit & playsuits",
        "jumpsuits &playsuits"
    ],

    "jacket": [
        "jackets", "jackets & coats", "jackets & shrugs", "ethnic jackets"
    ],

    "sweatshirt": [
        "sweatshirt & hoodies",
        "sweatshirts & hoodie",
        "sweatshirts & hoodies"
    ],

    "jeans": ["jeans", "jeans & jeggings"],

    "trousers": ["trousers & pants", "pants"],

    "skirt": ["skirts", "skirt", "skirts & ghagras"],
    "shoes": ["shoe, soes"], 


    "sandals": ["sandals", "flat sandals", "heeled sandals", "casual sandals"],

    "sports_shoes": ["sports shoes", "sports&outdoor shoes"],

    "formal_shoes": ["formal shoes"],

    "sneakers": ["sneakers"],

    "nightwear": [
        "nightshirts&nighties",
        "nightshirts & nighti",
        "night & lounge wear sets"
    ],
}


def normalize_category(raw_category: str | None) -> str | None:
    if not raw_category:
        return None

    raw = raw_category.strip().lower()

    for canonical, variants in CATEGORY_MAP.items():
        if raw == canonical:
            return canonical
        for v in variants:
            if raw == v.lower():
                return canonical

    # fallback: keep cleaned raw
    return raw
