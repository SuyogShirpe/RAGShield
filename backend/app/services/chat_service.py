import time
from app.llm.llm_service import call_llm, resolve_model_name
from app.llm.prompts import build_context, build_rag_message
from app.rag.retriever import retrieve_documents
from app.schemas.chat import ChatRequest, ChatResponse


def generate_answer(request: ChatRequest):
    start_time = time.time()
    user_query = request.query
    retrieved_documents = retrieve_documents(user_query, top_k=request.top_k)

    context = build_context(retrieved_documents)

    message = build_rag_message(user_query, context)

    model_name = resolve_model_name(request.model_name)
    answer = call_llm(messages=message, model=model_name, temperature=0.2)


    end_time = time.time()

    response_latency_ms = (end_time - start_time) * 1000

    chat_response = ChatResponse(
        answer = answer,
        retrieved_documents = retrieved_documents,
        model_name = model_name,
        latency_ms = response_latency_ms
    )

    return chat_response




    

    