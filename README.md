<div align="center">
  <img src="assets/banner.svg" alt="Awesome RAG Banner" width="100%"/>
</div>

# 🚀 Awesome-RAG

<div align="center">
<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a> <a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>
</div>

> **A curated, comprehensive, and SEO-optimized list of awesome Retrieval-Augmented Generation (RAG) architectures, variants, tutorials, and practical applications.**

## 🧠 Retrieval-Augmented Generation (RAG): Evolution, Variants, Types, & Applications

Retrieval-Augmented Generation (RAG) is an architectural framework that optimizes the output of Large Language Models (LLMs) by querying authoritative external knowledge bases before generating a response. While standard LLMs rely purely on static parameters frozen during training, RAG dynamically fetches up-to-date, domain-specific information from databases, document repositories, or APIs. This process minimizes hallucinations, eliminates the need for constant model retraining, and ensures verifiable data tracking via absolute source citations.

---

## 🕰️ 1. The Chronological Evolution

The technical progression of RAG reflects a transition from static, single-shot document slicing to iterative, agentic search paths and massive graph-structured network integrations.

```mermaid
flowchart LR
    A["Naive RAG (2020/2023)<br/>(Chunk-Embed-Match Loop)"]
    --> B["Advanced RAG (Pre-to-Post Retrieval)<br/>(Reranking, Alignment, & Parsing)"]
    --> C["Modular & Graph RAG (Agentic/GraphRAG, 2024+)<br/>(Entity Mapping & Multi-Hop Traversal)"]
```


