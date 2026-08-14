import os
import json
import sys

# Windows 환경 등에서 이모지(⭐) 및 다국어 입력/출력 시 인코딩 오류가 발생하는 것을 방지하기 위해 입출력을 UTF-8로 설정합니다.
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8')
    if hasattr(sys.stdin, 'reconfigure'):
        sys.stdin.reconfigure(encoding='utf-8')
except Exception:
    pass

DB_FILE = "prompts.json"

CATEGORIES = ["텍스트 생성", "이미지 생성", "영상 생성", "페르소나", "자동화", "기타"]

# 기본 프롬프트 데이터(프로그램 최초 실행 시 자동 등록되는 사용자 실제 데이터)
DEFAULT_PROMPTS = [
    {
        "title": "회의록 요약 지시문",
        "content": "첨부한 회의록을 요약하되, 가독성이 높은 표(Table) 형식을 적극 활용하고, 향후 과제(Action Item)는 담당자와 마감일을 명시한 표로 정리해 줘.",
        "category": "텍스트 생성",
        "favorite": False,
        "views": 0
    },
    {
        "title": "사람 안의 빛 - Intro 번아웃 이미지",
        "content": "cinematic realistic photo of a exhausted 30s Korean female firefighter in orange official jacket holding folder files, walking fast down a chaotic busy office corridor, cold blue and gray color grading, soft motion blur background, realistic skin texture, volumetric indoor lighting, shot on 35mm lens, f/2.8, depth of field, 8k resolution --ar 16:9 --style raw --v 6.1",
        "category": "이미지 생성",
        "favorite": False,
        "views": 0
    },
    {
        "title": "회의록 정리 전문가 페르소나",
        "content": "당신은 10년 경력의 기업 회의 기록 전문가입니다. 회의 내용을 객관적이고 정확하게 요약하며, 결정사항, 의견 차이, 향후 과제(Action Items)를 명확히 구분하고, 실무자가 즉시 활용할 수 있는 보고서를 작성합니다. 정확함을 친절함보다 우선시하며 비즈니스 개조식 문체로 작성하세요.",
        "category": "페르소나",
        "favorite": False,
        "views": 0
    },
    {
        "title": "사람 안의 빛 - Intro 비디오",
        "content": "Slow camera dolly backward following the woman walking forward, documents subtly moving in her hand, blurred office workers walking past in background, cinematic documentary lighting, subtle lens flare, 24fps smooth video",
        "category": "영상 생성",
        "favorite": False,
        "views": 0
    },
    {
        "title": "영화 회의록 자동화 기획",
        "content": "나는 4명이 모여서 '어떤 영화를 볼 것인가' 회의한 내용을 자동으로 정리하고 알림을 보내는 시스템을 만들 거야. 코딩 없이 Trigger(시작 이벤트)와 Action(처리 동작)을 연결해서 반복 업무를 자동화하는 Make와 Zapier를 사용할 예정이야.",
        "category": "자동화",
        "favorite": False,
        "views": 0
    },
    {
        "title": "나만의 프롬프트 보관함 기획",
        "content": "파이썬 및 깃 기초를 활용해 검색, 조회, 즐겨찾기를 할 수 있는 나만의 프롬프트 보관함 프로그램을 개발한다.",
        "category": "텍스트 생성",
        "favorite": False,
        "views": 0
    }
]

prompts = []

def load_prompts():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return list(DEFAULT_PROMPTS)
    else:
        save_prompts(DEFAULT_PROMPTS)
        return list(DEFAULT_PROMPTS)

def save_prompts(prompts_list):
    try:
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(prompts_list, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"데이터 저장 중 오류가 발생했습니다: {e}")

def show_menu():
    print("\n=== 나만의 프롬프트 관리 ===")
    print("1. 프롬프트 추가")
    print("2. 프롬프트 목록")
    print("3. 카테고리별 조회")
    print("4. 프롬프트 검색")
    print("5. 프롬프트 상세 보기")
    print("6. 즐겨찾기 관리")
    print("7. 즐겨찾기 목록")
    print("8. 프롬프트 수정/삭제")
    print("9. 인기 프롬프트 순위 (조회수)")
    print("10. Markdown 파일로 내보내기")
    print("0. 종료")

def show_list(prompts_list):
    if not prompts_list:
        print("등록된 프롬프트가 없습니다.")
        return False
    for i, p in enumerate(prompts_list, start=1):
        star = " ⭐" if p.get("favorite", False) else ""
        print(f"{i}. [{p['category']}] {p['title']}{star}")
    return True

