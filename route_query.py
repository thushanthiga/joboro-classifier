from setfit import SetFitModel
import numpy as np

model = SetFitModel.from_pretrained("./joboro_classifier_model")

def route_query(query: str):
    proba = model.predict_proba([query])[0]
    label_map = model.labels
    idx = int(np.argmax(proba))
    label = label_map[idx]
    confidence = float(proba[idx])
    route = "sql_agent" if label == "db_search" else "doc_agent"
    if confidence < 0.65:
        route = "fallback_llm"
    return {"label": label, "confidence": confidence, "route": route}

if __name__ == "__main__":
    print(route_query("How many applicants applied last week?"))
    print(route_query("What does the BRD say about eligibility?"))
