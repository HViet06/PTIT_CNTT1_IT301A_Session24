
"""Chương trình menu xem khung giờ đông chuyến của Be."""

from chuyen_theo_gio import (
    make_trips,
    check_window,
    busiest,
    quietest,
    moving_average
)


def show_menu():
    """In menu chính."""
    print()
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def span(start, k):
    """Tạo chuỗi biểu diễn khung giờ."""
    return "%dh-%dh" % (start, start + k - 1)


def main():
    """Chạy chương trình menu."""
    trips = make_trips()
    n = len(trips)

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for hour in range(n):
                print(f"{hour}h: {trips[hour]} chuyến")

            print(f"Có {n} giờ")

        elif choice == "2":
            try:
                value = input("Số giờ của khung: ")
                k = check_window(value, n)

                result = busiest(trips, k)

                if result is not None:
                    start, total = result
                    print(
                        f"Đông nhất: {span(start, k)}, "
                        f"{total} chuyến"
                    )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                value = input("Số giờ của khung: ")
                k = check_window(value, n)

                result = quietest(trips, k)

                if result is not None:
                    start, total = result
                    print(
                        f"Vắng nhất: {span(start, k)}, "
                        f"{total} chuyến"
                    )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            try:
                value = input("Số giờ của khung: ")
                k = check_window(value, n)

                averages = moving_average(trips, k)

                print(
                    f"Trung bình trượt {k} giờ "
                    f"({len(averages)} khung): "
                    + " ".join(f"{x:.1f}" for x in averages)
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
