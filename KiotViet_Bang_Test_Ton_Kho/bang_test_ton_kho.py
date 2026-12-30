"""Bảng test cho hàm lọc hàng sắp hết trên KiotViet, và công cụ đánh giá một bảng test."""

GROUPS = ["rỗng", "một phần tử", "có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]


def low_stock(stock, threshold):
    """Có sẵn. Bản đúng: list mã hàng có tồn nhỏ hơn threshold, theo mã tăng dần; stock là list (mã, tồn)."""
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v1(stock, threshold):
    """Có sẵn. Bản lỗi 1."""
    return sorted(code for code, quantity in stock if quantity <= threshold)


def low_stock_v2(stock, threshold):
    """Có sẵn. Bản lỗi 2."""
    return [code for code, quantity in stock if quantity < threshold]


def low_stock_v3(stock, threshold):
    """Có sẵn. Bản lỗi 3."""
    if min(quantity for code, quantity in stock) >= threshold:
        return []
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v4(stock, threshold):
    """Có sẵn. Bản lỗi 4."""
    return sorted(code for code, quantity in stock if 0 < quantity < threshold)


BUGGY = [low_stock_v1, low_stock_v2, low_stock_v3, low_stock_v4]
WEAK = [(([("SP01", 2), ("SP02", 9)], 5), ["SP01"]), (([("SP01", 1), ("SP02", 3), ("SP03", 8)], 4), ["SP01", "SP02"])]

CASES = [
    (([], 5), []),  # Rỗng; bắt v3.
    (([("A", 2)], 5), ["A"]),  # Một phần tử; không bắt bản lỗi.
    (([("A", 5)], 5), []),  # Một phần tử, không tồn tại; bắt v1.
    (([("B", 0), ("A", 0)], 5), ["A", "B"]),  # Có trùng, đảo ngược; bắt v2, v4.
    (([("A", 7), ("B", 7)], 5), []),  # Có trùng, đã xếp, không tồn tại; không bắt bản lỗi.
]


def groups_of(case):
    """Các nhóm biên mà một dòng ((stock, threshold), expected) thuộc về, theo thứ tự của GROUPS."""
    (stock, threshold), expected = case
    groups = []
    codes = [code for code, quantity in stock]
    quantities = [quantity for code, quantity in stock]
    if not stock:
        groups.append(GROUPS[0])
    if len(stock) == 1:
        groups.append(GROUPS[1])
    if len(set(quantities)) < len(quantities):
        groups.append(GROUPS[2])
    if len(stock) >= 2 and (codes == sorted(codes) or codes == sorted(codes, reverse=True)):
        groups.append(GROUPS[3])
    if stock and not expected:
        groups.append(GROUPS[4])
    return groups


def missing_groups(cases):
    """Các nhóm biên chưa có dòng nào trong bảng, theo thứ tự của GROUPS."""
    covered = set()
    for case in cases:
        covered.update(groups_of(case))
    return [group for group in GROUPS if group not in covered]


def first_kill(cases, func):
    """Số thứ tự (từ 1) của dòng đầu tiên làm func trả khác kết quả mong đợi hoặc báo lỗi; không có thì None."""
    for number, ((stock, threshold), expected) in enumerate(cases, 1):
        try:
            if func(stock.copy(), threshold) != expected:
                return number
        except Exception:
            return number
    return None


def table_report(cases, reference, buggy):
    """Các dòng đánh giá bảng test: bản đúng, nhóm còn thiếu, từng bản lỗi bị bắt ở dòng nào."""
    failed = first_kill(cases, reference)
    status = 'đạt cả' if failed is None else f'sai ở dòng {failed}'
    report = [f'{len(cases)} dòng, bản đúng: {status}']
    missing = missing_groups(cases)
    report.append('nhóm còn thiếu: ' + (', '.join(missing) if missing else 'không'))
    for number, func in enumerate(buggy, 1):
        killed = first_kill(cases, func)
        status = 'LỌT' if killed is None else f'bị bắt ở dòng {killed}'
        report.append(f'bản lỗi {number}: {status}')
    return report


if __name__ == "__main__":
    print("Bảng của đồng nghiệp:")
    for line in table_report(WEAK, low_stock, BUGGY):
        print(" ", line)
    print("Bảng của bạn:")
    for line in table_report(CASES, low_stock, BUGGY):
        print(" ", line)
