class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # Додати елемент у кінець списку
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    # Вивід списку
    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

    # Реверсування списку
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_temp = current.next
            current.next = prev
            prev = current
            current = next_temp
        self.head = prev

    # Злиття двох відсортованих списків
    @staticmethod
    def merge_sorted_lists(l1, l2):
        dummy = Node(0)
        tail = dummy

        while l1 and l2:
            if l1.data < l2.data:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next

        tail.next = l1 if l1 else l2
        return dummy.next

    # Сортування злиттям
    def merge_sort(self, head=None):
        if head is None:
            head = self.head

        # База рекурсії
        if not head or not head.next:
            return head

        # Знайти середину
        middle = self.get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        # Рекурсивно розділити
        left = self.merge_sort(head)
        right = self.merge_sort(next_to_middle)

        # Злити відсортовані частини
        sorted_list = self.merge_sorted_lists(left, right)
        return sorted_list

    # Повертає середній елемент списку
    def get_middle(self, head):
        if not head:
            return head
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    # Сортує весь список
    def sort(self):
        self.head = self.merge_sort(self.head)

# Приклад використання
# Створення і сортування списку
ll = LinkedList()
ll.append(5)
ll.append(2)
ll.append(8)
ll.append(1)
ll.append(3)

print("Оригінальний список:")
ll.print_list()

ll.sort()
print("Відсортований список:")
ll.print_list()

# Реверс списку
ll.reverse()
print("Реверсований список:")
ll.print_list()

# Об'єднання двох відсортованих списків
ll1 = LinkedList()
ll2 = LinkedList()
for val in [1, 4, 6]:
    ll1.append(val)
for val in [2, 3, 5]:
    ll2.append(val)

print("Список 1:")
ll1.print_list()
print("Список 2:")
ll2.print_list()

merged_head = LinkedList.merge_sorted_lists(ll1.head, ll2.head)
merged_list = LinkedList()
merged_list.head = merged_head

print("Об'єднаний відсортований список:")
merged_list.print_list()
