from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# HERE THIS WILL OPEN THE FILE FOR KNOWLEDGE BASE
with open(     
    "Data/knowledge.txt",   
    "r",
    encoding="utf-8"
) as f:

    knowledge = f.read()



# HERE TI WILL CONVER THE DATA INTO CHUNKS
chunks = knowledge.split(         
    "--------------------------------"
)

chunk_embeddings = model.encode(
    chunks,
    normalize_embeddings=True
)



# AFTER THE CHUNKING OPERAATION THIS FUNCTION RETRIVE THE TOP (3) RESULT AND PROVIDE THE BEST OUTPUT
def retrieve(query, top_k=3): 

    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    scores = (
        chunk_embeddings
        @ query_embedding
    )

    top_indices = np.argsort(
        -scores
    )[:top_k]

    context = "\n\n".join(
        [
            chunks[i]
            for i in top_indices
        ]
    )

    return context