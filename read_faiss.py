import faiss

# Load the saved FAISS index from disk
index = faiss.read_index("family_vectorstore/index.faiss")

# Get the total number of entries (vectors)
total_entries = index.ntotal
print(f"Total entries: {total_entries}")