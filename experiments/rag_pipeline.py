"""
RAG (Retrieval-Augmented Generation) Pipeline using LangChain and FAISS
"""
import os
from typing import List, Tuple
import logging

try:
    from langchain.document_loaders import DirectoryLoader, TextLoader
    from langchain.text_splitter import CharacterTextSplitter
    from langchain.embeddings import HuggingFaceEmbeddings
    from langchain.vectorstores import FAISS
    from langchain.chains import RetrievalQA
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    logging.warning("LangChain not installed. Install with: pip install langchain faiss-cpu")

logger = logging.getLogger(__name__)

class RAGPipeline:
    """
    Retrieval-Augmented Generation pipeline
    Combines document retrieval with language model generation
    """
    
    def __init__(self, model_name: str = "llama2", embedding_model: str = "all-MiniLM-L6-v2"):
        """
        Initialize RAG pipeline
        
        Args:
            model_name: LLM model name
            embedding_model: Hugging Face embedding model
        """
        self.model_name = model_name
        self.embedding_model = embedding_model
        self.vector_store = None
        self.retriever = None
        self.qa_chain = None
        
        if LANGCHAIN_AVAILABLE:
            self.embeddings = HuggingFaceEmbeddings(model_name=embedding_model)
    
    def load_documents(self, directory_path: str, file_pattern: str = "*.txt") -> List:
        """
        Load documents from directory
        
        Args:
            directory_path: Path to directory containing documents
            file_pattern: File pattern to match (default: *.txt)
        
        Returns:
            List of loaded documents
        """
        if not LANGCHAIN_AVAILABLE:
            raise ImportError("LangChain is required for RAG pipeline")
        
        try:
            loader = DirectoryLoader(
                directory_path,
                glob=file_pattern,
                loader_cls=TextLoader
            )
            documents = loader.load()
            logger.info(f"Loaded {len(documents)} documents from {directory_path}")
            return documents
        
        except Exception as e:
            logger.error(f"Error loading documents: {str(e)}")
            return []
    
    def process_documents(self, documents: List, chunk_size: int = 1000, overlap: int = 200) -> List:
        """
        Split documents into chunks for better retrieval
        
        Args:
            documents: List of documents to process
            chunk_size: Size of text chunks
            overlap: Overlap between chunks
        
        Returns:
            List of text chunks
        """
        if not LANGCHAIN_AVAILABLE:
            raise ImportError("LangChain is required for RAG pipeline")
        
        splitter = CharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=overlap
        )
        
        texts = splitter.split_documents(documents)
        logger.info(f"Split documents into {len(texts)} chunks")
        return texts
    
    def build_vector_store(self, texts: List, persist_path: str = None) -> FAISS:
        """
        Build FAISS vector store from text chunks
        
        Args:
            texts: List of text chunks
            persist_path: Optional path to persist vector store
        
        Returns:
            FAISS vector store instance
        """
        if not LANGCHAIN_AVAILABLE:
            raise ImportError("LangChain is required for RAG pipeline")
        
        try:
            self.vector_store = FAISS.from_documents(texts, self.embeddings)
            
            if persist_path:
                self.vector_store.save_local(persist_path)
                logger.info(f"Vector store persisted to {persist_path}")
            
            logger.info("FAISS vector store built successfully")
            return self.vector_store
        
        except Exception as e:
            logger.error(f"Error building vector store: {str(e)}")
            return None
    
    def load_vector_store(self, persist_path: str) -> FAISS:
        """
        Load pre-built vector store
        
        Args:
            persist_path: Path to persisted vector store
        
        Returns:
            Loaded FAISS vector store
        """
        if not LANGCHAIN_AVAILABLE:
            raise ImportError("LangChain is required for RAG pipeline")
        
        try:
            self.vector_store = FAISS.load_local(persist_path, self.embeddings)
            logger.info(f"Vector store loaded from {persist_path}")
            return self.vector_store
        
        except Exception as e:
            logger.error(f"Error loading vector store: {str(e)}")
            return None
    
    def create_retriever(self, k: int = 4):
        """
        Create retriever from vector store
        
        Args:
            k: Number of documents to retrieve
        
        Returns:
            Retriever instance
        """
        if not self.vector_store:
            raise ValueError("Vector store not initialized")
        
        self.retriever = self.vector_store.as_retriever(search_kwargs={"k": k})
        logger.info(f"Retriever created with k={k}")
        return self.retriever
    
    def retrieve_documents(self, query: str, k: int = 4) -> List[Tuple[str, float]]:
        """
        Retrieve relevant documents for a query
        
        Args:
            query: Search query
            k: Number of documents to retrieve
        
        Returns:
            List of (document, score) tuples
        """
        if not self.vector_store:
            raise ValueError("Vector store not initialized")
        
        try:
            results = self.vector_store.similarity_search_with_score(query, k=k)
            logger.info(f"Retrieved {len(results)} documents for query: {query}")
            return results
        
        except Exception as e:
            logger.error(f"Error retrieving documents: {str(e)}")
            return []
    
    def generate_qa_response(self, query: str, retrieved_docs: List = None) -> str:
        """
        Generate answer using retrieved documents
        
        Args:
            query: User query
            retrieved_docs: Pre-retrieved documents (optional)
        
        Returns:
            Generated answer
        """
        if retrieved_docs is None:
            retrieved_docs = self.retrieve_documents(query)
        
        context = "\n".join([doc[0].page_content for doc in retrieved_docs])
        
        prompt = f"""Based on the following documents, answer this question:

DOCUMENTS:
{context}

QUESTION: {query}

ANSWER:"""
        
        return prompt
    
    def full_rag_pipeline(self, query: str, k: int = 4) -> dict:
        """
        Execute full RAG pipeline: retrieve + generate
        
        Args:
            query: User query
            k: Number of documents to retrieve
        
        Returns:
            Dictionary with retrieved documents and context
        """
        retrieved = self.retrieve_documents(query, k=k)
        prompt = self.generate_qa_response(query, retrieved)
        
        return {
            "query": query,
            "retrieved_documents": [(doc[0].page_content[:100] + "...", doc[1]) for doc in retrieved],
            "context_prompt": prompt,
            "num_docs_retrieved": len(retrieved)
        }

# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Initialize pipeline
    pipeline = RAGPipeline()
    
    # Example: Load documents from a directory
    # documents = pipeline.load_documents("./documents/")
    # texts = pipeline.process_documents(documents)
    # pipeline.build_vector_store(texts, persist_path="./vector_store/")
    
    print("RAG Pipeline initialized successfully")
