

def build_context(retrieved_documents):
    context = ""
    for doc in  retrieved_documents:
        context += f"Document ID: {doc['document_id']}\n"
        context += f"filename: {doc['filename']}\n"
        context += f"Chunk_index: {doc['chunk_index']}\n"
        context += f"Content: {doc['content']}\n"
        context += f"Distance: {doc['distance']}\n"

    return context

def build_rag_message(query, context):
    message = [{
        "role" : "system",
        "content" : f"""You are a helpful assistant that provides answers based on the provided context. If the answer is not contained within the 
        context, respond with "I don't know. " Cite your sources.
        
        Context: {context}

        Query: {query}

        Answer: """
    }]

    return message