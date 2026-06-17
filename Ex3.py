from abc import ABC, abstractmethod


class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self):
        pass


class MagicMixin:
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        name = getattr(self, "name", "Vũ khí")
        print(f"[{name}] đang phát sáng với sức mạnh phép thuật!")


class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            return "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __eq__(self, other):
        if not isinstance(other, Equipment):
            return False
        return self.calculate_total_damage() == other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            return "Chỉ có thể dung hợp/so sánh giữa các trang bị!"

        new_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = self.base_damage + getattr(other, "base_damage", 0)
        new_upgrade_level = self.upgrade_level + getattr(other, "upgrade_level", 0)

        return Weapon(new_name, new_base_damage, new_upgrade_level)


class MagicSword(Weapon, MagicMixin):
    def __init__(self, name, base_damage, magic_power, upgrade_level=0):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10) + self.magic_power


def get_valid_input(prompt_text):
    """Hàm nhập và kiểm tra dữ liệu đầu vào > 0"""
    while True:
        try:
            val = int(input(prompt_text))
            if val <= 0:
                print("Giá trị phải lớn hơn 0!")
                return None
            return val
        except ValueError:
            print("Vui lòng nhập một số hợp lệ!")
            return None


def show_inventory(inventory):
    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    if not inventory:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
        return

    print(
        f"{'STT':<5} | {'Tên vũ khí':<30} | {'Loại':<15} | {'Cấp':<5} | {'Sát thương tổng'}"
    )
    print("-" * 80)
    for idx, item in enumerate(inventory, 1):
        item_type = item.__class__.__name__
        print(
            f"{idx:<5} | {item.name:<30} | {item_type:<15} | {item.upgrade_level:<5} | {item.calculate_total_damage()}"
        )


def forge_weapon(inventory):
    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
    name = input("Nhập tên vũ khí: ")
    base_damage = get_valid_input("Nhập sát thương gốc: ")
    if not base_damage:
        return

    upgrade_level = get_valid_input("Nhập cấp cường hóa: ")
    if not upgrade_level:
        return

    new_weapon = Weapon(name, base_damage, upgrade_level)
    inventory.append(new_weapon)

    print("\n>> Rèn vũ khí vật lý thành công!")
    print(f"Tên vũ khí: {new_weapon.name}")
    print(f"Loại: {new_weapon.__class__.__name__}")
    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
    print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")


def forge_magic_sword(inventory):
    print("\n--- RÈN KIẾM MA THUẬT ---")
    name = input("Nhập tên kiếm ma thuật: ")
    base_damage = get_valid_input("Nhập sát thương gốc: ")
    if not base_damage:
        return

    upgrade_level = get_valid_input("Nhập cấp cường hóa: ")
    if not upgrade_level:
        return

    magic_power = get_valid_input("Nhập sức mạnh phép thuật: ")
    if not magic_power:
        return

    new_magic_sword = MagicSword(name, base_damage, magic_power, upgrade_level)
    inventory.append(new_magic_sword)

    phys_dmg = base_damage + (upgrade_level * 10)
    print("\n>> Rèn kiếm ma thuật thành công!")
    print(f"Tên vũ khí: {new_magic_sword.name}")
    print(f"Loại: {new_magic_sword.__class__.__name__}")
    print(f"Cấp cường hóa: {new_magic_sword.upgrade_level}")
    print(f"Sát thương gốc: {new_magic_sword.base_damage}")
    print(f"Sức mạnh phép thuật: {new_magic_sword.magic_power}")
    print(f"Sát thương tổng: {new_magic_sword.calculate_total_damage()}")
    print("Giải thích phép tính:")
    print(f"Sát thương vật lý = {base_damage} + {upgrade_level} * 10 = {phys_dmg}")
    print(f"Sát thương phép  = {magic_power}")
    print(
        f"Sát thương tổng = {phys_dmg} + {magic_power} = {new_magic_sword.calculate_total_damage()}"
    )


def appraise_weapons(inventory):
    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return

    w1, w2 = inventory[0], inventory[1]

    print("Vũ khí thứ nhất:")
    print(
        f"{w1.name} | Loại: {w1.__class__.__name__} | Sát thương: {w1.calculate_total_damage()}\n"
    )
    print("Vũ khí thứ hai:")
    print(
        f"{w2.name} | Loại: {w2.__class__.__name__} | Sát thương: {w2.calculate_total_damage()}\n"
    )

    compare_result = w1 > w2
    if isinstance(compare_result, str):
        print(f"Lỗi hệ thống: {compare_result}")
    elif compare_result is True:
        print(f"Kết quả: {w1.name} mạnh hơn {w2.name}.")
    elif w1 == w2:
        print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")
    else:
        print(f"Kết quả: {w2.name} mạnh hơn {w1.name}.")


def fuse_weapons(inventory):
    print("\n--- DUNG HỢP VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return

    w1, w2 = inventory[0], inventory[1]

    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
    print(
        f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương: {w1.calculate_total_damage()}"
    )
    print(
        f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương: {getattr(w2, 'base_damage', 0)} (base_damage)\n"
    )

    fusion_result = w1 + w2

    if isinstance(fusion_result, str):
        print(f"Lỗi hệ thống: {fusion_result}")
    else:
        inventory.pop(0)
        inventory.pop(0)
        inventory.append(fusion_result)

        print(">> Dung hợp vũ khí thành công!")
        print(f"Đã xóa khỏi kho: {w1.name}")
        print(f"Đã xóa khỏi kho: {w2.name}\n")

        print(f"Vũ khí mới: {fusion_result.name}")
        print(f"Loại: {fusion_result.__class__.__name__}")
        print(f"Cấp cường hóa: {fusion_result.upgrade_level}")
        print(f"Sát thương tổng: {fusion_result.calculate_total_damage()}")
        print("Giải thích:")
        print(
            f"Base damage mới = {getattr(w1, 'base_damage', 0)} + {getattr(w2, 'base_damage', 0)} = {fusion_result.base_damage}"
        )
        print(
            f"Cấp cường hóa mới = {w1.upgrade_level} + {w2.upgrade_level} = {fusion_result.upgrade_level}"
        )
        print(
            f"Sát thương tổng = {fusion_result.base_damage} + {fusion_result.upgrade_level} * 10 = {fusion_result.calculate_total_damage()}"
        )


def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")

        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case "1":
                show_inventory(inventory)
            case "2":
                forge_weapon(inventory)
            case "3":
                forge_magic_sword(inventory)
            case "4":
                appraise_weapons(inventory)
            case "5":
                fuse_weapons(inventory)
            case "6":
                print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-6.")


if __name__ == "__main__":
    main()
