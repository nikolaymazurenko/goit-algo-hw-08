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


def sum_tree(root):
    if root is None:
        return 0
    return root.val + sum_tree(root.left) + sum_tree(root.right)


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
    print(f"Сума всіх значень у дереві: {sum_tree(root)}")
    print(f"Перевірка через sum(values): {sum(values)}")
