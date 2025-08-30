# API Documentation

## Core Classes and Methods

### AnimeRecommendationPipeline

Main pipeline class that orchestrates the recommendation process.

#### Constructor
```python
AnimeRecommendationPipeline(persist_dir="chroma_db")
```

**Parameters:**
- `persist_dir` (str): Directory path for ChromaDB persistence

**Example:**
```python
pipeline = AnimeRecommendationPipeline()
```

#### Methods

##### recommend(query: str) -> str
Generates anime recommendations based on user query.

**Parameters:**
- `query` (str): User's anime preferences or description

**Returns:**
- `str`: Formatted recommendation response

**Example:**
```python
recommendations = pipeline.recommend("romantic comedy anime")
```

### AnimeRecommender

Core recommendation engine using LangChain and Groq.

#### Constructor
```python
AnimeRecommender(retriever, api_key: str, model_name: str)
```

**Parameters:**
- `retriever`: ChromaDB retriever instance
- `api_key` (str): Groq API key
- `model_name` (str): LLM model name

#### Methods

##### get_recommendation(query: str) -> str
Processes query through LLM chain to generate recommendations.

**Parameters:**
- `query` (str): User query

**Returns:**
- `str`: LLM-generated recommendation

### VectorStoreBuilder

Manages ChromaDB vector store operations.

#### Constructor
```python
VectorStoreBuilder(csv_path: str, persist_dir: str)
```

**Parameters:**
- `csv_path` (str): Path to anime dataset CSV
- `persist_dir` (str): ChromaDB persistence directory

#### Methods

##### load_vector_store() -> Chroma
Loads existing vector store from persistence directory.

**Returns:**
- `Chroma`: ChromaDB vector store instance

##### build_vector_store() -> Chroma
Creates new vector store from CSV data.

**Returns:**
- `Chroma`: Newly created ChromaDB vector store

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GROQ_API_KEY` | Groq API authentication key | Required |
| `MODEL_NAME` | LLM model identifier | `llama3-8b-8192` |

### Config Module

```python
from config.config import GROQ_API_KEY, MODEL_NAME
```

## Error Handling

All methods use custom exception handling:

```python
from utils.custom_exception import CustomException
```

Exceptions are logged and wrapped with descriptive messages.

## Logging

Comprehensive logging available through:

```python
from utils.logger import get_logger
logger = get_logger(__name__)
```

Log files stored in `logs/` directory with date-based naming.