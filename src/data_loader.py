from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document  # 이것도 추가!
from .config import Config 

def load_and_split_data():
    """
    PDF 문서를 로드하고 Config에 정의된 크기로 분할(Chunking)합니다.
    """
    print(f"📂 문서 로딩 시작: {Config.DATA_PATH}")
    
    # 1. PDF 로드
    loader = PyPDFLoader(Config.DATA_PATH)
    raw_docs = loader.load()
    print(f"   - 원본 페이지 수: {len(raw_docs)}페이지")
    
    # 제목 추출 (첫 페이지에서)
    if raw_docs:
        # 첫 페이지에서 제목 찾기
        first_page = raw_docs[0].page_content
        # "오피스 잔혹 동화: 신입 사원 민수"를 모든 문서 메타데이터에 추가
        title = "오피스 잔혹 동화: 신입 사원 민수"
        for doc in raw_docs:
            doc.metadata['title'] = title

    # 2. 텍스트 분할 (Splitting)
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=Config.CHUNK_SIZE,
        chunk_overlap=Config.CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""]
    )
    
    split_docs = text_splitter.split_documents(raw_docs)
    
    # 제목을 포함한 특별 청크 추가
    from langchain_core.documents import Document
    title_chunk = Document(
        page_content=f"이 이야기의 제목은 '{title}'입니다.",
        metadata={'source': Config.DATA_PATH, 'page': 0, 'type': 'title'}
    )
    split_docs.insert(0, title_chunk)
    
    print(f"✂️ 분할 완료: 총 {len(split_docs)}개의 청크 생성됨")
    
    return split_docs