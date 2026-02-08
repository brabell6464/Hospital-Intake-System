class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None
    pass 



class DoctorTree:
    def __init__(self):
        self.root = None
    def insert(self, parent, name, side):
        new_node = DoctorNode(name)
        if side == "left":
            if parent.left is None:
                parent.left = new_node
            else:
                print("Left child already exists.")
        elif side == "right":
            if parent.right is None:
            
                parent.right = new_node 
        else:
            print("Right child already exists.")
    
    def preorder(self, node):
    
            if node is None:
                return []

            result = [node.name]
            result += self.preorder(node.left)
            result += self.preorder(node.right)

            return result

    def inorder(self, node):
        
        if node is None:
            return []

        result = []
        result += self.inorder(node.left)
        result.append(node.name)
        result += self.inorder(node.right)

        return result

    def postorder(self, node):
    
        if node is None:
            return []

        result = []
        result += self.postorder(node.left)
        result += self.postorder(node.right)
        result.append(node.name)

        return result

# Test your DoctorTree and DoctorNode classes here
if __name__ == "__main__":
        tree = DoctorTree()

tree.root = DoctorNode("Dr. Adams")

tree.insert(tree.root, "Dr. Brown", "left")
tree.insert(tree.root, "Dr. Clark", "right")

tree.insert(tree.root.left, "Dr. Davis", "left")
tree.insert(tree.root.left, "Dr. Evans", "right")

print("Preorder:", tree.preorder(tree.root))
print("Inorder:", tree.inorder(tree.root))
print("Postorder:", tree.postorder(tree.root))
pass 


"""
Reflection

Using a tree for the doctor structure makes sense because it naturally represents hierarchy and relationships.
In a hospital setting, doctors can be organized by departments, seniority, or reporting structure, and a tree
lets each doctor connect to subgroups in a clean, logical way. Instead of storing everything in one flat list,
the tree allows the system to quickly move through branches of related doctors, which becomes especially useful
as the organization grows larger.

Traversal methods are important because they give different ways to process the same structure depending on
the goal. Preorder traversal is useful when you want to visit a parent doctor before their subordinates, such
as displaying leadership first or copying the structure. Inorder traversal is often used in sorted systems,
like binary search trees, where data needs to appear in order. Postorder traversal is helpful when removing or
closing structures since it processes all children before the parent, which prevents losing references.

Heaps are ideal for real-time systems like emergency intake because they always keep the highest-priority
patient ready to be treated next. Instead of sorting the entire list every time someone arrives, the heap
repositions only what’s needed, making insertions and removals very fast. This mirrors how hospitals actually
work — the most urgent patient gets seen immediately, while less urgent cases wait their turn. It’s an
efficient and realistic way to manage constantly changing priorities.
"""

