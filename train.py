# Doubly Linked List: Reversible Train Manager

class TrainCar:
    def __init__(self, carID, passengerCount):
        self.carID = carID
        self.passengerCount = passengerCount
        self.prev = None
        self.next = None


class TrainManager:
    def __init__(self):
        self.head = None
        self.tail = None

    # I. Insert a new car at the front
    def insertFront(self, carID, passengerCount):
        newCar = TrainCar(carID, passengerCount)
        if self.head is None:
            self.head = self.tail = newCar
        else:
            newCar.next = self.head
            self.head.prev = newCar
            self.head = newCar

    # II. Insert a new car at the rear
    def insertRear(self, carID, passengerCount):
        newCar = TrainCar(carID, passengerCount)
        if self.tail is None:
            self.head = self.tail = newCar
        else:
            self.tail.next = newCar
            newCar.prev = self.tail
            self.tail = newCar

    # III. Delete a car by its ID
    def deleteByID(self, carID):
        current = self.head
        while current: 
            if current.carID == carID:
                # Adjust links
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next  # deleting head

                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev  # deleting tail

                print(f"Car {carID} removed.")
                return
            current = current.next
        print(f"Car {carID} not found.")

    # IV. Display from head to tail
    def displayForward(self):
        print("Train (Front → Rear):")
        current = self.head
        while current:
            print(f"[ID:{current.carID}, Passengers:{current.passengerCount}]", end=" <=> ")
            current = current.next
        print("None\n")

    # V. Display from tail to head
    def displayBackward(self):
        print("Train (Rear → Front):")
        current = self.tail
        while current:
            print(f"[ID:{current.carID}, Passengers:{current.passengerCount}]", end=" <=> ")
            current = current.prev
        print("None\n")

    # VI. Reverse the order of the train
    def reverseTrainOrder(self):
        current = self.head
        prevNode = None
        while current:
            prevNode = current.prev
            current.prev = current.next
            current.next = prevNode
            current = current.prev
        if prevNode:
            self.head, self.tail = self.tail, self.head
        print("Train order reversed!\n")


# --- TESTING AREA ---
train = TrainManager()

# Insert cars
train.insertRear(101, 35)
train.insertRear(102, 48)
train.insertRear(103, 22)
train.insertRear(104, 50)
train.insertRear(105, 30)

train.displayForward()
train.displayBackward()

# Delete one car
train.deleteByID(104)
train.displayForward()

# Reverse the train
train.reverseTrainOrder()
train.displayForward()
train.displayBackward()
