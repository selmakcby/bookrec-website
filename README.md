# BookRec - AI-Powered Book Recommendation Website

A modern book recommendation website that combines data-driven search with AI-powered recommendations using the Books Dataset from Kaggle and Ollama LLM.

## Features

- 🔍 **Smart Search**: Search books by title, author, or genre
- 🤖 **AI Recommendations**: Get personalized book suggestions powered by Ollama LLM
- 🏷️ **Genre Filtering**: Filter books by genre with dynamic genre tags
- 📊 **Rich Book Data**: View ratings, page counts, languages, and more
- 🎨 **Modern UI**: Beautiful, responsive design with dark mode support
- ⚡ **Fast Performance**: Built with Next.js 15 and FastAPI

## Tech Stack

- **Frontend**: Next.js 15, React 19, TypeScript, Tailwind CSS
- **Backend**: FastAPI, Python, Pandas
- **AI**: Ollama (Local LLM)
- **Data**: Kaggle Books Dataset
- **Icons**: Lucide React

## Prerequisites

Before running this project, make sure you have:

1. **Node.js** (v18 or higher)
2. **Python** (v3.8 or higher)
3. **Ollama** installed and running locally

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/selmakcby/bookrec-website.git
cd bookrec-website
```

### 2. Install Frontend Dependencies

```bash
npm install
```

### 3. Install Ollama

Follow the installation instructions at [https://ollama.com/](https://ollama.com/)

After installation, pull a model:

```bash
ollama pull llama2
# or
ollama pull gemma:2b
```

### 4. Start the Backend

```bash
cd backend
python start_backend.py
```

This will:
- Install Python dependencies
- Download the books dataset from Kaggle
- Start the FastAPI server on http://localhost:8000

### 5. Start the Frontend

In a new terminal:

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) to see the application.

## Usage

### Basic Search
- Use the search bar to find books by title, author, or genre
- Results are displayed in a responsive grid layout

### AI Recommendations
- Use the "AI Recommend" button to get personalized suggestions
- The AI will analyze your query and provide contextual recommendations
- Requires Ollama to be running with a compatible model

### Genre Filtering
- Click on genre tags to filter results
- The system automatically loads available genres from the dataset

## API Endpoints

The backend provides the following endpoints:

- `GET /` - API status
- `GET /health` - Health check with dataset status
- `GET /books` - List books with pagination
- `GET /search` - Search books by query
- `POST /recommendations` - Get AI-powered recommendations
- `GET /genres` - List available genres

## Configuration

### Backend Configuration

Edit `backend/main.py` to customize:
- Ollama model name (default: "llama2")
- Dataset source
- API settings

### Frontend Configuration

Edit `app/page.tsx` to customize:
- API endpoints
- UI components
- Search behavior

## Troubleshooting

### Backend Issues

1. **Dataset not loading**: Check your internet connection and Kaggle API setup
2. **Ollama not responding**: Ensure Ollama is running and a model is pulled
3. **Python dependencies**: Run `pip install -r requirements.txt` manually

### Frontend Issues

1. **API connection errors**: Ensure the backend is running on port 8000
2. **Build errors**: Check Node.js version and run `npm install` again

## Development

### Adding New Features

1. **Backend**: Add new endpoints in `backend/main.py`
2. **Frontend**: Create new components and update `app/page.tsx`
3. **Styling**: Use Tailwind CSS classes for consistent design

### Data Structure

The books dataset should contain these columns:
- `title`: Book title
- `author`: Author name
- `genre`: Book genre
- `rating`: Average rating
- `pages`: Number of pages
- `language`: Book language

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- [Books Dataset](https://www.kaggle.com/datasets/elvinrustam/books-dataset) by Elvin Rustam
- [Ollama](https://ollama.com/) for local LLM capabilities
- [Next.js](https://nextjs.org/) for the frontend framework
- [FastAPI](https://fastapi.tiangolo.com/) for the backend API