# prompts 기본 데이터(프로그램 시작 시 자동 등록되는 예시들)
prompts = [
    {"title": "나만의 프롬프트 보관함 만들기", "content": "검색 조회 즐겨찾기할 수 있는 보관함 만들기...", "category": "텍스트 생성", "favorite": False},
    {"title": "제품 썸네일 생성", "content": "제품 특징을 강조하는 이미지 키워드...", "category": "이미지 생성", "favorite": False},
    {"title": "IT 컨설턴트 페르소나", "content": "전문가 톤으로 조언해주는 페르소나...", "category": "페르소나", "favorite": False},
    {"title": "회의록 요약", "content": "회의록을 읽고 핵심 내용만 간단하게 요약해줘", "category": "텍스트 생성", "favorite": False},
    {"title": "사람안의 빛 10초 영상", "content": "사람안의 빛을 주제로 희망적인 10초 영상을 만들어 줘", "category": "영상 생성", "favorite": False},
    {"title": "회의록 자동저장 및 알림", "content": "회의가 끝나면 회의록을 자동으로 저장하고 담당자에게 알림을 보내 줘", "category": "자동화", "favorite": False},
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


def show_list(prompts):
    if not prompts:
        print("등록된 프롬프트가 없습니다.")
        return
    for i, p in enumerate(prompts, start=1):
        star = "⭐" if p["favorite"] else " "
        print(f"{i}. [{p['category']}] {p['title']} {star}")
    print("-" * 25)


def add_prompt(prompts):
    title = input("제목: ")
    content = input("내용: ")
    category = input("카테고리: ")

    prompts.append({
        "title": title,
        "content": content,
        "category": category,
        "favorite": False,
    })
    print("프롬프트가 추가되었습니다.")


def category_view(prompts):
    categories = sorted(set(p["category"] for p in prompts))
    if not categories:
        print("등록된 카테고리가 없습니다.")
        return

    print("\n[카테고리 목록]")
    for i, c in enumerate(categories, start=1):
        print(f"{i}. {c}")

    choice = input("조회할 카테고리 번호: ").strip()
    try:
        idx = int(choice) - 1
        selected = categories[idx]
    except (ValueError, IndexError):
        print("잘못된 입력입니다.")
        return

    filtered = [p for p in prompts if p["category"] == selected]
    print(f"\n[{selected}] 카테고리 프롬프트")
    show_list(filtered)


def search_prompt(prompts):
    keyword = input("검색어: ").strip()
    if not keyword:
        print("검색어를 입력하세요.")
        return

    result = [
        p for p in prompts
        if keyword in p["title"] or keyword in p["content"]
    ]

    if not result:
        print("검색 결과가 없습니다.")
        return

    print(f"\n'{keyword}' 검색 결과")
    show_list(result)


def show_detail(prompts):
    show_list(prompts)
    choice = input("상세히 볼 번호: ").strip()
    try:
        idx = int(choice) - 1
        p = prompts[idx]
    except (ValueError, IndexError):
        print("잘못된 번호입니다.")
        return

    print("\n[상세 보기]")
    print(f"제목   : {p['title']}")
    print(f"카테고리: {p['category']}")
    print(f"내용   : {p['content']}")
    print(f"즐겨찾기: {'예' if p['favorite'] else '아니오'}")


def toggle_favorite(prompts):
    show_list(prompts)
    choice = input("즐겨찾기 변경할 번호: ").strip()
    try:
        idx = int(choice) - 1
        p = prompts[idx]
    except (ValueError, IndexError):
        print("잘못된 번호입니다.")
        return

    p["favorite"] = not p["favorite"]
    status = "추가" if p["favorite"] else "해제"
    print(f"'{p['title']}' 즐겨찾기 {status}됨.")


def show_favorites(prompts):
    favorites = [p for p in prompts if p["favorite"]]
    if not favorites:
        print("즐겨찾기한 프롬프트가 없습니다.")
        return
    print("\n[즐겨찾기 목록]")
    show_list(favorites)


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
    