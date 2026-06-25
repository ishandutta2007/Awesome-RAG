# Hybrid RAG (Dense + Sparse Fusion)

A detailed overview of Hybrid RAG.

## Architecture Diagram

```mermaid
graph TD;
  A[Input Query] --> B[Retrieve Knowledge];
  B --> C[Augment Prompt];
  C --> D[Generate Output];
```

[Back to README](../README.md)
