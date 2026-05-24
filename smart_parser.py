import re

from rapidfuzz import fuzz


# =====================================================
# PARAMETER KEYWORDS
# =====================================================

PARAMETER_KEYWORDS = {

    "N": [
        "nitrogen",
        "available nitrogen",
        "n value",
        "n"
    ],

    "P": [
        "phosphorus",
        "p2o5",
        "phosphate",
        "p"
    ],

    "K": [
        "potassium",
        "potash",
        "k"
    ],

    "ph": [
        "ph",
        "soil ph",
        "soil reaction"
    ]
}


# =====================================================
# CLEAN OCR TEXT
# =====================================================

def clean_text(text):

    text = text.lower()

    text = text.replace("\n", " ")

    text = text.replace(":", " ")

    text = text.replace("=", " ")

    return text


# =====================================================
# FIND VALUE AFTER KEYWORD
# =====================================================

def extract_value(text, keyword):

    pattern = rf"{keyword}\s*([0-9]+\.?[0-9]*)"

    match = re.search(pattern, text)

    if match:

        return float(match.group(1))

    return None


# =====================================================
# SMART PARSER
# =====================================================

def smart_extract_parameters(text):

    text = clean_text(text)

    extracted = {}

    words = text.split()

    for parameter, keyword_list in PARAMETER_KEYWORDS.items():

        found_value = None

        for keyword in keyword_list:

            value = extract_value(text, keyword)

            if value is not None:

                found_value = value

                break

            # Fuzzy Search
            for word in words:

                similarity = fuzz.ratio(word, keyword)

                if similarity > 80:

                    value = extract_value(text, word)

                    if value is not None:

                        found_value = value

                        break

        extracted[parameter] = found_value

    return extracted