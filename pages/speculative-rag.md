# Speculative RAG

A detailed overview of Speculative RAG.

## Architecture Diagram

```mermaid
graph TD;
  A[Input Query] --> B[Retrieve Knowledge];
  B --> C[Augment Prompt];
  C --> D[Generate Output];
```

[Back to README](../README.md)
