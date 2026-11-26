from linked_list import LinkedList
from hash_table import HashTable
from tree import BinarySearchTree
from graph import Graph
from sorting import bubble_sort, quick_sort

def main():
    print("=== DATA STRUCTURES PROJECT ===")
    print("1. Linked List")
    print("2. Hash Table")
    print("3. Binary Search Tree")
    print("4. Graph")
    print("5. Sorting")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        ll.append(30)
        ll.display()
    elif choice == "2":
        ht = HashTable()
        ht.insert("name", "Amina")
        ht.insert("course", "Data Structures")
        print(ht.get("name"))
        print(ht.get("course"))
    elif choice == "3":
        bst = BinarySearchTree()
        for val in [50, 30, 70, 20, 40]:
            bst.insert(val)
        bst.inorder()
    elif choice == "4":
        g = Graph()
        g.add_edge("A", "B")
        g.add_edge("B", "C")
        g.add_edge("A", "C")
        g.display()
    elif choice == "5":
        data = [64, 34, 25, 12, 22, 11, 90]
        print("Original:", data)
        print("Bubble Sort:", bubble_sort(data.copy()))
        print("Quick Sort:", quick_sort(data.copy()))
    elif choice == "0":
        print("Goodbye!")
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()