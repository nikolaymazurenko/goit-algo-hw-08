class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.val:
        root.left = insert(root.left, key)
    elif key > root.val:
        root.right = insert(root.right, key)
    return root


def find_min(root):
    if root is None:
        raise ValueError("Дерево порожнє")
    current = root
    while current.left is not None:
        current = current.left
    return current.val


def parse_values(args):
    if not args:
        return [50, 30, 70, 20, 40, 60, 80, 10, 25]
    return [int(x) for x in args]


if __name__ == "__main__":
    import sys

    values = parse_values(sys.argv[1:])
    root = None
    for v in values:
        root = insert(root, v)

    print(f"Вставлені значення: {values}")
    print(f"Найменше значення у дереві: {find_min(root)}")
