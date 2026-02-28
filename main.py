from fastapi import FastAPI, UploadFile, File
from database import get_db
from rag import get_ai_response
from disease_model import predict_disease
from langdetect import detect
import json

app = FastAPI()

@app.post("/ask")
async def ask_question(data: dict):
    query = data["query"]
    language = detect(query)

    try:
        response = get_ai_response(query)
    except:
        with open("offline_faq.json") as f:
            faqs = json.load(f)
        response = faqs.get(query.lower(), "Offline answer not available.")

    return {"response": response, "language": language}

@app.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):
    path = f"temp_{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())

    disease = predict_disease(path)
    advice = get_ai_response(f"Treatment for {disease}")

    return {"disease": disease, "advice": advice}

@app.get("/mandi-price/{crop}")
def mandi_price(crop: str):
    # Demo data
    return {"crop": crop, "price": "₹2200 per quintal"}

@app.post("/forum")
def post_forum(data: dict):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO forum_posts (farmer_id, content) VALUES (%s,%s)",
                   (data["farmer_id"], data["content"]))
    db.commit()
    return {"status": "Posted"}
@app.get("/history/{farmer_id}")
def get_history(farmer_id: int):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT query_text, response FROM queries WHERE farmer_id=%s",
                   (farmer_id,))
    return cursor.fetchall()