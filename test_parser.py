from smart_parser import smart_extract_parameters


sample_text = """

Avail Nitrogen 92 kg/ha
P2O5 45
Potash 40
soil reaction 6.5

"""


result = smart_extract_parameters(sample_text)

print(result)