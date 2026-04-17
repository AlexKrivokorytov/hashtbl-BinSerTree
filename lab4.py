import math


_DELETED = object()

class MyHashTable:
    def __init__(self, capacity=11):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive integer")
        self._table = [None] * capacity
        self._capacity = capacity
        self._size = 0
        self._occupied_slots = 0

    def __len__(self):
        return self._size

    def _hash1(self, key):
        return hash(key) % self._capacity

    def _hash2(self, key):
        return 1 + (hash(key) % (self._capacity - 1))

    def _probe(self, key, for_insert):
        h1, h2 = self._hash1(key), self._hash2(key)
        first_deleted = -1

        for i in range(self._capacity):
            idx = (h1 + i * h2) % self._capacity
            item = self._table[idx]

            if item is None:
                return idx if for_insert else -1
            if item is _DELETED and first_deleted == -1: first_deleted = idx
            elif item[0] == key: return idx
        return first_deleted if for_insert and first_deleted != -1 else -1

    def _is_prime(self, n):
        if n < 2: return False
        if n == 2: return True
        if n % 2 == 0: return False
        for i in range(3, int(math.isqrt(n)) + 1, 2):
            if n % i == 0: return False
        return True

    def _next_prime(self, n):
        n += 1
        while not self._is_prime(n): n += 1
        return n

    def _rehash(self):
        old_table = self._table
        self._capacity = self._next_prime(self._capacity * 2)
        self._table = [None] * self._capacity
        self._size = 0
        self._occupied_slots = 0
        for item in old_table:
            if item not in (None, _DELETED): self.put(*item)

    def put(self, key, value):
        if (self._occupied_slots + 1) / self._capacity > 0.7: self._rehash()

        idx = self._probe(key, True)
        if idx == -1: raise RuntimeError("Hash table is full")

        if self._table[idx] in (None, _DELETED):
            self._size += 1
            if self._table[idx] is None: self._occupied_slots += 1
        self._table[idx] = (key, value)

    def get(self, key):
        if (idx := self._probe(key, False)) != -1 and self._table[idx] is not _DELETED:
            return self._table[idx][1]
        raise KeyError(f"Key '{key}' not found")

    def __getitem__(self, key): return self.get(key)

    def __setitem__(self, key, value): self.put(key, value)

    def remove(self, key):
        if (idx := self._probe(key, False)) != -1 and self._table[idx] is not _DELETED:
            self._table[idx], self._size = _DELETED, self._size - 1
            return True
        return False

    def __iter__(self):
        for item in self._table: 
            if item not in (None, _DELETED): yield item[0]

    def items(self):
        for item in self._table: 
            if item not in (None, _DELETED): yield item



class Node:
    def __init__(self, key, value):
        self.key, self.value, self.left, self.right = key, value, None, None

class BinarySearchTree:
    def __init__(self): self.root = None

    def _insert_recursive(self, node, key, value):
        if node is None: return Node(key, value)
        if key < node.key: node.left = self._insert_recursive(node.left, key, value)
        elif key > node.key: node.right = self._insert_recursive(node.right, key, value)
        else: node.value = value
        return node

    def insert(self, key, value): self.root = self._insert_recursive(self.root, key, value)

    def _search_recursive(self, node, key):
        if node is None or node.key == key: return node
        return self._search_recursive(node.left, key) if key < node.key else self._search_recursive(node.right, key)

    def search(self, key):
        if (node := self._search_recursive(self.root, key)): return node.value
        raise KeyError(f"Key '{key}' not found")

    def _find_min_recursive(self, node): return node if node.left is None else self._find_min_recursive(node.left)

    def find_min(self):
        if self.root is None: raise ValueError("Tree is empty")
        min_node = self._find_min_recursive(self.root)
        return min_node.key, min_node.value

    def _find_max_recursive(self, node): return node if node.right is None else self._find_max_recursive(node.right)

    def find_max(self):
        if self.root is None: raise ValueError("Tree is empty")
        max_node = self._find_max_recursive(self.root)
        return max_node.key, max_node.value

    def _inorder_traversal_recursive(self, node):
        if node:
            yield from self._inorder_traversal_recursive(node.left)
            yield node.key, node.value
            yield from self._inorder_traversal_recursive(node.right)

    def inorder_traversal(self): yield from self._inorder_traversal_recursive(self.root)

    def _get_height_recursive(self, node): return -1 if node is None else 1 + max(self._get_height_recursive(node.left), self._get_height_recursive(node.right))

    def get_height(self, key):
        if (node := self._search_recursive(self.root, key)): return self._get_height_recursive(node)
        raise KeyError(f"Key '{key}' not found")

    def _find_range_recursive(self, node, min_key, max_key):
        if node is None: return []
        results = []
        if min_key < node.key: results.extend(self._find_range_recursive(node.left, min_key, max_key))
        if min_key <= node.key <= max_key: results.append(node.value)
        if max_key > node.key: results.extend(self._find_range_recursive(node.right, min_key, max_key))
        return results

    def find_range(self, min_key, max_key): return self._find_range_recursive(self.root, min_key, max_key)



