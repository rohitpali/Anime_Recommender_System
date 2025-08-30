# Installation Guide

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space
- **Internet**: Required for initial setup and API calls

### Recommended Requirements
- **Python**: 3.9 or 3.10
- **RAM**: 16GB for optimal performance
- **Storage**: 5GB free space (for datasets and logs)
- **CPU**: Multi-core processor for faster embedding generation

## Pre-Installation Setup

### 1. Python Installation

#### Windows
1. Download Python from [python.org](https://python.org)
2. Run installer with "Add Python to PATH" checked
3. Verify installation:
   ```cmd
   python --version
   pip --version
   ```

#### macOS
```bash
# Using Homebrew (recommended)
brew install python@3.9

# Or download from python.org
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.9 python3.9-pip python3.9-venv
```

### 2. Git Installation
Download and install Git from [git-scm.com](https://git-scm.com)

### 3. Groq API Key
1. Visit [Groq Console](https://console.groq.com)
2. Create account or sign in
3. Generate API key
4. Save key securely (you'll need it later)

## Installation Methods

### Method 1: Standard Installation (Recommended)

#### Step 1: Clone Repository
```bash
git clone <repository-url>
cd "ANIME RECOMMENDER"
```

#### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv anime_env
anime_env\Scripts\activate

# macOS/Linux
python3 -m venv anime_env
source anime_env/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Step 4: Install Package in Development Mode
```bash
pip install -e .
```

#### Step 5: Configure Environment
```bash
# Create .env file in project root
echo "GROQ_API_KEY=your_groq_api_key_here" > .env
echo "MODEL_NAME=llama3-8b-8192" >> .env
```

#### Step 6: Verify Installation
```bash
python -c "from pipeline.pipeline import AnimeRecommendationPipeline; print('Installation successful!')"
```

### Method 2: Docker Installation

#### Prerequisites
- Docker Desktop installed and running

#### Step 1: Clone Repository
```bash
git clone <repository-url>
cd "ANIME RECOMMENDER"
```

#### Step 2: Create Environment File
```bash
# Create .env file
GROQ_API_KEY=your_groq_api_key_here
MODEL_NAME=llama3-8b-8192
```

#### Step 3: Build Docker Image
```bash
docker build -t anime-recommender .
```

#### Step 4: Run Container
```bash
docker run -p 8501:8501 --env-file .env anime-recommender
```

### Method 3: Conda Installation

#### Step 1: Install Conda
Download Anaconda or Miniconda from [anaconda.com](https://anaconda.com)

#### Step 2: Create Environment
```bash
conda create -n anime_env python=3.9
conda activate anime_env
```

#### Step 3: Clone and Install
```bash
git clone <repository-url>
cd "ANIME RECOMMENDER"
pip install -r requirements.txt
pip install -e .
```

## Post-Installation Setup

### 1. Data Preparation

#### Verify Dataset
```bash
# Check if anime dataset exists
ls data/anime_updated.csv
```

#### Build Vector Database (First Time Only)
```python
# Run this Python script once
from src.vector_store import VectorStoreBuilder

builder = VectorStoreBuilder("data/anime_updated.csv", "chroma_db")
vector_store = builder.build_vector_store()
print("Vector database built successfully!")
```

### 2. Test Installation

#### Basic Functionality Test
```bash
python -c "
from pipeline.pipeline import AnimeRecommendationPipeline
pipeline = AnimeRecommendationPipeline()
result = pipeline.recommend('action anime')
print('Test successful!' if result else 'Test failed!')
"
```

#### Web Interface Test
```bash
streamlit run app/app.py
```
Open browser to `http://localhost:8501`

## Running the Application

### Development Mode
```bash
# Activate virtual environment
# Windows
anime_env\Scripts\activate

# macOS/Linux
source anime_env/bin/activate

# Run application
streamlit run app/app.py
```

### Production Mode
```bash
# Set production environment variables
export STREAMLIT_SERVER_PORT=8501
export STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Run with production settings
streamlit run app/app.py --server.port 8501 --server.address 0.0.0.0
```

## Troubleshooting Installation Issues

### Common Problems and Solutions

#### 1. Python Version Issues
**Problem**: "Python 3.8+ required"
**Solution**:
```bash
# Check Python version
python --version

# Install correct version or use pyenv
pyenv install 3.9.0
pyenv local 3.9.0
```

#### 2. Permission Errors
**Problem**: Permission denied during installation
**Solution**:
```bash
# Windows: Run as administrator
# macOS/Linux: Use --user flag
pip install --user -r requirements.txt
```

#### 3. Package Conflicts
**Problem**: Dependency conflicts
**Solution**:
```bash
# Create fresh virtual environment
rm -rf anime_env
python -m venv anime_env
source anime_env/bin/activate  # or anime_env\Scripts\activate on Windows
pip install -r requirements.txt
```

#### 4. ChromaDB Issues
**Problem**: ChromaDB installation fails
**Solution**:
```bash
# Install build tools first
# Windows
pip install wheel setuptools

# macOS
xcode-select --install

# Linux
sudo apt install build-essential
```

#### 5. Streamlit Port Issues
**Problem**: Port 8501 already in use
**Solution**:
```bash
# Use different port
streamlit run app/app.py --server.port 8502

# Or kill existing process
# Windows
netstat -ano | findstr :8501
taskkill /PID <process_id> /F

# macOS/Linux
lsof -ti:8501 | xargs kill -9
```

#### 6. Environment Variable Issues
**Problem**: API key not found
**Solution**:
```bash
# Verify .env file exists and has correct format
cat .env

# Check if variables are loaded
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(os.getenv('GROQ_API_KEY'))"
```

### Performance Optimization

#### Memory Usage
```bash
# Monitor memory usage
# Windows
tasklist /fi "imagename eq python.exe"

# macOS/Linux
ps aux | grep python
```

#### Disk Space
```bash
# Check ChromaDB size
du -sh chroma_db/

# Clean logs if needed
rm logs/log_*.log
```

## Updating the Application

### Update Dependencies
```bash
# Activate environment
source anime_env/bin/activate  # or anime_env\Scripts\activate

# Update packages
pip install --upgrade -r requirements.txt
```

### Update Application Code
```bash
git pull origin main
pip install -e .  # Reinstall in development mode
```

### Rebuild Vector Database (if needed)
```python
# Only if dataset changed
from src.vector_store import VectorStoreBuilder
import shutil

# Remove old database
shutil.rmtree("chroma_db", ignore_errors=True)

# Rebuild
builder = VectorStoreBuilder("data/anime_updated.csv", "chroma_db")
builder.build_vector_store()
```

## Uninstallation

### Remove Application
```bash
# Deactivate virtual environment
deactivate

# Remove environment
rm -rf anime_env  # or rmdir /s anime_env on Windows

# Remove application files
rm -rf "ANIME RECOMMENDER"
```

### Clean System
```bash
# Remove any global packages (if installed globally)
pip uninstall streamlit langchain chromadb

# Clear pip cache
pip cache purge
```