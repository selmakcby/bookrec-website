from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import kagglehub
import os
import json
from typing import List, Optional
import requests
import subprocess
import sys

app = FastAPI(title="Book Recommendation API", version="1.0.0")

# Enable CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for dataset
books_df = None
dataset_path = None

class BookRecommendationRequest(BaseModel):
    query: str
    limit: int = 10

class BookRecommendationResponse(BaseModel):
    books: List[dict]
    ai_recommendations: Optional[str] = None

class Book(BaseModel):
    title: str
    author: str
    genre: str
    rating: float
    pages: int
    language: str
    description: Optional[str] = None

def download_dataset():
    """Download the books dataset from Kaggle"""
    global books_df, dataset_path
    try:
        print("Downloading books dataset from Kaggle...")
        path = kagglehub.dataset_download("elvinrustam/books-dataset")
        print(f"Dataset downloaded to: {path}")
        dataset_path = path
        
        # Load the dataset
        csv_files = [f for f in os.listdir(path) if f.endswith('.csv')]
        if csv_files:
            csv_path = os.path.join(path, csv_files[0])
            books_df = pd.read_csv(csv_path)
            print(f"Loaded dataset with {len(books_df)} books")
            return True
        else:
            print("No CSV files found in dataset")
            return False
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        return False

def search_books(query: str, limit: int = 10) -> List[dict]:
    """Search books based on query"""
    if books_df is None:
        return []
    
    # Convert query to lowercase for case-insensitive search
    query_lower = query.lower()
    
    # Search in title, author, and genre columns
    mask = (
        books_df['title'].str.lower().str.contains(query_lower, na=False) |
        books_df['author'].str.lower().str.contains(query_lower, na=False) |
        books_df['genre'].str.lower().str.contains(query_lower, na=False)
    )
    
    results = books_df[mask].head(limit)
    
    return results.to_dict('records')

def get_ai_recommendations(query: str) -> str:
    """Get AI-powered book recommendations using Ollama"""
    try:
        # Check if Ollama is running
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code != 200:
            return "Ollama is not running. Please start Ollama and pull a model."
        
        # Use Ollama API to generate recommendations
        ollama_url = "http://localhost:11434/api/generate"
        prompt = f"""Based on the user's request: "{query}", recommend some books. 
        Consider different genres and provide a brief explanation for each recommendation.
        Format your response as a list with book titles and brief descriptions."""
        
        payload = {
            "model": "llama2",  # Default model, user can change this
            "prompt": prompt,
            "stream": False
        }
        
        response = requests.post(ollama_url, json=payload, timeout=30)
        if response.status_code == 200:
            return response.json().get("response", "No recommendations available")
        else:
            return "Error generating AI recommendations"
            
    except requests.exceptions.ConnectionError:
        return "Ollama is not running. Please start Ollama and pull a model like 'llama2'."
    except Exception as e:
        return f"Error generating AI recommendations: {str(e)}"

@app.on_event("startup")
async def startup_event():
    """Initialize the dataset on startup"""
    success = download_dataset()
    if not success:
        print("Warning: Could not load dataset. Some features may not work.")

@app.get("/")
async def root():
    return {"message": "Book Recommendation API", "status": "running"}

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "dataset_loaded": books_df is not None,
        "total_books": len(books_df) if books_df is not None else 0
    }

@app.get("/books", response_model=List[Book])
async def get_books(limit: int = 20, offset: int = 0):
    """Get a list of books with pagination"""
    if books_df is None:
        raise HTTPException(status_code=503, detail="Dataset not loaded")
    
    start_idx = offset
    end_idx = min(offset + limit, len(books_df))
    
    books = books_df.iloc[start_idx:end_idx]
    return books.to_dict('records')

@app.post("/recommendations", response_model=BookRecommendationResponse)
async def get_recommendations(request: BookRecommendationRequest):
    """Get book recommendations based on query"""
    if books_df is None:
        raise HTTPException(status_code=503, detail="Dataset not loaded")
    
    # Get data-driven recommendations
    books = search_books(request.query, request.limit)
    
    # Get AI recommendations
    ai_recommendations = get_ai_recommendations(request.query)
    
    return BookRecommendationResponse(
        books=books,
        ai_recommendations=ai_recommendations
    )

@app.get("/search")
async def search_books_endpoint(q: str, limit: int = 10):
    """Search books by query"""
    if books_df is None:
        raise HTTPException(status_code=503, detail="Dataset not loaded")
    
    books = search_books(q, limit)
    return {"books": books, "query": q, "total": len(books)}

@app.get("/genres")
async def get_genres():
    """Get list of available genres"""
    if books_df is None:
        raise HTTPException(status_code=503, detail="Dataset not loaded")
    
    genres = books_df['genre'].unique().tolist()
    return {"genres": genres}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
