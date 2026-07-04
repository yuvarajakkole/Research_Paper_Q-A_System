# Research Paper Q-A System

A Python-based question-answering system built for extracting insights from research papers (PDFs). This repository provides tools to ingest papers, build searchable embeddings, and answer user queries over the content.

## Features
- PDF processing and text extraction
- Document chunking and embeddings generation
- Semantic search over research papers
- Simple CLI entry point for running the system

## Requirements
- Python 3.8+
- See requirements.txt for full dependency list

## Installation
1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your environment variables to a `.env` file (see Environment variables section below).

## Usage
Run the main module:

```bash
python -m src.main
```

Depending on the implementation, you may need to provide input PDFs or configure a data directory before running.

## Environment variables
Create a `.env` file at the project root and add any required keys (examples):

```
OPENAI_API_KEY=your_openai_api_key
EMBEDDING_MODEL=some-embedding-model

# Any other keys required by your local setup
```

## Project structure
- src/ - source code
- requirements.txt - Python dependencies
- README.md - this file

## Contributing
Contributions are welcome. Please open issues or pull requests for improvements or bug fixes.

## License
Specify your license here (e.g., MIT). If you don't have one yet, add a LICENSE file.

## Contact
Repository owner: yuvarajakkole
