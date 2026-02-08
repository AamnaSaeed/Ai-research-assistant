
import tkinter as tk
from tkinter import filedialog, ttk, messagebox
from app.config import get_embedding_model, get_vectorstore
from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

class SemanticSearchGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Research Assistant – Semantic Search")

        self.documents = []
        self.vectorstore = None

        self.build_ui()

    def build_ui(self):
        # Dataset upload
        ttk.Button(self.root, text="Upload Documents", command=self.load_docs).pack(pady=5)
        self.dataset_info = tk.Label(self.root, text="No dataset loaded")
        self.dataset_info.pack()

        # Embedding model selection
        ttk.Label(self.root, text="Embedding Model").pack()
        self.embedding_choice = ttk.Combobox(
            self.root,
            values=[
                "sentence-transformers/all-MiniLM-L6-v2",
                "sentence-transformers/all-mpnet-base-v2"
            ]
        )
        self.embedding_choice.current(0)
        self.embedding_choice.pack()

        # Vector DB selection
        ttk.Label(self.root, text="Vector Store").pack()
        self.db_choice = ttk.Combobox(self.root, values=["FAISS", "Chroma"])
        self.db_choice.current(0)
        self.db_choice.pack()

        ttk.Button(self.root, text="Create Vector Store", command=self.create_store).pack(pady=5)

        # Query section
        ttk.Label(self.root, text="Query").pack()
        self.query_box = tk.Entry(self.root, width=60)
        self.query_box.pack()

        ttk.Label(self.root, text="Top-K Results").pack()
        self.topk = tk.Spinbox(self.root, from_=1, to=10)
        self.topk.pack()

        ttk.Button(self.root, text="Search", command=self.search).pack(pady=5)

        self.output = tk.Text(self.root, height=15, width=80)
        self.output.pack()

    def load_docs(self):
        files = filedialog.askopenfilenames(filetypes=[("Text Files", "*.txt")])
        self.documents = []

        for file in files:
            with open(file, "r", encoding="utf-8") as f:
                self.documents.append(Document(page_content=f.read(), metadata={"source": file}))

        self.dataset_info.config(
            text=f"Loaded {len(self.documents)} documents"
        )

    def create_store(self):
        if len(self.documents) < 10:
            messagebox.showerror("Error", "Upload at least 10 documents")
            return

        embedder = get_embedding_model(self.embedding_choice.get())
        self.vectorstore = get_vectorstore(self.db_choice.get(), self.documents, embedder)
        messagebox.showinfo("Success", "Vector store created")

    def search(self):
        if not self.vectorstore:
            return

        k = int(self.topk.get())
        query = self.query_box.get()

        results = self.vectorstore.similarity_search(query, k=k)

        self.output.delete("1.0", tk.END)
        for i, doc in enumerate(results, 1):
            self.output.insert(tk.END, f"{i}. {doc.metadata['source']}\n")
            self.output.insert(tk.END, doc.page_content[:300] + "\n\n")
