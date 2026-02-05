# Insurance Claims Processing Agent (FNOL)

## 📌 Overview
This project implements a **rule-based Insurance Claims Processing Agent** that automates the handling of **First Notice of Loss (FNOL)** documents.  
The agent ingests an automobile loss notice PDF, extracts structured claim data, validates mandatory fields, determines next actions, and generates user-friendly follow-up messages when information is missing.

The solution demonstrates real-world concepts such as:
- Unstructured document processing
- Data extraction and validation
- Decision-making logic
- Human-readable system responses

---

## 🧠 Problem Statement
Insurance companies receive FNOL documents in PDF format that often contain incomplete or unstructured data.  
Manually reviewing these documents is time-consuming and error-prone.

**Goal:**  
Build an automated agent that:
1. Reads FNOL PDFs
2. Extracts key claim fields
3. Detects missing mandatory information
4. Decides whether the claim can be auto-processed or needs user input
5. Communicates clearly with the user

---

## 🏗️ Project Architecture

insurance-claims-agent/
│
├── data/
│ └── sample_fnol.pdf # Input FNOL document
│
├── src/
│ ├── main.py # Orchestrates the pipeline
│ ├── pdf_reader.py # PDF text extraction
│ ├── field_extractor.py # Regex-based field extraction
│ ├── validator.py # Mandatory field validation
│ ├── decision_engine.py # Claim routing logic
│ └── message_generator.py # User-friendly messages
│
├── requirements.txt
└── README.md


---

## 🔄 Processing Flow

1. **PDF Ingestion**
   - Extracts raw text from FNOL PDF documents.

2. **Field Extraction**
   - Uses regex-based pattern matching to extract:
     - Policy Number
     - Incident Date
     - Estimated Damage
     - Claim Type
     - Accident Description

3. **Validation**
   - Checks presence of mandatory fields.

4. **Decision Engine**
   - Determines whether the claim can be auto-processed or requires additional information.

5. **User Message Generation**
   - Generates human-readable messages requesting missing details.

---

## 📥 Extracted Fields Example

```json
{
  "policyNumber": null,
  "incidentDate": null,
  "estimatedDamage": null,
  "claimType": "Injury",
  "description": "Vehicle collision occurred..."
}


🚦 Agent Decision Output
{
  "status": "INCOMPLETE",
  "action": "REQUEST_INFORMATION",
  "missingFields": [
    "policyNumber",
    "incidentDate",
    "estimatedDamage"
  ]
}

💬 User-Facing Message
To continue processing your insurance claim, please provide the following information:
policy number, date of incident, estimated damage amount.

⚙️ How to Run the Project
1️⃣ Install dependencies
pip install -r requirements.txt
2️⃣ Run the agent
python src/main.py


🧪 Technologies Used

Python 3

PyPDF2

Regular Expressions (re module)

🧪 Technologies Used

Python 3

PyPDF2

Regular Expressions (re module)

🧑‍💻 Author Notes

This project focuses on clarity, modularity, and real-world problem solving, simulating how an insurance claims automation system would work in production environments.
