# Corrective RAG (CRAG)

A detailed overview of Corrective RAG.

## Architecture Diagram

```mermaid
graph TD;
  A[Input Query] --> B[Retrieve Knowledge];
  B --> C[Augment Prompt];
  C --> D[Generate Output];
```

[Back to README](../README.md)