def get_non_empty_input(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("입력값이 비어있습니다. 다시 입력해주세요.")

def select_category():
    while True:
        print("\n카테고리 선택:")
        for i, cat in enumerate(CATEGORIES, start=1):
            print(f"{i}) {cat}")
        choice = input("선택: ").strip()
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(CATEGORIES):
                selected = CATEGORIES[idx]
                if selected == "기타":
                    custom_cat = get_non_empty_input("카테고리 직접 입력: ")
                    return custom_cat
                return selected
            else:
                print("1에서 6 사이의 숫자를 선택해주세요.")
        except ValueError:
            print("숫자를 입력해주세요.")

def add_prompt(prompts_list):
    print("\n=== 프롬프트 추가 ===")
    title = get_non_empty_input("제목: ")
    content = get_non_empty_input("내용: ")
    category = select_category()

    prompts_list.append({
        "title": title,
        "content": content,
        "category": category,
        "favorite": False,
        "views": 0
    })
    save_prompts(prompts_list)
    print("프롬프트가 추가되었습니다!")

def category_view(prompts_list):
    print("\n=== 카테고리별 조회 ===")
    print("조회할 카테고리 선택:")
    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"{i}) {cat}")
    choice = input("선택: ").strip()
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(CATEGORIES):
            selected = CATEGORIES[idx]
        else:
            print("잘못된 입력입니다.")
            return
    except ValueError:
        print("잘못된 입력입니다.")
        return

    if selected == "기타":
        filtered = [p for p in prompts_list if p["category"] not in CATEGORIES[:-1]]
    else:
        filtered = [p for p in prompts_list if p["category"] == selected]

    print(f"\n[{selected}] 카테고리 프롬프트:")
    if show_list(filtered):
        print(f"\n총 {len(filtered)}개의 프롬프트")

def search_prompt(prompts_list):
    print("\n=== 프롬프트 검색 ===")
    keyword = input("검색어: ").strip()
    if not keyword:
        print("검색어를 입력하세요.")
        return

    result = [
        p for p in prompts_list
        if keyword.lower() in p["title"].lower() or keyword.lower() in p["content"].lower()
    ]

    print(f"\n검색 결과:")
    if show_list(result):
        print(f"\n{len(result)}개의 프롬프트를 찾았습니다.")

def show_detail(prompts_list):
    print("\n=== 프롬프트 상세 보기 ===")
    if not show_list(prompts_list):
        return
    choice = input("번호 입력: ").strip()
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(prompts_list):
            p = prompts_list[idx]
            p["views"] = p.get("views", 0) + 1
            save_prompts(prompts_list)

            print("\n" + "─" * 40)
            print(f"제목    : {p['title']}")
            print(f"카테고리: {p['category']}")
            print(f"즐겨찾기: {'⭐' if p.get('favorite', False) else '아니오'}")
            print(f"조회수  : {p.get('views', 0)}회")
            print("─" * 40)
            print("내용:")
            print(p['content'])
            print("─" * 40)
        else:
            print("잘못된 번호입니다.")
    except ValueError:
        print("숫자를 입력해주세요.")

def toggle_favorite(prompts_list):
    print("\n=== 즐겨찾기 관리 ===")
    if not show_list(prompts_list):
        return
    choice = input("프롬프트 번호 입력: ").strip()
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(prompts_list):
            p = prompts_list[idx]
            p["favorite"] = not p.get("favorite", False)
            save_prompts(prompts_list)
            status = "추가" if p["favorite"] else "해제"
            print(f"'{p['title']}' 프롬프트를 즐겨찾기에 {status}했습니다!")
        else:
            print("잘못된 번호입니다.")
    except ValueError:
        print("숫자를 입력해주세요.")

def show_favorites(prompts_list):
    print("\n=== 즐겨찾기 목록 ===")
    favorites = [p for p in prompts_list if p.get("favorite", False)]
    if show_list(favorites):
        print(f"\n총 {len(favorites)}개의 즐겨찾기")

