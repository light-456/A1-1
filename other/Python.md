
전체 개념을 아주 쉽게 이해하기 (큰 그림)
이 과제는 두 가지를 배우는 거예요.
Python으로 “프롬프트(짧은 지시문)”를 모아서 관리하는 작은 프로그램 만들기.
만든 코드를 Git과 GitHub로 버전(변화 기록) 관리하기.
비유: 프로그램은 "프롬프트를 담는 책상(상자들)"이에요. Git은 그 책상을 언제 어떻게 바꿨는지 사진을 남기는 앨범이에요.
핵심 아이디어와 구성 요소
데이터: 프롬프트 여러 개를 컴퓨터에 저장 (프로그램이 실행되는 동안만 유지). 각각은:
제목(title), 내용(content), 카테고리(category), 즐겨찾기(favorite)
기능(메뉴): 추가, 목록 보기, 카테고리별 보기, 검색, 상세 보기, 즐겨찾기 관리, 종료
코드 구조: 기능마다 작은 함수로 나눠서 만들기 (예: show_menu(), add_prompt() 등)
Git: 작업할 때마다 "저장(커밋)"하고, 새로운 기능은 브랜치(branch) 만들어서 작업한 뒤 main에 합치기(merge)
파이썬 아주 기초(초등학생 수준으로)
print("안녕") : 화면에 글자를 보여주는 명령
예:
print("Hello") # 화면에 Hello를 보여줘요

변수: 상자 하나. 값을 넣어둠.
예:
name = "민수" # name 상자에 "민수"를 넣음

리스트: 물건 여러 개를 줄줄이 담는 상자(목록)
예:
nums = [1, 2, 3] # 숫자 1,2,3을 담은 목록

딕셔너리: 이름표 붙은 상자(속성들)
예:
prompt = {"title":"블로그 도우미", "content":"...", "category":"텍스트", "favorite":False}

prompt는 제목, 내용, 카테고리, 즐겨찾기 여부를 가진 하나의 프롬프트
반복문(반복): 같은 일을 여러 번 할 때 사용
예:
for p in prompts:
print(p["title"]) # prompts 안의 모든 프롬프트 제목을 차례로 보여줘요

조건문(만약 ~라면): 상황에 따라 다르게 행동
예:
if favorite:
print("⭐") # 즐겨찾기면 별을 출력

함수: 작고 독립적인 작업(기능)을 묶은 것. 이름 불러서 실행.
예:
def show_menu():
    print("1. 추가 2. 목록 0. 종료")

아주 간단한 프로그램 흐름 예시 (코드 조각 + 설명)
기본 데이터(시작할 때 미리 넣어두는 3개)
prompts = [
{"title":"블로그 글", "content":"블로그 작성 지시문...", "category":"텍스트 생성", "favorite":False},
{"title":"제품 썸네일", "content":"이미지 생성 키워드...", "category":"이미지 생성", "favorite":False},
{"title":"IT 컨설턴트", "content":"페르소나 설명...", "category":"페르소나", "favorite":False},
]
시작할 때 이 세 개가 프로그램 안에 있어요.
메뉴 보여주기와 입력 받기
def show_menu():
print("=== 나만의 프롬프트 관리 ===")
print("1. 프롬프트 추가")
print("2. 프롬프트 목록")
print("3. 카테고리별 조회")
print("4. 검색")
print("5. 상세 보기")
print("6. 즐겨찾기 관리")
print("7. 즐겨찾기 목록")
print("0. 종료")
사용자가 번호를 입력하면 해당 기능을 실행해요.
프롬프트 추가(간단한 예)
def add_prompt(prompts):
    title = input("제목: ").strip()
    while not title:
        title = input("제목을 입력하세요: ").strip()
content = input("내용: ").strip()
while not content:
        content = input("내용을 입력하세요: ").strip()
category = input("카테고리: ").strip()
if not category:
    category = "기타"
prompts.append({
    "title":title, 
    "content":content, 
    "category":category, 
    "favorite":False
    })
