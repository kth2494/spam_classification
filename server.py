from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch, os

app = FastAPI(title="Korean Spam Classifier")

MODEL_PATH = os.getenv("MODEL_PATH", "./spam_model")
tokenizer  = AutoTokenizer.from_pretrained(MODEL_PATH)
model      = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
model.eval()

class MessageRequest(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(req: MessageRequest):
    inputs = tokenizer(
        req.text, return_tensors="pt",
        max_length=128, truncation=True, padding="max_length"
    )
    with torch.no_grad():
        probs = torch.softmax(model(**inputs).logits, dim=-1)
        pred  = probs.argmax().item()
        conf  = probs[0][pred].item()
    return {
        "is_spam":    bool(pred == 1),
        "label":      "스미싱" if pred == 1 else "일반",
        "confidence": round(conf, 4)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))