def manage_crud(prompts_list):
    print("\n=== 프롬프트 수정 및 삭제 ===")
    if not show_list(prompts_list):
        return
    choice = input("프롬프트 번호 입력: ").strip()
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(prompts_list):
            p = prompts_list[idx]
            print(f"\n선택된 프롬프트: [{p['category']}] {p['title']}")
            print("1) 수정  2) 삭제  0) 취소")
            action = input("선택: ").strip()
            if action == "1":
                print("\n[프롬프트 수정 - 빈 입력 시 기존 값 유지]")
                new_title = input(f"새 제목 (기존: {p['title']}): ").strip()
                if new_title:
                    p["title"] = new_title

                new_content = input(f"새 내용 (기존: {p['content']}): ").strip()
                if new_content:
                    p["content"] = new_content

                print(f"기존 카테고리: {p['category']}")
                change_cat = input("카테고리를 변경하시겠습니까? (y/n): ").strip().lower()
                if change_cat == 'y':
                    p["category"] = select_category()

                save_prompts(prompts_list)
                print("프롬프트가 수정되었습니다!")
            elif action == "2":
                confirm = input(f"정말로 '{p['title']}' 프롬프트를 삭제하시겠습니까? (y/n): ").strip().lower()
                if confirm == 'y':
                    removed = prompts_list.pop(idx)
                    save_prompts(prompts_list)
                    print(f"'{removed['title']}' 프롬프트가 삭제되었습니다.")
                else:
                    print("삭제가 취소되었습니다.")
            else:
                print("취소되었습니다.")
        else:
            print("잘못된 번호입니다.")
    except ValueError:
        print("숫자를 입력해주세요.")

def show_popular_prompts(prompts_list):
    print("\n=== 인기 프롬프트 순위 (조회수 기준) ===")
    if not prompts_list:
        print("등록된 프롬프트가 없습니다.")
        return

    sorted_prompts = sorted(prompts_list, key=lambda x: x.get("views", 0), reverse=True)

    for i, p in enumerate(sorted_prompts, start=1):
        star = " ⭐" if p.get("favorite", False) else ""
        print(f"{i}위. [{p['category']}] {p['title']} (조회수: {p.get('views', 0)}회){star}")
    print("-" * 25)

def export_to_markdown(prompts_list):
    print("\n=== Markdown 파일로 내보내기 ===")
    if not prompts_list:
        print("내보낼 프롬프트가 없습니다.")
        return

    filename = "prompts_export.md"
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("# 나만의 프롬프트 보관함 내보내기\n\n")

            by_category = {}
            for p in prompts_list:
                cat = p["category"]
                by_category.setdefault(cat, []).append(p)

            for cat in sorted(by_category.keys()):
                f.write(f"## {cat}\n\n")
                for p in by_category[cat]:
                    star = " ⭐" if p.get("favorite", False) else ""
                    f.write(f"### {p['title']}{star}\n")
                    f.write(f"- **카테고리**: {p['category']}\n")
                    f.write(f"- **조회수**: {p.get('views', 0)}회\n\n")
                    f.write("#### 내용:\n")
                    f.write("```text\n")
                    f.write(f"{p['content']}\n")
                    f.write("```\n\n")
                    f.write("---\n\n")

        print(f"전체 프롬프트를 카테고리별로 분류하여 '{filename}' 파일로 내보냈습니다!")
    except Exception as e:
        print(f"파일 저장 중 오류가 발생했습니다: {e}")

def handle_choice(choice, prompts_list):
    if choice == 1:
        add_prompt(prompts_list)
    elif choice == 2:
        print("\n=== 프롬프트 목록 ===")
        if show_list(prompts_list):
            print(f"\n총 {len(prompts_list)}개의 프롬프트")
    elif choice == 3:
        category_view(prompts_list)
    elif choice == 4:
        search_prompt(prompts_list)
    elif choice == 5:
        show_detail(prompts_list)
    elif choice == 6:
        toggle_favorite(prompts_list)
    elif choice == 7:
        show_favorites(prompts_list)
    elif choice == 8:
        manage_crud(prompts_list)
    elif choice == 9:
        show_popular_prompts(prompts_list)
    elif choice == 10:
        export_to_markdown(prompts_list)
    elif choice == 0:
        print("프로그램을 종료합니다. 잘했습니다 👏")
    else:
        print("알 수 없는 선택입니다. 메뉴 번호를 다시 선택하세요.")

def main():
    global prompts
    prompts = load_prompts()
    while True:
        show_menu()
        user_input = input("선택: ").strip()
        try:
            choice = int(user_input)
        except ValueError:
            print("숫자를 입력하세요. 예: 1, 2, 0")
            continue

        handle_choice(choice, prompts)
        if choice == 0:
            break

if __name__ == "__main__":
    main()
