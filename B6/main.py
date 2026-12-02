"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def ask(prompt):
    # hết dữ liệu nhập thì thoát luôn cho đỡ báo lỗi
    try:
        return input(prompt)
    except EOFError:
        raise SystemExit


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    return tx[0] + " | " + tx[1] + " | " + money(tx[2])


def view_menu(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = ask("Chọn cách xem: ").strip()

    if choice == "1":
        ds = running_balances(book)
        for i in range(len(book)):
            print(format_tx(book[i]) + " | số dư " + money(ds[i]))
    elif choice == "2":
        s = ask("Số giao dịch: ").strip()
        if not s.isascii() or not s.isdigit() or int(s) == 0:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        k = int(s)
        # lấy k dòng cuối rồi in từ dưới lên
        i = len(book) - 1
        dem = 0
        while i >= 0 and dem < k:
            print(format_tx(book[i]))
            i -= 1
            dem += 1
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    kind_text = ask("Loại (THU/CHI): ")
    amount_text = ask("Số tiền (đồng): ")
    try:
        tx = add_tx(book, kind_text, amount_text)
    except ValueError as e:
        print("Lỗi: " + str(e))
        return
    print("Đã ghi " + tx[0] + ". Số dư: " + money(balance(book)))


def report_menu(book):
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = ask("Chọn báo cáo: ").strip()

    if choice == "1":
        thu, chi, so_du = totals(book)
        print("Tổng thu: " + money(thu) + " | Tổng chi: " + money(chi) + " | Số dư: " + money(so_du))
    elif choice == "2":
        top = top_expenses(book, 3)
        if len(top) == 0:
            print("Chưa có khoản chi nào.")
            return
        for i, tx in enumerate(top, start=1):
            print(str(i) + ". " + format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    truoc = None
    for n, ms, size in benchmark(SIZES):
        if truoc is None:
            print(f"{n} | {ms:.2f} | {size}")
        else:
            print(f"{n} | {ms:.2f} (x{ms / truoc:.1f}) | {size}")
        truoc = ms


def main():
    book = make_book()
    while True:
        show_menu()
        choice = ask("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(book)
        elif choice == "2":
            add_menu(book)
        elif choice == "3":
            report_menu(book)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Chốt ca với số dư " + money(balance(book)) + ". Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