print("프롬프트가 추가되었습니다!")
설명: input()은 사용자가 키보드로 입력하게 함. strip()은 앞뒤 공백 제거.
입력이 비어있으면 다시 물어보도록 while로 처리했어요.
Git과 GitHub을 아주 쉽게 설명 (명령어와 의미)
Git은 내 코드 변화를 차곡차곡 기록하는 도구(타임머신)
GitHub은 그 기록을 인터넷에 올리는 곳(공개 서랍장)
꼭 알아야 할 명령어와 쉬운 의미:
git init : 새 프로젝트에 Git 사용 시작 (저장소 만들기)
git add . : 변경한 파일들을 "다음 저장(스냅샷)에 포함"하겠다고 표시
git commit -m "메시지" : 실제로 변경을 기록(스냅샷 찍기)
git branch 이름 : 새 작업 브랜치 만들기
git checkout 브랜치 : 다른 작업공간(브랜치)으로 이동
git merge 브랜치 : 다른 브랜치에서 한 작업을 현재 브랜치에 합치기
git push : 내 로컬 기록을 GitHub에 올리기
git clone URL : GitHub에 있는 저장소를 내 컴퓨터로 복사해오기
git pull : GitHub의 최신 변경을 내 컴퓨터로 가져오기
실전 팁: 기능 하나 완성할 때마다(commit), 의미 있는 설명(메시지)을 적으세요. 최소 10번 나눠 커밋해야 합니다.
실제 작업 순서(단계별 계획)
준비
Python 설치(버전 3.10 이상), VSCode 설치, Git 설치
VSCode에 Python 확장 설치
터미널에서 python --version, git --version 확인
프로젝트 시작
폴더 만들기, git init, README.md 추가, .gitignore 추가, 첫 커밋
GitHub에 새 저장소 만들고 원격 연결 후 push
기본 프로그램 만들기 (main 브랜치)
prompts 기본 데이터 3개 넣기
show_menu(), main loop 작성
print("Hello")로 실행 확인
커밋
기능별로 브랜치 만들어서 작업 (각 기능을 브랜치에서 작업하고 merge)
예: feature/list 브랜치: 목록 출력 기능 구현 → 커밋 여러 번 → main으로 merge
feature/add: 추가 기능, feature/search, feature/detail, feature/favorite 등
각 기능 완료 후 main에 병합
이렇게 하면 최소 1회 이상 브랜치 생성/병합 기록 만들 수 있어요.
테스트: 메뉴 잘 나오는지, 잘못된 입력 처리되는지 확인
스크린샷 찍기: VSCode, Python 버전, Git 로그, 프로그램 실행 화면
마무리: README에 실행 방법과 기능 설명 쓰기, GitHub에 최종 업로드
커밋을 10개 이상 만드는 팁 (예시)
1: 프로젝트 초기화 + README 추가
2: 기본 데이터(prompts 3개) 추가
3: 메뉴 구조와 main loop 작성
4: 프롬프트 추가 기능 구현
5: 목록 보기 기능(브랜치에서 작업 후 merge)
6: 카테고리별 조회 기능
7: 검색 기능
8: 상세 보기 기능
9: 즐겨찾기 추가/해제 기능
10: README 업데이트 + 스크린샷 추가
필요하면 각 기능을 더 작은 단계로 나눠 커밋하세요.
테스트 체크리스트 (과제 기준 맞는지 확인)
Python 3.10 이상에서 실행되는지
메뉴가 잘 나오고 번호 입력으로 동작하는지
기본 데이터(3개 이상)가 시작 시 존재하는지
추가, 목록, 카테고리 조회, 검색, 상세 보기, 즐겨찾기 동작하는지
기능별로 함수로 분리했는지
GitHub에 업로드했는지
git log --oneline --graph 스크린샷에서 여러 커밋과 브랜치/병합이 보이는지
보너스(원하면 추가)
프로그램 종료 후에도 데이터 유지하려면 JSON 파일로 저장/불러오기 기능 추가(보너스1).
수정/삭제, 조회수 기록 등도 추가 가능(보너스2).
원하면 JSON로 저장하는 코드 예도 도와줄게요.
마무리 격려
처음엔 어렵게 느껴져도, 작은 기능 하나씩 만들면 금방 익숙해져요.
먼저 간단한 print, 리스트, 딕셔너리, 함수만 이해해도 나머지는 연결돼요.
제가 바로 예제 코드를 단계별로 같이 만들어 드릴게요. 어느 부분부터 시작할까요? (예: "먼저 메뉴 틀부터 만들자" 또는 "프롬프트 데이터 구조부터 보여줘")


기본 개념부터 좀 더 자세히 알려주면 좋겠어.

먼저 메뉴 틀부터 만들자


좋아요! 먼저 기본 개념을 좀 더 친절하게 정리한 뒤, 메뉴 틀(실행되는 콘솔 메뉴 + 입력 처리)을 함께 구현해볼게요. 이 단계에서는 아직 각 기능의 세부 동작은 구현하지 않고, 사용자가 번호를 입력했을 때 올바르게 처리되는 구조만 만듭니다. 차근차근 하면 금방 익숙해질 거예요. 잘하고 있어요! 😊

간단한 개념 정리(메뉴 틀과 관련된 것들)
- 함수(function): 할 일을 묶어둔 상자. 필요할 때 이름을 불러 실행한다. 예: show_menu()
- 리스트(list): 여러 개 항목을 차례대로 담는 상자. prompts = [p1, p2, ...]
- 딕셔너리(dict): 항목 하나의 속성들을 이름표로 묶는 상자. 예: {"title":..., "content":..., "category":..., "favorite":...}
- 반복문(while True): 메뉴처럼 계속해서 반복할 때 사용. 내부에서 break로 종료.
- 입력(input): input("메시지")로 사용자 입력을 받음. 숫자 입력은 정수 변환(int) 시도하고 예외 처리 필요.
- 예외 처리(try/except): 사용자가 숫자 대신 문자 입력해도 프로그램이 멈추지 않게 처리.

