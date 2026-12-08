
"""Nghiệp vụ danh sách đơn đặt thuốc online của Pharmacity."""

SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    return [order[:] for order in SAMPLE]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    code = code.strip().upper()
    if len(code) != 6 or code[:2] != "PC" or not code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    try:
        amount_text = str(amount_text).strip()
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")
    if amount <= 0 or str(amount) != amount_text:
        raise ValueError("Số tiền phải là số nguyên dương")
    order = [code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    code = code.strip().upper()
    count = 0
    for order in orders:
        if order[0].upper() == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1
    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")
    return count


def compact(orders):
    write_index = 0
    assignments = 0
    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                orders[write_index], orders[read_index] = (
                    orders[read_index],
                    orders[write_index]
                )
                assignments += 2
            write_index += 1
    return write_index, assignments


def drop_cancelled(orders):
    kept, _ = compact(orders)
    removed = len(orders) - kept
    del orders[kept:]
    return removed


def merge_duplicates(orders):
    if len(orders) <= 1:
        return 0
    write_index = 1
    for read_index in range(1, len(orders)):
        if orders[read_index][0] != orders[write_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1
    removed = len(orders) - write_index
    del orders[write_index:]
    return removed


def reverse_in_place(orders):
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
