 
# 📚 DAY 5 – Memory and RAG: An Agent That Remembers and Looks Things Up

## 👩‍🎓 Student Details

- **Name:** Janapa Yasaswini
- **Roll Number:** 24P31A0594
- **Department:** Computer Science and Engineering
- **University:** Aditya University
- **Program:** Drive Ready – AI Agents
- **Initiative:** One Person Company (OPC) 2026

---

## 📌 Project Overview

Day-5 focuses on implementing Memory and Retrieval-Augmented Generation (RAG) using Large Language Models.

The main objective is to develop AI systems that can retrieve relevant information from documents, generate answers based on retrieved knowledge, and remember previous conversations.

This work includes two practical implementations:

1. **PDF-Based RAG System:** Extracts information from PDF documents, converts text into embeddings, stores vectors using FAISS, and answers user questions using Groq LLM.
2. **Memory and RAG Agent:** Uses ChromaDB for storing and retrieving business FAQs and LangGraph checkpointers for maintaining conversation memory.

The project demonstrates how AI agents can retrieve external knowledge and maintain context across conversations.

---

## 🎯 Objectives

- Understand Retrieval-Augmented Generation (RAG).
- Learn the importance of conversational memory.
- Extract text from PDF documents.
- Understand document chunking and overlapping.
- Generate vector embeddings using Sentence Transformers.
- Store and retrieve embeddings using FAISS.
- Understand semantic similarity search.
- Implement question answering using Groq LLM.
- Explore ChromaDB as a vector database.
- Implement conversation memory using `InMemorySaver`.
- Understand the use of `thread_id` for maintaining separate conversations.

---

## 📝 Tasks Completed

### Task 1: Sentence Embeddings

- Imported Sentence Transformers.
- Loaded `all-MiniLM-L6-v2` and `all-mpnet-base-v2`.
- Converted text into numerical vector representations.
- Compared the dimensions of generated embeddings.

### Task 2: PDF Text Extraction

- Uploaded a PDF document.
- Extracted text using PyMuPDF (`fitz`).
- Implemented OCR using Tesseract.
- Used OCR when a PDF page did not contain extractable text.
- Combined extracted text into a single document.

### Task 3: Text Chunking

- Divided extracted PDF text into smaller chunks.
- Used a chunk size of 500 characters.
- Implemented an overlap of 100 characters.
- Prepared the chunks for embedding generation.

### Task 4: Vector Embeddings and FAISS

- Generated embeddings using `all-MiniLM-L6-v2`.
- Normalized the embeddings.
- Converted vectors into NumPy float32 arrays.
- Created a FAISS index using `IndexFlatIP`.
- Stored document vectors for similarity-based retrieval.

### Task 5: RAG-Based Question Answering

- Configured the Groq API.
- Generated embeddings for user questions.
- Retrieved the top 3 relevant document chunks.
- Passed retrieved context to the Groq LLM.
- Generated answers using only the supplied PDF context.
- Implemented an interactive question-answering loop.

### Task 6: Memory and RAG with ChromaDB

- Created a collection named `sweet_crumbs_faq`.
- Stored business policies and FAQs in ChromaDB.
- Implemented a custom `search_faq` tool.
- Retrieved relevant information based on customer questions.
- Integrated the FAQ search tool with a LangChain agent.
- Used `InMemorySaver` to maintain conversation memory.
- Used separate `thread_id` values for different customers.

---

## 🛠️ Tools and Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Sentence Transformers | Generating text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| all-mpnet-base-v2 | Embedding model comparison |
| PyMuPDF | PDF text extraction |
| Tesseract OCR | Extracting text from scanned pages |
| Pillow | Image processing |
| NumPy | Numerical operations |
| FAISS | Vector indexing and similarity search |
| Groq API | LLM-based answer generation |
| GPT-OSS-20B | Language model |
| ChromaDB | Vector database |
| LangChain | Agent and tool integration |
| LangGraph | Conversation memory and checkpointer |

---

## 💻 Implementation Details

### 1. PDF Text Extraction

Used PyMuPDF to extract text from uploaded PDF documents.

If a page does not contain extractable text, Tesseract OCR is used to recognize text from the page image.

### 2. Text Chunking

Implemented a custom `split_text()` function.

Configuration:

- Chunk Size: 500 characters
- Chunk Overlap: 100 characters

Chunking helps divide large documents into smaller and manageable sections.

### 3. Embedding Generation

Used Sentence Transformers to convert document chunks into numerical vectors.

```python
model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(
    chunks,
    convert_to_numpy=True,
    normalize_embeddings=True
)
```

### 4. FAISS Vector Indexing

Used FAISS to store and search document embeddings.

```python
index = faiss.IndexFlatIP(dimensions)
index.add(embeddings)
```

This allows similarity-based retrieval of relevant document chunks.

### 5. RAG Question Answering

Implemented two important functions:

- `retrieve_context(question)` – Retrieves relevant PDF chunks using vector similarity.
- `ask_pdf(question)` – Sends the retrieved context and user question to Groq LLM to generate an answer.

The system is instructed not to invent information that is unavailable in the PDF.

### 6. Conversational Memory and RAG

Used ChromaDB to store business FAQs and policies.

Implemented `search_faq()` to retrieve relevant information.

Integrated the search tool with a LangChain agent and used:

```python
checkpointer = InMemorySaver()
```

The `thread_id` identifies each conversation and allows the agent to maintain separate customer histories.

---

## 📤 Output / Results

### Task 1: PDF-Based RAG

**Input PDF:** The_Little_Lantern.pdf

The PDF contains a story about Arjun, his grandmother, and a lantern that helps a lost traveler find shelter.

**Example Questions:**

```text
Who is the main character in the story?

Why did Arjun's grandmother light the lantern?

How did the lantern help the traveler?

What lesson did Arjun learn?
```

**Expected Results:**

- Identifies Arjun as the main character.
- Explains the grandmother's reason for lighting the lantern.
- Describes how the traveler followed the lantern's light.
- Explains the importance of kindness and helping others.

### Task 2: Memory and RAG Agent

Example interactions:

```text
Customer: Hi, I'm Ravi. Do you deliver?

Customer: Does the plum cake have nuts?

Customer: What's my name, and will I pay for delivery?
```

The agent retrieves bakery policies from ChromaDB and uses conversation memory to remember the customer within the same thread.

---

## 📚 Key Learnings

- Understood the concept of Retrieval-Augmented Generation.
- Learned how to extract information from PDF documents.
- Practiced OCR-based text extraction.
- Understood chunking and overlapping.
- Learned how embeddings represent semantic meaning.
- Explored FAISS vector indexing.
- Implemented semantic similarity search.
- Connected retrieved context with Groq LLM.
- Learned how to build a PDF question-answering system.
- Explored ChromaDB for knowledge storage.
- Understood conversational memory and checkpointers.
- Learned how `thread_id` maintains separate conversation histories.

---

## 🚀 Conclusion

Through Day-5, I gained practical experience in building RAG-based applications and memory-enabled AI agents.

I learned how to process PDF documents, generate embeddings, retrieve relevant information using vector databases, and generate context-grounded answers using Groq LLM.

I also explored how ChromaDB and LangGraph checkpointers can be used together to create AI agents that retrieve business knowledge and remember previous customer conversations.

---

## 👩‍💻 Submitted By

**Janapa Yasaswini**

**Roll Number:** 24P31A0594

**Department:** Computer Science and Engineering

**University:** Aditya University

**Program:** Drive Ready – AI Agents

**Initiative:** One Person Company (OPC) 2026

---

## 📄 License

This project is intended for educational and learning purposes.