| Era | Concept | Limitation | Year First Used | Paper Link |
| --- | --- | --- | --- | --- |
| **[The Naive RAG Era (~2020–2023)](pages/the-naive-rag-era.md)** | Formally conceptualized by Lewis et al. (2020) and scaled with the LLM boom. Documents are split into fixed chunk sizes, converted into dense vectors via an embedding model, and stored in a vector database. At query time, the system uses cosine similarity to fetch the top $K$ chunks and appends them blindly as prompt context. | Highly sensitive to noisy formatting, easily confused by bad chunk splits, and unable to resolve complex, global multi-document queries. | 2020 | [Lewis et al., 2020](https://arxiv.org/abs/2005.11401) |
| **[The Advanced RAG Era (~2023–2024)](pages/the-advanced-rag-era.md)** | Introduced pre-retrieval and post-retrieval optimization layers. Pipelines adopted **Hierarchical Chunking** (Parent-Child relationships), **Query Rewriting**, and **Cross-Encoder Reranking** (e.g., Cohere, BGE) to filter out irrelevant text blocks before they hit the LLM context window. | - | 2023 | [Gao et al., 2023](https://arxiv.org/abs/2312.10997) |
| **[The Modular, Agentic, & Graph RAG Era (~2024–Present)](pages/the-modular-agentic-graph-rag-era.md)** | The modern production standard. Integrates **GraphRAG** (pioneered by Microsoft), which maps text chunks into a structural knowledge graph of entities and relationships. Concurrently, **Agentic RAG** transforms retrieval into an active loop where an autonomous LLM agent decides whether to search, validate its own findings, or branch out into continuous multi-hop web tool operations. | - | 2024 | [Edge et al., 2024](https://arxiv.org/abs/2404.16130) |

---

## 🏗️ 2. Core Functional & Architectural Variants

RAG systems are structurally categorized based on the complexity, direction, and multi-step layout of their retrieval-generation loops.

| Variant | Mechanism | Year First Used | Paper Link |
| --- | --- | --- | --- |
| **[Corrective RAG (CRAG)](pages/corrective-rag-crag.md)** | Integrates a dedicated lightweight evaluator module to assess the quality of retrieved documents. If the retrieved content is flagged as irrelevant or low-quality, the system automatically triggers an external web search to correct the context matrix. | 2024 | [Yan et al., 2024](https://arxiv.org/abs/2401.15884) |
| **[Self-RAG (Self-Reflective RAG)](pages/self-rag.md)** | Trains the LLM to generate specialized reflection tokens (e.g., `[Retrieve]`, `[Critique]`, `[Utility]`) during inference. The model actively critiques its own generated responses against the source text to ensure factual alignment. | 2023 | [Asai et al., 2023](https://arxiv.org/abs/2310.11511) |
| **[Speculative RAG](pages/speculative-rag.md)** | Accelerates inference processing speed. A smaller, fast specialist model handles the heavy lifting of document chunk parsing and initial drafting, passing a condensed, high-yield summary to a frontier model for final polish. | 2024 | [Wang et al., 2024](https://arxiv.org/abs/2407.08223) |

---

## 🗄️ 3. Data Structuring & Retrieval Modality Types

Depending on how information is stored and indexed inside the infrastructure stack, RAG dispatch kernels operate across distinct data paradigms.

| Modality | Mechanism | Pros | Year First Used | Paper Link |
| --- | --- | --- | --- | --- |
| **[Vector-Based Retrieval (Dense RAG)](pages/vector-based-retrieval.md)** | Relies on neural embedding models to convert text into multi-dimensional coordinate vectors, capturing semantic meaning rather than absolute word matches. | Exceptional at parsing synonyms and understanding abstract user intent. | 2020 | [Karpukhin et al., 2020](https://arxiv.org/abs/2004.04906) |
| **[Keyword-Based Retrieval (Sparse RAG / BM25)](pages/keyword-based-retrieval.md)** | Relies on classical lexical algorithms (like BM25) to map explicit word frequencies and exact token overlaps. | Vital for finding alphanumeric codes, specific serial numbers, or unique legal names that semantic vectors easily blur. | 1994 | [Robertson et al., 1994](https://trec.nist.gov/pubs/trec3/papers/city.brooklyn.ps) |
| **[Hybrid RAG (Dense + Sparse Fusion)](pages/hybrid-rag.md)** | Combines both dense and sparse pipelines in parallel, merging their outputs using **Reciprocal Rank Fusion (RRF)** to optimize keyword precision and semantic context simultaneously. | - | 2022 | [Gao et al., 2023](https://arxiv.org/abs/2312.10997) |
| **[GraphRAG (Entity-Relationship RAG)](pages/graphrag.md)** | Extracts semantic triples (Subject-Predicate-Object) from text data to build a massive localized knowledge graph, using community detection algorithms to generate high-level global summaries. | Exceptional for multi-document synthesis, such as answering: `"What are the top 5 recurring systemic software bugs across all Q4 audit reports?"` | 2024 | [Edge et al., 2024](https://arxiv.org/abs/2404.16130) |

---

## 🛠️ 4. Production Engineering Challenges & Mitigations

Deploying production-grade RAG requires balancing data preparation, prompt budgets, and retrieval metrics.

| Challenge | The Bottleneck | Mitigation | Year First Used | Paper Link |
| --- | --- | --- | --- | --- |
| **[The "Lost in the Middle" Phenomenon](pages/lost-in-the-middle.md)** | Research shows LLMs excel at reading data at the absolute beginning or end of a prompt context, but frequently drop or ignore data buried in the middle. | Implementing **Reranking Models** to strictly bound the maximum context size ($K \le 5$) and push the most context-critical text fragments directly to the tip of the context tensor. | 2023 | [Liu et al., 2023](https://arxiv.org/abs/2307.03172) |
| **[Vector Database Scaling & Indexing](pages/vector-database-scaling.md)** | As enterprise data reaches billions of entries, brute-force exact vector searches become highly latent. | Employing data approximation structures like **Hierarchical Navigable Small World (HNSW)** grids or **Inverted File with Product Quantization (IVF-PQ)** inside vector databases (e.g., Pinecone, Milvus, Qdrant). | 2016 | [Malkov & Yashunin, 2016](https://arxiv.org/abs/1603.09320) |

---

## 🚀 5. Frontier Real-World Applications

| Application Area | Application Description | Year First Used | Paper Link |
| --- | --- | --- | --- |
| **[Enterprise Conversational Customer Support](pages/enterprise-conversational-customer-support.md)** | Connects directly to internal corporate wikis, active service contracts, and real-time shipping logs via APIs, answering customer queries with live status boundaries while strictly respecting user data permission tiers. | ~2023 | [Survey: Gao et al., 2023](https://arxiv.org/abs/2312.10997) |
| **[Automated Regulatory & Legal Document Auditing](pages/automated-regulatory-legal-document-auditing.md)** | Financial institutions pass thousands of pages of updated legal tax codes through Hybrid RAG structures, identifying non-compliance vectors in historical company portfolios without manual review cycles. | ~2023 | [Survey: Gao et al., 2023](https://arxiv.org/abs/2312.10997) |
| **[Medical Diagnostic & Clinical Decision Support](pages/medical-diagnostic-clinical-decision-support.md)** | Fuses patient electronic health records (EHR) text with massive biomedical literature databases, summarizing peer-reviewed drug interaction papers instantaneously to guide physicians through rare diagnostic pathways safely. | 2023 | [Singhal et al., 2023](https://arxiv.org/abs/2305.09617) |



## 🌟 Star History
<div align="center">
<a href="https://www.star-history.com/?repos=ishandutta2007/Awesome-RAG&type=date&legend=bottom-right">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-RAG&type=date&theme=dark&legend=bottom-right" />
<source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-RAG&type=date&legend=bottom-right" />
<img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-RAG&type=date&legend=bottom-right" />
</picture>
</a>
</div>
