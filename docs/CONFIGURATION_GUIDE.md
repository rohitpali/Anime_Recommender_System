# Configuration Guide

## Environment Variables

### Required Configuration

#### GROQ_API_KEY
**Purpose**: Authentication for Groq LLM service
**Format**: String
**Example**: `gsk_1234567890abcdef...`

**Setup**:
1. Sign up at [Groq Console](https://console.groq.com)
2. Generate API key
3. Add to `.env` file:
   ```
   GROQ_API_KEY=your_actual_api_key_here
   ```

### Optional Configuration

#### MODEL_NAME
**Purpose**: Specify which Groq model to use
**Default**: `llama3-8b-8192`
**Options**:
- `llama3-8b-8192` (recommended)
- `llama3-70b-8192`
- `mixtral-8x7b-32768`

**Setup**:
```
MODEL_NAME=llama3-70b-8192
```

## Application Configuration

### Streamlit Settings

#### Page Configuration
```python
# app/app.py
st.set_page_config(
    page_title="Anime Recommender",
    layout="wide",
    initial_sidebar_state="collapsed"
)
```

#### UI Customization
- Background image path: `data/AnimeWall (2).jpeg`
- Color scheme: Dark theme with frosted glass effects
- Animation: Typewriter effect for recommendations

### Vector Database Configuration

#### ChromaDB Settings
**Storage Location**: `chroma_db/`
**Persistence**: Automatic
**Collection Name**: Auto-generated

**Custom Configuration**:
```python
# src/vector_store.py
vector_store = Chroma(
    persist_directory="custom_chroma_db",
    embedding_function=embeddings,
    collection_name="custom_anime_collection"
)
```

### Embedding Configuration

#### Default Settings
- **Model**: `sentence-transformers/all-MiniLM-L6-v2`
- **Dimension**: 384
- **Normalization**: L2

#### Custom Embedding Model
```python
# src/vector_store.py
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2",
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True}
)
```

## Data Configuration

### Dataset Settings

#### Primary Dataset
**File**: `data/anime_updated.csv`
**Required Columns**:
- `name`: Anime title
- `synopsis`: Plot description
- `genre`: Comma-separated genres
- `type`: TV, Movie, OVA, etc.

#### Data Processing
```python
# src/data_loader.py
def load_anime_data(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    # Data cleaning and preprocessing
    return df
```

### Custom Dataset Integration

#### Adding New Data Sources
1. **Prepare CSV with required columns**
2. **Update data loader**:
   ```python
   # src/data_loader.py
   def load_custom_data(source_path: str) -> pd.DataFrame:
       # Custom loading logic
       pass
   ```
3. **Rebuild vector store**:
   ```python
   builder = VectorStoreBuilder(csv_path="path/to/new/data.csv")
   builder.build_vector_store()
   ```

## Logging Configuration

### Log Settings
**Directory**: `logs/`
**Format**: `log_YYYY-MM-DD.log`
**Level**: INFO (default)

### Custom Logging
```python
# utils/logger.py
import logging

def configure_logging(level=logging.INFO, log_dir="logs"):
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(f"{log_dir}/app.log"),
            logging.StreamHandler()
        ]
    )
```

## Performance Configuration

### Retrieval Settings

#### Search Parameters
```python
# Default retriever configuration
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 5}  # Number of results
)
```

#### Custom Retrieval
```python
# Advanced retrieval configuration
retriever = vector_store.as_retriever(
    search_type="mmr",  # Maximum Marginal Relevance
    search_kwargs={
        "k": 10,
        "fetch_k": 20,
        "lambda_mult": 0.7
    }
)
```

### LLM Configuration

#### Temperature Settings
```python
# src/recommender.py
self.llm = ChatGroq(
    api_key=api_key,
    model=model_name,
    temperature=0,  # Deterministic responses
    max_tokens=1000  # Response length limit
)
```

#### Custom LLM Parameters
```python
llm = ChatGroq(
    api_key=api_key,
    model=model_name,
    temperature=0.3,  # Slight creativity
    max_tokens=1500,
    top_p=0.9,
    frequency_penalty=0.1
)
```

## Security Configuration

### API Key Management

#### Environment File (.env)
```
# Never commit this file to version control
GROQ_API_KEY=your_secret_key
MODEL_NAME=llama3-8b-8192
```

#### Production Secrets
- Use environment variables in production
- Consider secret management services
- Rotate API keys regularly

### Data Privacy

#### Local Storage
- All data processed locally
- No external data transmission except to Groq API
- Vector embeddings stored locally in ChromaDB

## Deployment Configuration

### Development Environment
```bash
# .env.development
GROQ_API_KEY=dev_api_key
MODEL_NAME=llama3-8b-8192
LOG_LEVEL=DEBUG
```

### Production Environment
```bash
# .env.production
GROQ_API_KEY=prod_api_key
MODEL_NAME=llama3-70b-8192
LOG_LEVEL=INFO
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
```

### Docker Configuration
```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8501

CMD ["streamlit", "run", "app/app.py"]
```

## Troubleshooting Configuration Issues

### Common Problems

#### API Key Issues
- Verify key format and validity
- Check environment variable loading
- Ensure `.env` file is in project root

#### Vector Store Issues
- Check ChromaDB permissions
- Verify data file paths
- Ensure sufficient disk space

#### Performance Issues
- Adjust retrieval parameters
- Monitor memory usage
- Consider model size vs. performance trade-offs

### Configuration Validation

#### Startup Checks
```python
# config/validation.py
def validate_config():
    assert os.getenv("GROQ_API_KEY"), "GROQ_API_KEY not found"
    assert os.path.exists("data/anime_updated.csv"), "Dataset not found"
    # Additional validations
```

#### Health Checks
```python
def health_check():
    try:
        pipeline = AnimeRecommendationPipeline()
        result = pipeline.recommend("test query")
        return "OK" if result else "FAILED"
    except Exception as e:
        return f"ERROR: {str(e)}"
```