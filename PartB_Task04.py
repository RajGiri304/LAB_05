class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if self.is_empty():
            return "No customers to serve"
        return self.queue.pop(0)

    def is_empty(self):
        return len(self.queue) == 0

    def display(self):
        return self.queue


# ---- Simulation ----
q = Queue()

# Adding customers
q.enqueue("Sonam")
q.enqueue("Pema")
q.enqueue("Karma")

print("Customers waiting:")
print(q.display())

# Serving first customer
served = q.dequeue()
print("Serving customer:", served)

print("Remaining queue:")
print(q.display())