from langchain_community.retrievers import BM25Retriever
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from .config import Config


class SimpleEnsembleRetriever:
    """
    BM25와 FAISS 결과를 결합하는 간단한 앙상블 검색기
    """
    def __init__(self, retrievers, weights):
        self.retrievers = retrievers
        self.weights = weights
    
    def invoke(self, query):
        """
        각 retriever에서 결과를 가져와서 가중치 기반으로 결합
        """
        all_docs = []
        
        # 각 retriever에서 문서 가져오기
        for retriever, weight in zip(self.retrievers, self.weights):
            docs = retriever.invoke(query)
            # 가중치를 문서에 추가 (나중에 정렬용)
            for doc in docs:
                doc.metadata['ensemble_score'] = weight
                all_docs.append(doc)
        
        # 중복 제거 (같은 content는 하나만 유지)
        seen = set()
        unique_docs = []
        for doc in all_docs:
            if doc.page_content not in seen:
                seen.add(doc.page_content)
                unique_docs.append(doc)
        
        return unique_docs


def build_retriever(docs):
    """
    문서 리스트를 받아 앙상블 검색기(BM25 + FAISS)를 구축하여 반환합니다.
    """
    print("🚀 검색 엔진 구축 시작 (BM25 + FAISS)...")

    # 1. 임베딩 모델 준비 (의미 검색용)
    embeddings = OpenAIEmbeddings(model=Config.EMBEDDING_MODEL)

    # 2. FAISS (Vector Store) 구축
    vectorstore = FAISS.from_documents(docs, embeddings)
    faiss_retriever = vectorstore.as_retriever(search_kwargs={"k": 8})
    print("   - FAISS 인덱스 생성 완료")

    # 3. BM25 (Keyword Search) 구축
    bm25_retriever = BM25Retriever.from_documents(docs)
    bm25_retriever.k = 8
    print("   - BM25 인덱스 생성 완료")

    # 4. 앙상블(Ensemble) 결합
    ensemble_retriever = SimpleEnsembleRetriever(
        retrievers=[bm25_retriever, faiss_retriever],
        weights=[0.5, 0.5]
    )
    
    print("✅ 앙상블 검색기 구축 완료!")
    return ensemble_retriever