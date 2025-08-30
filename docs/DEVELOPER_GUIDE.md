# Developer Guide

## Architecture Overview

The Anime Recommender follows a modular architecture with clear separation of concerns:

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Streamlit UI  │───▶│   Pipeline       │───▶│   Recommender   │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │                        │
                                ▼                        ▼
                       ┌──────────────────┐    ┌─────────────────┐
                       │  Vector Store    │    │   Groq LLM      │
                       └──────────────────┘    └─────────────────┘
```

## Core Components

### 1. Pipeline Layer (`pipeline/`)

**Purpose**: Orchestrates the recommendation workflow

**Key Files**:
- `pipeline.py`: Main pipeline class
- `build_pipeline.py`: Pipeline construction utilities

**Implementation**:
```python
class AnimeRecommendationPipeline:
    def __init__(self, persist_dir="chroma_db"):
        # Initialize vector store and recommender
        vector_builder = VectorStoreBuilder(csv_path="", persist_dir=persist_dir)
        retriever = vector_builder.load_vector_store().as_retriever()
        self.recommender = AnimeRecommender(retriever, GROQ_API_KEY, MODEL_NAME)
```

### 2. Source Layer (`src/`)

**Purpose**: Core business logic and data processing

**Key Components**:

#### Data Loader (`data_loader.py`)
- Handles CSV data ingestion
- Processes anime metadata and synopses

#### Vector Store (`vector_store.py`)
- ChromaDB integration
- Embedding generation and storage
- Similarity search functionality

#### Recommender (`recommender.py`)
- LangChain integration
- LLM query processing
- Recommendation generation

#### Prompt Template (`prompt_template.py`)
- Custom prompts for anime recommendations
- Context formatting for LLM

### 3. Configuration (`config/`)

**Purpose**: Centralized configuration management

```python
# config/config.py
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "llama3-8b-8192")
```

### 4. Utilities (`utils/`)

**Purpose**: Cross-cutting concerns

#### Logger (`logger.py`)
- Structured logging with timestamps
- File-based log rotation
- Different log levels

#### Custom Exception (`custom_exception.py`)
- Standardized error handling
- Exception chaining and context

## Development Setup

### Environment Setup

1. **Create Virtual Environment**
   ```bash
   python -m venv anime_env
   anime_env\Scripts\activate  # Windows
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -e .  # Install in development mode
   ```

3. **Environment Variables**
   ```bash
   # .env file
   GROQ_API_KEY=your_api_key
   MODEL_NAME=llama3-8b-8192
   ```

### Development Workflow

#### Adding New Features

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/new-feature
   ```

2. **Implement Changes**
   - Follow existing code patterns
   - Add appropriate logging
   - Handle exceptions properly

3. **Testing**
   ```bash
   python -m pytest tests/  # If tests exist
   streamlit run app/app.py  # Manual testing
   ```

#### Code Style Guidelines

- Use type hints for function parameters and returns
- Follow PEP 8 naming conventions
- Add docstrings for public methods
- Keep functions focused and small

### Extending the System

#### Adding New Data Sources

1. **Create Data Loader**
   ```python
   # src/new_data_loader.py
   class NewDataLoader:
       def load_data(self, source_path: str) -> pd.DataFrame:
           # Implementation
           pass
   ```

2. **Update Vector Store Builder**
   ```python
   # Modify src/vector_store.py
   def build_from_new_source(self, source_path: str):
       loader = NewDataLoader()
       data = loader.load_data(source_path)
       # Process and store
   ```

#### Customizing Recommendations

1. **Modify Prompt Template**
   ```python
   # src/prompt_template.py
   def get_custom_prompt():
       template = """
       Custom prompt for specific use case...
       Context: {context}
       Question: {question}
       """
       return PromptTemplate(template=template, input_variables=["context", "question"])
   ```

2. **Update Recommender**
   ```python
   # src/recommender.py
   def __init__(self, retriever, api_key: str, model_name: str, custom_prompt=None):
       self.prompt = custom_prompt or get_anime_prompt()
   ```

#### Adding New LLM Providers

1. **Create Provider Class**
   ```python
   # src/llm_providers.py
   class NewLLMProvider:
       def __init__(self, api_key: str, model_name: str):
           # Initialize provider
           pass
   ```

2. **Update Configuration**
   ```python
   # config/config.py
   LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")
   ```

### Database Management

#### ChromaDB Operations

**Rebuilding Vector Store**:
```python
from src.vector_store import VectorStoreBuilder

builder = VectorStoreBuilder("data/anime_updated.csv", "chroma_db")
vector_store = builder.build_vector_store()
```

**Querying Vector Store**:
```python
retriever = vector_store.as_retriever(search_kwargs={"k": 5})
docs = retriever.get_relevant_documents("action anime")
```

### Performance Optimization

#### Caching Strategies

1. **Streamlit Caching**
   ```python
   @st.cache_resource
   def init_pipeline():
       return AnimeRecommendationPipeline()
   ```

2. **Vector Store Caching**
   - Use persistent ChromaDB storage
   - Implement query result caching

#### Memory Management

- Monitor ChromaDB memory usage
- Implement batch processing for large datasets
- Use lazy loading for embeddings

### Debugging and Monitoring

#### Logging Configuration

```python
# utils/logger.py
import logging
from datetime import datetime

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    handler = logging.FileHandler(f"logs/log_{datetime.now().strftime('%Y-%m-%d')}.log")
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger
```

#### Error Tracking

- Monitor exception patterns in logs
- Track recommendation quality metrics
- Implement user feedback collection

### Testing Strategy

#### Unit Testing
```python
# tests/test_recommender.py
import unittest
from src.recommender import AnimeRecommender

class TestAnimeRecommender(unittest.TestCase):
    def test_recommendation_generation(self):
        # Test implementation
        pass
```

#### Integration Testing
- Test full pipeline workflow
- Validate vector store operations
- Check LLM integration

### Deployment Considerations

#### Production Setup
- Use environment-specific configurations
- Implement proper error handling
- Set up monitoring and alerting

#### Scaling
- Consider distributed vector storage
- Implement load balancing for multiple instances
- Optimize embedding generation