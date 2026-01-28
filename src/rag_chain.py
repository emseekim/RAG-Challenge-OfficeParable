from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langfuse.langchain import CallbackHandler
from .config import Config
import os  # 이 줄 추가

def format_docs(docs):
    """
    검색된 문서 리스트를 하나의 문자열로 합칩니다.
    """
    return "\n\n".join([doc.page_content for doc in docs])

import os

def build_rag_chain(retriever):
    """
    Retriever와 LLM을 연결하여 RAG 체인을 생성합니다.
    LangFuse 콜백을 포함하여 트레이싱을 활성화합니다.
    """
    
    # 1. LangFuse 환경변수 설정
    os.environ["LANGFUSE_SECRET_KEY"] = Config.LANGFUSE_SECRET_KEY
    os.environ["LANGFUSE_PUBLIC_KEY"] = Config.LANGFUSE_PUBLIC_KEY
    os.environ["LANGFUSE_HOST"] = Config.LANGFUSE_HOST
    
    # 2. LangFuse 핸들러 설정 (환경변수에서 자동으로 읽음)
    langfuse_handler = CallbackHandler()
    
    # 2. LLM 설정
    llm = ChatOpenAI(
        model=Config.MODEL_NAME,
        temperature=0,
        callbacks=[langfuse_handler] # ★ 여기에 핸들러 장착
    )

    # 3. 프롬프트 (가장 중요: '없는 정보' 처리)
    template = """
    당신은 정확한 정보를 전달하는 AI 어시스턴트입니다.
    아래 제공된 [문맥(Context)]만을 사용하여 질문에 답하세요.

    규칙:
    1. 문맥에서 질문과 관련된 **핵심 단어**를 먼저 찾으세요.
    2. 핵심 단어가 있다면, 그 단어를 **반드시 포함**하여 답하세요.
    3. 문맥에 답이 없으면 "없는 정보"라고 답하세요.
    4. 답변은 **한 문장**으로 간결하게 작성하세요.

    예시:
    - 질문: "민수가 싫어한 구조는?"
    - 문맥: "모놀리식 구조는 싫어"
    - 답변: "모놀리식 구조"

    [문맥(Context)]:
    {context}

    질문: {question}
    답변:
    """
    prompt = ChatPromptTemplate.from_template(template)

    # 4. 체인 구성 (LCEL)
    # 주의: 사용자님이 만든 SimpleEnsembleRetriever는 invoke 메서드를 직접 호출해야 합니다.
    rag_chain = (
        {
            "context": (lambda q: format_docs(retriever.invoke(q))), 
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    print("🔗 RAG 체인 조립 완료!")
    return rag_chain, langfuse_handler