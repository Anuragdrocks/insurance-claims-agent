from pdf_reader import extract_text_from_pdf
from field_extractor import extract_fields
from validator import find_missing_fields
from decision_engine import decide_next_step
from message_generator import generate_user_message
import json


text = extract_text_from_pdf("data/sample_fnol.pdf")

fields = extract_fields(text)
print("EXTRACTED FIELDS:\n")
print(fields)
   
missing = find_missing_fields(fields)
print("\nMISSING FIELDS:")
print(missing)

decision = decide_next_step(missing)
print("\nAGENT DECISION:")
print(decision)

user_message = generate_user_message(missing)
print("\nMESSAGE TO USER:")
print(user_message)
