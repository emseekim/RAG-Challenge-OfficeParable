import os
from dotenv import load_dotenv

# .env 파일 로드 (환경변수 세팅)
load_dotenv()

class Config:
    # 1. API 키 설정
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # LangFuse 설정 (트레이싱용)
    LANGFUSE_SECRET_KEY = os.getenv("LANGFUSE_SECRET_KEY")
    LANGFUSE_PUBLIC_KEY = os.getenv("LANGFUSE_PUBLIC_KEY")
    LANGFUSE_HOST = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")

    # 2. 데이터 경로 설정
    # 현재 실행 위치(RAG_Challenge_Minsu) 기준
    DATA_PATH = "data/신입사원민수.pdf"
    
    # 3. 모델 설정
    MODEL_NAME = "gpt-4o-mini"  # 비용 효율적인 모델 사용
    EMBEDDING_MODEL = "text-embedding-3-small" # 성능 좋은 임베딩 모델

    # 4. 청킹(Chunking) 파라미터 (★중요: 점수에 영향)
    # 문서를 자르는 크기입니다. 
    # 너무 작으면 문맥이 잘리고, 너무 크면 검색 정확도가 떨어집니다.
    CHUNK_SIZE = 800 
    CHUNK_OVERLAP = 150 # 잘린 부분끼리 겹치는 구간 (문맥 끊김 방지)