if __name__ == "__main__":
    print("--- Тестування MyHashTable ---")
    table = MyHashTable(capacity=7)

    print("\nТест 1: Базові операції (Вставка та отримання)")
    table["apple"] = 10
    table["banana"] = 20
    table["cherry"] = 30
    print(f"table['apple'] -> {table['apple']}")
    print(f"table['banana'] -> {table['banana']}")
    print(f"table['cherry'] -> {table['cherry']}")
    print(f"len(table) -> {len(table)}")

    print("\nТест 2: Оновлення значень")
    table["apple"] = 100
    print(f"table['apple'] -> {table['apple']}")

    print("\nТест 3: Видалення та Lazy Deletion")
    table.remove("banana")
    try:
        print(f"table['banana'] -> {table['banana']}")
    except KeyError as e:
        print(f"Очікувана помилка: {e}")
    print(f"len(table) -> {len(table)}")
    table["grape"] = 40
    print(f"table['grape'] -> {table['grape']}")
    print(f"len(table) -> {len(table)}")

    print("\nТест 4: Ітерування")
    keys_found = []
    for key in table:
        keys_found.append(key)
    print(f"Знайдені ключі: {keys_found}")
    print("Пари ключ-значення:")
    for k, v in table.items():
        print(f"  {k}: {v}")

    print("\nТест 5: Перехешування")
    table["date"] = 40
    table["elderberry"] = 50
    table["fig"] = 60
    print(f"Нова ємність: {table._capacity}")
    print(f"table['cherry'] -> {table['cherry']}")
    print(f"len(table) -> {len(table)}")

    print("\n--- Тестування BinarySearchTree ---")
    bst = BinarySearchTree()

    print("\nВставка елементів:")
    bst.insert(50, "Півсотні")
    bst.insert(30, "Тридцять")
    bst.insert(70, "Сімдесят")
    bst.insert(20, "Двадцять")
    bst.insert(40, "Сорок")
    bst.insert(60, "Шістдесят")
    bst.insert(80, "Вісімдесят")
    bst.insert(35, "Тридцять п'ять")

    print("\nПошук елементів:")
    print(f"Значення для 40: {bst.search(40)}")
    print(f"Значення для 20: {bst.search(20)}")
    try:
        print(f"Значення для 90: {bst.search(90)}")
    except KeyError as e:
        print(f"Очікувана помилка: {e}")

    print("\nМінімальний та максимальний елементи:")
    min_key, min_val = bst.find_min()
    print(f"Мінімальний: Ключ={min_key}, Значення={min_val}")
    max_key, max_val = bst.find_max()
    print(f"Максимальний: Ключ={max_key}, Значення={max_val}")

    print("\nОбхід Inorder (відсортований порядок):")
    for key, value in bst.inorder_traversal():
        print(f"Ключ: {key}, Значення: {value}")

    print("\nВисота вузла:")
    print(f"Висота вузла 50: {bst.get_height(50)}")
    print(f"Висота вузла 30: {bst.get_height(30)}")
    print(f"Висота вузла 35: {bst.get_height(35)}")

    print("\nПошук у діапазоні [30, 60]:")
    range_values = bst.find_range(30, 60)
    print(f"Значення в діапазоні: {range_values}")
