class Node():

    def __init__(self,value=None):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

    def __eq__(self, other):
        if not isinstance(other, Node):
            return False
        return self is other
    
    def update_height(self):
        left_height = self.left.height if self.left else 0
        right_height = self.right.height if self.right else 0
        self.height = max(left_height, right_height) + 1

class AVLTree():

    def __init__(self, root=None):
        self.root = root

    def insert(self, target_node, value):
        if not target_node:
            return Node(value)
        elif value == target_node.value:
            return target_node
        elif value < target_node.value:    
            target_node.left = self.insert(target_node.left, value)
        else:
            target_node.right = self.insert(target_node.right, value)
    
        target_node.update_height()
        return self.rebalance(target_node)

    def get_balance(self, node):
        if not node:
            return 0
        left_height = node.left.height if node.left else 0
        right_height = node.right.height if node.right else 0
        return left_height - right_height
    
    def rebalance(self, target_node):
        if not target_node:
            return target_node
            
        target_node.update_height()
        balance = self.get_balance(target_node)

        if balance < -1 and self.get_balance(target_node.right) <= 0:
            return self.left_rotation(target_node)
        elif balance < -1 and self.get_balance(target_node.right) > 0:
            target_node.right = self.right_rotation(target_node.right)
            return self.left_rotation(target_node)

        elif balance > 1 and self.get_balance(target_node.left) >= 0:
            return self.right_rotation(target_node)
        elif balance > 1 and self.get_balance(target_node.left) < 0:
            target_node.left = self.left_rotation(target_node.left)
            return self.right_rotation(target_node)        

        return target_node

    def left_rotation(self, node):        
        new_parent = node.right
        new_subtree = new_parent.left
        
        new_parent.left = node
        node.right = new_subtree
        
        node.update_height()
        new_parent.update_height()

        return new_parent

    def right_rotation(self, node):        
        new_parent = node.left
        new_subtree = new_parent.right
        
        new_parent.right = node
        node.left = new_subtree
        
        node.update_height()
        new_parent.update_height()

        return new_parent
    
    def delete(self, target_node, value):
        if not target_node:
            return target_node

        if value < target_node.value:
            target_node.left = self.delete(target_node.left, value)
        elif value > target_node.value:
            target_node.right = self.delete(target_node.right, value)
        else:
            
            child_count = 0
            if target_node.left:
                child_count += 1
            if target_node.right:
                child_count += 1
   
            # Case 1: No children (Leaf node)
            if child_count == 0:
                return None

            # Case 2: One child
            elif child_count == 1:

                if not target_node.left:
                    child_node = target_node.right
                    target_node = None
        
                else:
                    child_node = target_node.left
                    target_node = None
        
                return child_node
            
            # Case 3: Two children
            else:
                max_node = self.get_max_value_node(target_node.left)
                target_node.value = max_node.value
                target_node.left = self.delete(target_node.left, max_node.value)
                
        target_node.update_height()
        return self.rebalance(target_node)

    def get_min_value_node(self, target_node):
        node = target_node
        while node.left:
            node = node.left
        return node

    def get_max_value_node(self, target_node):
        node = target_node
        while node.right:
            node = node.right
        return node

    def in_order_traversal(self, node):
        if node is None:
            return []
        return (self.in_order_traversal(node.left) +
            [node.value] +
            self.in_order_traversal(node.right))

    def pre_order_traversal(self, node):
        if node is None:
            return []
        return ([node.value] +
            self.pre_order_traversal(node.left) +
            self.pre_order_traversal(node.right))

    def post_order_traversal(self, node):
        if node is None:
            return []
        return (self.post_order_traversal(node.left) +
                self.post_order_traversal(node.right) + 
                [node.value])

    def print_traversal(self, list):
        result = ""
        for node in list:
            result += str(node) + " "
        result = result.strip()
        if len(result) == 0:
            result = "EMPTY"
        print(result)

    def modification(self, command_list):
        for command in command_list:
            operation, value = str(command[0]), int(command[1:])
            if operation == "A":
                self.root = self.insert(self.root, value)
            elif operation == "D":
                self.root = self.delete(self.root, value)
            else:
                continue

    def traversal(self, order):
        if order == "IN":
            self.print_traversal(self.in_order_traversal(self.root))
        elif order == "PRE":
            self.print_traversal(self.pre_order_traversal(self.root))
        elif order == "POST":
            self.print_traversal(self.post_order_traversal(self.root))
        else:
            print("A correct order command is required.")

    
def parse_commands(line):
    command_list = line.split()
    order = str(command_list.pop())
    return command_list, order

def main():
    
    avltree = AVLTree()
    
    command_list, order = parse_commands(input().strip())

    avltree.modification(command_list)
    avltree.traversal(order)

if __name__ == '__main__':
    main()