import spacy

from rapidfuzz import fuzz


# =====================================================
# LOAD NLP MODEL
# =====================================================

nlp = spacy.load("en_core_web_sm")


# =====================================================
# PARAMETER KEYWORDS
# =====================================================

PARAMETERS = {

    "N": [
        "nitrogen",
        "available nitrogen",
        "nitrogen content",
        "n"
    ],

    "P": [
        "phosphorus",
        "phosphate",
        "p2o5",
        "phosphorus content",
        "p"
    ],

    "K": [
        "potassium",
        "potash",
        "potassium content",
        "k"
    ],

    "ph": [
        "ph",
        "soil reaction",
        "soil ph"
    ],

    "temperature": [
        "temperature",
        "temp"
    ],

    "humidity": [
        "humidity",
        "moisture"
    ],

    "rainfall": [
        "rainfall",
        "rain"
    ]
}


# =====================================================
# VALIDATION RANGES
# =====================================================

VALID_RANGES = {

    "N": (0, 300),

    "P": (0, 200),

    "K": (0, 300),

    "ph": (0, 14),

    "temperature": (-10, 60),

    "humidity": (0, 100),

    "rainfall": (0, 1000)
}


# =====================================================
# NLP PARSER FUNCTION
# =====================================================

def nlp_extract_parameters(text):

    # Process text
    doc = nlp(text)

    # Final extracted dictionary
    extracted = {}

    # =================================================
    # NLP EXTRACTION
    # =================================================

    for i, token in enumerate(doc):

        token_text = token.text.lower()

        phrase_2 = ""

        phrase_3 = ""

        # =================================================
        # TWO WORD PHRASE
        # =================================================

        if i + 1 < len(doc):

            phrase_2 = (
                token.text.lower()
                + " " +
                doc[i + 1].text.lower()
            )

        # =================================================
        # THREE WORD PHRASE
        # =================================================

        if i + 2 < len(doc):

            phrase_3 = (
                token.text.lower()
                + " " +
                doc[i + 1].text.lower()
                + " " +
                doc[i + 2].text.lower()
            )

        # =================================================
        # PARAMETER MATCHING
        # =================================================

        for parameter, keywords in PARAMETERS.items():

            matched = False

            # =============================================
            # FUZZY MATCHING
            # =============================================

            for keyword in keywords:

                similarity_single = fuzz.ratio(
                    token_text,
                    keyword
                )

                similarity_two = fuzz.ratio(
                    phrase_2,
                    keyword
                )

                similarity_three = fuzz.ratio(
                    phrase_3,
                    keyword
                )

                similarity = max(
                    similarity_single,
                    similarity_two,
                    similarity_three
                )

                # =========================================
                # MATCH THRESHOLD
                # =========================================

                if similarity > 80:

                    matched = True

                    break

            # =============================================
            # IF PARAMETER DETECTED
            # =============================================

            if matched:

                # Search nearby tokens
                for j in range(i, min(i + 8, len(doc))):

                    nearby_token = doc[j]

                    # =====================================
                    # DETECT NUMERIC VALUE
                    # =====================================

                    if nearby_token.like_num:

                        try:

                            value = float(
                                nearby_token.text
                            )

                        except:

                            continue

                        # =================================
                        # VALIDATE VALUE RANGE
                        # =================================

                        min_val, max_val = VALID_RANGES.get(
                            parameter,
                            (-999999, 999999)
                        )

                        if not (
                            min_val <= value <= max_val
                        ):

                            continue

                        unit = None

                        # =================================
                        # UNIT DETECTION
                        # =================================

                        if j + 1 < len(doc):

                            next_token = (
                                doc[j + 1]
                                .text
                                .lower()
                            )

                            if next_token in [

                                "kg/ha",

                                "ppm",

                                "%",

                                "ds/m",

                                "mm",

                                "°c"

                            ]:

                                unit = next_token

                        # =================================
                        # STORE EXTRACTED DATA
                        # =================================

                        extracted[parameter] = {

                            "value": value,

                            "unit": unit
                        }

                        break

    return extracted


# =====================================================
# TESTING
# =====================================================

if __name__ == "__main__":

    sample_text = '''

    Available nitrogen content is 92 kg/ha.

    Soil reaction is slightly acidic with pH 6.5.

    Potash level observed near 40 ppm.

    Temperature recorded near 25 °C.

    Humidity observed around 70 %.

    Rainfall measured near 200 mm.

    '''

    result = nlp_extract_parameters(
        sample_text
    )

    print(
        "\n====== FINAL NLP OUTPUT ======\n"
    )

    print(result)