이제 메뉴 틀 코드(파이썬) — 실행하면 메뉴가 계속 나오고, 잘못된 입력엔 안내 메시지를 보여줍니다.
(아래 코드를 그대로 복사해서 .py 파일에 붙여넣고 실행해보세요.)

코드:
```
# prompts 기본 데이터(프로그램 시작 시 자동 등록되는 예시 3개)
prompts = [
    {"title": "블로그 글 작성 도우미", "content": "주제에 대해 SEO 최적화 블로그 글 작성...", "category": "텍스트 생성", "favorite": False},
    {"title": "제품 썸네일 생성", "content": "제품 특징을 강조하는 이미지 키워드...", "category": "이미지 생성", "favorite": False},
    {"title": "IT 컨설턴트 페르소나", "content": "전문가 톤으로 조언해주는 페르소나...", "category": "페르소나", "favorite": False},
]

def show_menu():
    print("\n=== 나만의 프롬프트 관리 ===")
    print("1. 프롬프트 추가")
    print("2. 프롬프트 목록")
    print("3. 카테고리별 조회")
    print("4. 프롬프트 검색")
    print("5. 프롬프트 상세 보기")
    print("6. 즐겨찾기 추가/해제")
    print("7. 즐겨찾기 목록")
    print("0. 종료")

# 각 기능은 아직 미구현 상태로 자리 표시자 함수만 둡니다.
def add_prompt(prompts):
    print("[프롬프트 추가] 기능은 아직 구현 전입니다.")

def show_list(prompts):
    print("[프롬프트 목록] 기능은 아직 구현 전.")

def category_view(prompts):
    print("[카테고리별 조회] 기능은 아직 구현 전.")

def search_prompt(prompts):
    print("[프롬프트 검색] 기능은 아직 구현 전.")

def show_detail(prompts):
    print("[프롬프트 상세 보기] 기능은 아직 구현 전.")

def toggle_favorite(prompts):
    print("[즐겨찾기 추가/해제] 기능은 아직 구현 전.")

def show_favorites(prompts):
    print("[즐겨찾기 목록] 기능은 아직 구현 전.")

def handle_choice(choice, prompts):
    if choice == 1:
        add_prompt(prompts)
    elif choice == 2:
        show_list(prompts)
    elif choice == 3:
        category_view(prompts)
    elif choice == 4:
        search_prompt(prompts)
    elif choice == 5:
        show_detail(prompts)
    elif choice == 6:
        toggle_favorite(prompts)
    elif choice == 7:
        show_favorites(prompts)
    elif choice == 0:
        print("프로그램을 종료합니다. 잘했어요! 👏")
    else:
        print("알 수 없는 선택입니다. 메뉴 번호를 다시 선택하세요.")

def main():
    while True:
        show_menu()
        user_input = input("선택: ").strip()
        # 숫자 변환을 안전하게 처리
        try:
            choice = int(user_input)
        except ValueError:
            print("숫자를 입력하세요. 예: 1, 2, 0")
            continue

        if choice == 0:
            handle_choice(choice, prompts)
            break  # 반복문 종료 -> 프로그램 종료
        else:
            handle_choice(choice, prompts)
            # 각 기능 수행 후 다시 메뉴로 돌아감

if __name__ == "__main__":
    main()
```

코드 설명(중요 부분만 쉽게):
- prompts: 시작할 때 들어있는 예시 3개 프롬프트입니다.
- show_menu(): 메뉴를 화면에 출력합니다.
- input("선택: "): 사용자가 번호를 입력하게 함.
- try/except: 사용자가 숫자가 아닌 것을 입력했을 때 프로그램이 멈추지 않고 안내 메시지를 보여주게 합니다.
- handle_choice(): 입력한 번호에 따라 해당 기능(현재는 자리표시자)을 호출합니다.
- main(): 프로그램의 메인 반복문. 0을 입력하면 종료합니다.

다음으로 무엇을 할까요?
- 원하면 지금 바로 "프롬프트 목록 출력(show_list)" 기능을 구현해 드릴게요. 목록에는 번호, [카테고리] 제목, 즐겨찾기(⭐) 표시를 넣을 수 있어요.
- 아니면 "프롬프트 추가(add_prompt)"를 먼저 구현해서 실제로 데이터를 추가할 수도 있어요.

어떤 기능을 먼저 구현할까요? 선택하시면 그 기능을 초등학생 수준으로 쉽게 설명하며 함께 코드를 완성해 드릴게요. 잘 하고 있어요 — 계속 해봅시다! 🚀