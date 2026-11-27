import sys
import json

def quote1(products, wish_list):
    prices = []
    for i in wish_list:
        for j in products:
            if i[0] == j[0]:
                price = i[1] * j[1]
                prices.append([i[0], price])

    return prices

def quote2(*args):
    return sum(args)

def quote3(total, is_member):
    if is_member == True or total >= 30000:
        print("무료 배송")
        final_total = total
    else:
        print("배송비 3000원")
        final_total = total + 3000
    return final_total

def profile(**kwargs):
    return kwargs


print("수업 시간:", 60)
print("실행기:", sys.executable)
print()

products = [("book", 12000), ("note", 8000), ("pen", 1500), ("bag", 25000), ("cup", 6000)]

while(True):
    print()
    print("=== 파이썬 스마트 스토어 & 학습 매니저 ===")
    print("1. 상품 목록 보기 (가격 정렬)")
    print("2. 회원 프로필 / 추가 메모 등록 (**kwargs)")
    print("3. 주문 내역 JSON 저장 및 불러오기")
    print("4. 주문 담기 및 견적 계산")
    print("5. 수량 일괄 정산 리포트")
    print("6. 보유 vs 관심 상품 비교 (집합 연산) >> DELETED FUNCTION")

    print("0. 종료")

    a = input("선택 >> ")
    print()

# ==================== 1 ============================================================
    if(a == "1"):
        desc_product = sorted(products, key=lambda product: product[1], reverse=True)
        expensive = max(products, key=lambda product: product[1])
        recommend = products[1:4]

        print("상품 목록(가격 내림차순):", desc_product)
        print()
        print("최고가 상품:", expensive)
        print()
        print("추천 상품", recommend)
        print()


# ==================== 2 ============================================================
    elif(a == "2"):
        print()
        name = input("이름: ").strip()

        while(True):
            is_member_in = input("회원입니까?(y/n):")
    
            if is_member_in == "y":
                is_member = True
            elif is_member_in == "n":
                is_member = False
            else:
                print("잘못된 입력입니다.")
                continue
            break

        while(True):
            try:
                level = int(input("레벨:"))
                if 0 <= level < 100:
                    tier = "bronze"
                elif 100 <= level < 200:
                    tier = "silver"
                elif 200 <= level < 300:
                    tier = "gold"
                elif 300 <= level < 400:
                    tier = "platinum"
                elif 400 <= level:
                    tier = "diamond"
                else:
                    raise ValueError
            except ValueError:
                print("잘못된 입력입니다. 레벨은 0 이상의 정수만 가능합니다.")
                continue
            break

        print()
        customer = profile(이름=name, 회원=is_member, 레벨=level, 등급=tier)
        text = json.dumps(customer, ensure_ascii=False)

        print()


# ==================== 3 ============================================================
    elif(a == "3"):
        try:
            text = json.dumps(customer, ensure_ascii=False)
            print("이름:",json.loads(text)["이름"])
            print("회원:",json.loads(text)["회원"])
            print("레벨:",json.loads(text)["레벨"])
            print("등급:",json.loads(text)["등급"])
            print("주문 내역:",json.loads(text)["주문내역"])
            print("주문 금액:",json.loads(text)["주문금액"])
        except:
            # print("Error")
            pass
        print(json.loads(text))    


# ==================== 4 ============================================================
    elif(a == "4"):
        try:
            json.loads(text)["이름"]
        except:
            print("회원 정보가 존재하지 않습니다.")
            continue

        wish_list = []
        wish_items = []

        while(True):
            wish_item = input("주문할 상품(q: 선택 종료):").strip()
            if wish_item == "q":
                break
            elif wish_item in (item[0] for item in products):
                wish_items.append(wish_item)
            else:
                print("존재하지 않는 상품입니다.")
                continue

        for item in wish_items:
            while(True):
                try:
                    wish_quantity = int(input(f"{item} 주문 개수: "))
                    if wish_quantity < 0:
                        raise ValueError
                except ValueError:
                    print("잘못된 입력입니다. 0 이상의 정수만 입력해주세요.")
                    continue
                break
            wish_list.append([item, wish_quantity])


# ==================== 5 ============================================================
    elif(a == "5"):
        if len(wish_list) == 0:
            print("주문 내역이 존재하지 않습니다.")
            continue

        is_member = json.loads(text)["회원"]

        total = quote1(products, wish_list)
        totals = quote2(*(price[1] for price in total))
        final = quote3(totals, is_member)

        print("항목 당 총 금액:", total)
        print("합계 금액:", totals)
        print()
        print("최종 금액:", final)

        customer = profile(이름=name, 회원=is_member, 레벨=level, 등급=tier, 주문내역=wish_list, 주문금액=final)

# ==================== 6 ============================================================
    elif(a == "6"):
        pass
        # print("보유 상품:", owned_items)
        # print("위시리스트:", wish_items)
        # print()
        # print("구매 가능 상품:", sorted(owned_items & wish_items))
        # print("구매 불가 상품:", sorted(wish_items - owned_items))
        # print("ALL:", sorted(owned_items | wish_items))


# ==================== 0 ============================================================
    elif(a == "0"):
        break
    else:
        print("잘못된 입력입니다.")