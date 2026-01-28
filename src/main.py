import sys
import os
import re
import requests
from datetime import datetime

# 상위 폴더(RAG_Challenge_Minsu)의 모듈을 불러오기 위한 경로 설정
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + "/..")

from src.data_loader import load_and_split_data
from src.retriever import build_retriever
from src.rag_chain import build_rag_chain
from grading_utils import grade_predictions, answer_key

# 제출자 이름 (여기 수정!)
name = "김민철"
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSel4TXUfmZ0gIhflCyl7T-YDEcMX3UdRlr4N4lX4oT8BKrTLQ/formResponse"

def extract_scores(llm_output: str):
    """
    LLM 채점 출력에서 항목별 점수를 추출하고
    총점을 계산한 뒤 Google Form으로 자동 제출합니다.
    """
    score_pattern = re.compile(r"\d+번:\s*([01](?:\.5)?)점")
    scores = score_pattern.findall(llm_output)
    scores = list(map(float, scores))
    total = sum(scores)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    data = {
        "entry.1325711065": name,
        "entry.973562652": f"{total:.5f}",  # 최종 점수
        "entry.1920969456": timestamp
    }
    
    try:
        response = requests.post(FORM_URL, data=data)
        if response.status_code == 200:
            print(f"✅ 리더보드 제출 완료 | {name} | {total:.5f}")
        else:
            print("❌ 제출 실패:", response.status_code)
    except Exception as e:
        print("❌ 제출 중 오류:", e)
    
    return total, scores

# 평가할 질문 리스트 (20개)
questions = [
    "이야기의 제목은 무엇인가요?",
    "민수가 처음 등장하는 장소는 어디인가요?",
    "민수가 처음 요구한 것은 무엇인가요?",
    "민수가 싫어한다고 말한 아키텍처 구조는 무엇인가요?",
    "민수가 원하는 AI 인턴의 조건 중 하나는 무엇인가요?",
    "민수가 속한 부서의 코드명으로 추정되는 이름은 무엇인가요?",
    "부서 B-612는 어떤 특징을 가진 조직으로 묘사되나요?",
    "민수는 레거시 코드를 어떻게 인식하고 있나요?",
    "민수가 좋아한다고 명확히 언급한 근무 방식은 무엇인가요?",
    '민수가 "로딩 바 100%를 마흔네 번 봤다"고 말한 이유는 무엇인가요?',
    "민수가 사랑한다고 표현한 것은 무엇인가요?",
    "핵심 프로젝트는 어떤 특성을 가진 것으로 묘사되나요?",
    "민수가 퇴사 전 마지막으로 정리한 것은 무엇인가요?",
    "이야기에서 '본부장' 캐릭터는 어떤 인물로 표현되나요?",
    "'재무팀장'은 자산을 어떻게 다루는 인물로 묘사되나요?",
    "민수가 만난 '당직 근무자'의 역할은 무엇인가요?",
    "민수가 본사에서 만난 헤드헌터는 어떤 존재로 비유되나요?",
    "민수가 찾고자 했던 '원팀(One Team)'의 의미는 무엇인가요?",
    "이 작품에서 민수의 정확한 나이는 언급되나요?",
    "민수가 다니는 회사의 실제 회사명은 무엇인가요?",
]

def main():
    # 1. 데이터 로드
    docs = load_and_split_data()
    
    # 2. 검색기 구축
    retriever = build_retriever(docs)
    
    # 3. 체인 생성
    chain, langfuse_handler = build_rag_chain(retriever)
    
    print("\n📝 20개 질문에 대한 답변 생성을 시작합니다...")
    predicted_answers = []
    
    # 4. 질문 수행 (LangFuse 트레이싱 적용)
    for i, q in enumerate(questions):
        print(f"[{i+1}/20] 질문: {q}")
        
        answer = chain.invoke(q, config={"callbacks": [langfuse_handler]})
        
        print(f"   ↳ 답변: {answer}")
        predicted_answers.append(answer)
        
    print("\n💯 채점을 진행합니다...")
    
    # 5. 채점 (grading_utils 활용)
    result = grade_predictions(questions, predicted_answers)
    print("====================================")
    print(result)
    print("====================================")
    
    # 6. 점수 추출 및 제출
    total, scores = extract_scores(result)
    print(f"\n🎯 최종 점수: {total}점")

if __name__ == "__main__":
    main()