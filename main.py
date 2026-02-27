from fastapi import FastAPI
from database import SessionLocal, engine, Base
from models import AnalysisResult

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
def analyze(query: str):

    # Fake analysis result (replace later with CrewAI)
    result = f"Analysis completed for query: {query}"

    db = SessionLocal()

    try:
        db_record = AnalysisResult(
            query=query,
            result=result
        )

        db.add(db_record)
        db.commit()

        return {
            "query": query,
            "analysis": result
        }

    finally:
        db.close()


@app.get("/results")
def get_results():

    db = SessionLocal()

    try:
        results = db.query(AnalysisResult).all()

        return [
            {
                "id": r.id,
                "query": r.query,
                "result": r.result
            }
            for r in results
        ]

    finally:
        db.close()
    