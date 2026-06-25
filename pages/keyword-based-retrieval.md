# Keyword-Based Retrieval (Sparse RAG / BM25)

A detailed overview of Sparse RAG and BM25.

## Architecture Diagram

```mermaid
graph TD;
  A[Input Query] --> B[Retrieve Knowledge];
  B --> C[Augment Prompt];
  C --> D[Generate Output];
```

[Back to README](../README.md)
