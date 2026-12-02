import json

items = [("book", 12000), ("note", 8000), ("pen", 1500), ("bag", 25000), ("cup", 6000)]
wish = {"coffee", "cup", "keyboard", "pen"}

desc_item = sorted(items, key=lambda item: item[1], reverse=True)
expensive = max(items, key=lambda item: item[1])
cheap = min(items, key=lambda item: item[1])
recommend = items[1:4]

print("""1. 상품 목록을 sorted(..., key=lambda item: item[1], reverse=True)로 정렬하고, 인덱싱/슬라이싱(items[0], items[-1], items[:3])으로 최고가·최저가·추천 TOP 3를 추출하세요.""")
print()
print("상품 목록(가격 내림차순):", desc_item)
print("최고가 상품:", expensive)
print("최저가 상품:", cheap)
print("추천 상품 TOP 3", recommend)
print()
print("============================================================")
print()
print("""2. 보유 상품 집합과 관심 상품 집합의 교집합(&), 차집합(-), 합집합(|)을 구해 sorted()로 정렬하고, {} 대신 set()으로 빈 집합을 만들어야 하는 이유를 적으세요.""")
print()
products = set([i[0] for i in items])
print("보유 상품:", products)
print("관심 상품:", wish)
print()
print("교집합:", sorted(products & wish))
print("차집합(보유 - 관심):", sorted(products - wish))
print("차집합(관심 - 보유):", sorted(wish - products))
print("합집합:", sorted(products | wish))
print()
print("""{} 대신 set()으로 빈 집합을 만들어야 하는 이유: set에는 순서가 존재하지 않기 때문""")
print()
print("============================================================")
print()
print("""3. 수량 목록에서 0 이하를 제외한 금액 리스트(리스트 컴프리헨션)와 "1", "2" 키를 갖는 정산 리포트(딕셔너리 컴프리헨션)를 만들고, json.dumps(..., ensure_ascii=False)와 json.loads()로 직렬화·복원을 검증하세요.""")
print()
items_q = [
    {"item":"book", "price":12000, "quantity":1}, 
    {"item":"note", "price":8000, "quantity":5}, 
    {"item":"pen", "price":1500, "quantity":-5}, 
    {"item":"bag", "price":25000, "quantity":7}, 
    {"item":"cup", "price":6000, "quantity":-3}
]
price_list = [i["price"] for i in items_q if i["quantity"]>=0]
report = {str(i + 1): value for i, value in enumerate(j[0] for j in items)}
print("금액 리스트:", price_list)
print("정산 리포트:", report)

text = json.dumps(report, ensure_ascii=False)
print(json.loads(text)["1"])
print(json.loads(text)["2"])
print(json.loads(text)["3"])
print(json.loads(text)["4"])
print(json.loads(text)["5"])