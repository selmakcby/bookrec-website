#!/usr/bin/env python3
"""
Test script to verify the BookRec setup
"""
import requests
import time
import subprocess
import sys
import os

def test_backend():
    """Test if the backend is running and responding"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Backend is running")
            print(f"   Dataset loaded: {data.get('dataset_loaded', False)}")
            print(f"   Total books: {data.get('total_books', 0)}")
            return True
        else:
            print(f"❌ Backend returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Backend is not running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error testing backend: {e}")
        return False

def test_ollama():
    """Test if Ollama is running"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            print("✅ Ollama is running")
            if models:
                print(f"   Available models: {[model['name'] for model in models]}")
            else:
                print("   No models found. Run: ollama pull llama2")
            return True
        else:
            print("❌ Ollama is not responding properly")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Ollama is not running on http://localhost:11434")
        print("   Install Ollama from https://ollama.com/")
        print("   Then run: ollama pull llama2")
        return False
    except Exception as e:
        print(f"❌ Error testing Ollama: {e}")
        return False

def test_search():
    """Test book search functionality"""
    try:
        response = requests.get("http://localhost:8000/search?q=fantasy&limit=5", timeout=10)
        if response.status_code == 200:
            data = response.json()
            books = data.get('books', [])
            print(f"✅ Search test passed - found {len(books)} books")
            if books:
                print(f"   Sample book: {books[0].get('title', 'N/A')} by {books[0].get('author', 'N/A')}")
            return True
        else:
            print(f"❌ Search test failed with status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing search: {e}")
        return False

def test_ai_recommendations():
    """Test AI recommendations (requires Ollama)"""
    try:
        response = requests.post("http://localhost:8000/recommendations", 
                               json={"query": "science fiction books", "limit": 3},
                               timeout=30)
        if response.status_code == 200:
            data = response.json()
            ai_rec = data.get('ai_recommendations', '')
            if ai_rec and "Ollama is not running" not in ai_rec:
                print("✅ AI recommendations test passed")
                print(f"   AI response: {ai_rec[:100]}...")
                return True
            else:
                print("⚠️  AI recommendations not available (Ollama not running)")
                return False
        else:
            print(f"❌ AI recommendations test failed with status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing AI recommendations: {e}")
        return False

def main():
    print("🧪 Testing BookRec Setup")
    print("=" * 40)
    
    # Test backend
    backend_ok = test_backend()
    print()
    
    # Test Ollama
    ollama_ok = test_ollama()
    print()
    
    if backend_ok:
        # Test search
        search_ok = test_search()
        print()
        
        # Test AI recommendations
        ai_ok = test_ai_recommendations()
        print()
        
        # Summary
        print("📊 Test Summary")
        print("-" * 20)
        print(f"Backend: {'✅' if backend_ok else '❌'}")
        print(f"Search: {'✅' if search_ok else '❌'}")
        print(f"Ollama: {'✅' if ollama_ok else '❌'}")
        print(f"AI Recommendations: {'✅' if ai_ok else '❌'}")
        
        if backend_ok and search_ok:
            print("\n🎉 Basic functionality is working!")
            print("   You can now use the frontend at http://localhost:3000")
            if ollama_ok and ai_ok:
                print("   AI recommendations are also working!")
            else:
                print("   AI recommendations require Ollama to be running.")
        else:
            print("\n❌ Some tests failed. Check the error messages above.")
    else:
        print("❌ Backend is not running. Please start it first:")
        print("   cd backend && python3 start_backend.py")

if __name__ == "__main__":
    main()
