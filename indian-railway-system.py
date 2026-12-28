# Defining Variable for Indian System

train_name =  "Rajdhani Express"
train_number = 12301
ticket_price = 2450.50
is_ac_available = True
seat_numbers = [1,2,3,4,5]

#  Showing the Details using print Fuction 

print("Train Name:", train_name)
print("Train Number:", train_number)
print("Ticket Price:", ticket_price)
print("AC Availability:", is_ac_available)
print("Seat Numbers:", seat_numbers)

# Show the data type of the variables using type fucntion 

print("The data type of train_name:", type(train_name))
print("The data type of train_number:", type(train_number))
print("The data type of ticket price:", type(ticket_price))
print("The data type of is_ac_available:", type(is_ac_available))
print("The data type of seat_numbers:", type(seat_numbers))

# Getting passenger information 

print("===Indian railway booking system===")
passenger_name = input("Enter passenger name:")
age = int(input("Enter age:"))
destination = input("Enter destination:")

# Display booking confirmation 

print("\n=== Booking Details ===")
print(f"passenger: {passenger_name}")
print(f"age: {age}")
print(f"Destination: {destination}")
print(f"Booking confirmed!")

# Arithmetic operators

base_price = 1500
service_charge = 100
total_price =  base_price + service_charge

print(f"Base Price: ${base_price}")
print(f"Service charge: ${service_charge}")
print(f"Total price: ${total_price}")

# Comparison operators 

passenger_age = 25
senior_citizen_age = 60
is_senior = passenger_age >= senior_citizen_age

print(f"NIS passenger senior citizen? {is_senior}")

# Age based Pricigs

age = int(input("enter passenger age:"))
if age < 5:
    price = 0
    category = "Infant (Free)"
elif age < 12:
    price = 750
    category =  " child (50% discount)"
elif age >= 60:
    price= 1200
    category =  "Senior Citizen (20% discount)"
else:
    price = 1500
    category = "adult"
print(f"category: {category}")
print(f"ticket price: ${price}")

# From Loop = display available trains

trains = [
    {"name": "Rajdhani Express", "number": 12301, "destination": "New Delhi"},
    {"name": "Godan Express", "number": 50001, "destination": "Chennai"},
    {"name": "Shatabdi Express", "number": 12291, "destination": "Mumbai"}
]

print("available train:")
for train in trains:
    print(f"{train['number']}  - {train['name']} to {train['destination']}")

# While Loop - Booking System Menu

print("\n===Booking Menu ===")
choice = 0

while choice != 3:
    print("1. Book Ticket")
    print("2. check status")
    print("3. Exit ")
    choice = int(input("enter your choice:"))

if choice == 1:
    print("Booking Ticket ......")
elif choice == 2:
    print("checking status ")
elif choice == 3:
    print("Thank you for using Indian Railway!")
else :
    print("Invalid choice!")

# Ticket Price Calculator 

def calculate_ticket_price(distance,class_type):
    base_rate =0.5

    if class_type == "Sleeper":
        multiplier = 1.0
    elif class_type == "AC 3 Tier":
        multiplier = 1.5 
    elif class_type == "AC 2 Tier":
        multiplier = 2.0
    elif class_type == "AC 1st Class":
        multiplier = 3.0
    else:
        multiplier = 1.0

    price = distance * base_rate * multiplier

    return round(price,2)

distance =  500
class_type = "AC 2 Tier"
price = calculate_ticket_price(distance,class_type)

print(f"Price for {distance}km in {class_type}: ${price}")

# Ticket Booking
 
def  book_ticket(passenger_name, age, destination,class_type= "sleeper"):
    ticket = {
        "Passenger Name": passenger_name,
        "Age": age,
        "Destination": destination,
        "Booking Id":f"BK{hash(passenger_name)% 10000:04d}"    }
    return ticket

def get_passenger_datails(*args,**kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

ticket1 = book_ticket("Rahul Kumar", 28, "Mumbai")
ticket2 = book_ticket("Priya Singh", 32, "Delhi","AC 3 Tier")

print("\nTicket 1:", ticket1)
print("Ticket 2:", ticket2)

get_passenger_datails("Rahul", 28, "Mumbai", class_type = "Sleeper", meal_preference = "Veg")

# Calculate Discounts

calculate_discount = lambda price, disount_percentage : price * (1 - disount_percentage/100)

original_price = 1500

discounted_price = calculate_discount(original_price,20)

print(f"Original: ${original_price}, Discounted Price: ${discounted_price}")

# Trains details using build in functions

train = [
    {"name": "Rajdhani", "price": 2500, "duration": 16},
    {"name": "Shatabdi", "price": 1800, "duration": 8},
    {"name": "Rajdhani", "price": 2000, "duration": 12},
]

# Map

train_names = list(map(lambda x: x['name'], train))
print(f"\nTrain Names: {train_names}")

# Filter

affordable_trains =  list(filter(lambda x: x['price'] < 2200, train))
print("Affordable Trains: ",[t["name"] for t in affordable_trains])

# Sorted

sorted_by_price =  sorted(train,key= lambda x: x['price'])
print("Sorted by Price: ",[t["name"] for t in sorted_by_price])

# OOP based Train System

class Train:
    def __init__(self,train_number,name,source,destination,total_seats):
        self.train_number =train_number
        self.name = name
        self.source = source
        self.destination = destination
        self.total_seats = total_seats
        self.available_seats = total_seats

    def display_info(self):
        print(f"{self.train_number} - {self.name}")
        print(f"Route: {self.source} to {self.destination}")
        print(f"Available Seats: {self.available_seats}/{self.total_seats}")

    def book_seats(self):
        if self.available_seats > 0:
            self.available_seats -= 1
            return True
        return False

train1 = Train(12301, "Rajdhani Express", "Howrah", "New Delhi", 500)
train2 = Train(12001,"Shatabdi Express","Chennai", "Bangalore", 400)

print("==Train Information==")
train1.display_info()
print()
train2.display_info()

print("\n==Booking Tickets==")

if train1.book_seats():
    print("Seat Booked successfully in Rajdhani Express")
    train1.display_info()

# Inheritance
class Train:
    def __init__(self, train_number,name,source,destination):
        self.train_number = train_number
        self.name = name
        self.source = source
        self.destination = destination

    def get_info(self):
        return f"{self.train_number} - {self.name}"

class ExpressTrain(Train):
    def __init__(self,train_number,name,source,destination,max_speed):
        super().__init__(train_number,name,source,destination)
        self.max_speed = max_speed

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info} (Max Speed: {self.max_speed} km/h)"

class PassengerTrain(Train):
    def __init__(self, train_number, name, source, destination,stops):
        super().__init__(train_number, name, source, destination)
        self.stops = stops

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info} (Stop: {len(self.stops)})"

express = ExpressTrain(12301,"Rajdhani Express", "Howrah", "New Delhi", 130)
passenger = PassengerTrain(11001, "Intercity Express", "Mumbai", "pune",["Lonavala", "Khandala"])

print("==Train Types==")
print(f"Express Train: {express.get_info()}")
print(f"Passenger Train: {passenger.get_info()}")

class BankAcoount:
    def __init__(self,account_number,initial_balance=0):
        self._account_number = account_number #protected attribute
        self._balance = initial_balance  #private attribute

    @property
    def balance(self):
        return self._balance

    @property
    def account_number(self):
        return self._account_number

    def deposit(self,amount):
        if amount  > 0:
            self._balance += amount
            print(f"Deposited Amount: ${amount}.New Balance: ${self.balance}")
        else:
            print("Invalid Amount!!")

    def withdraw(self,amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Withdraw Amount: ${amount}. New Balance: ${self._balance}")
        else:
            print("Invalid withdrawl or insufficient funds!!")

            print("==Bank Account")

account =  BankAcoount("IR123456789")
account.deposit(1000)
account.withdraw(500)
account.balance
account._account_number
print("Current Balance: $",account.balance)

class Ticket:
    def __init__(self,passenger_name, train_number, seat_number):
        self.__passenger_name = passenger_name
        self.__train_number = train_number
        self.__seat_number = seat_number
        self.__is_confirmed =  False

    def confirm_ticket(self):
        self.__is_confirmed = True

    def Details(self):
        status = "Confirmed" if self.__is_confirmed else "Pending"
        return{
            "Passenger: ":self.__passenger_name,
            "Train: ":self.__train_number,
            "seat Number: ":self.__seat_number,
            "status: ":status,
        }
    
print("\n==Ticket==")

ticket = Ticket("Abu Huraira",12301, 'A5')
print("Before Confirmation: ", ticket.Details())
ticket.confirm_ticket()
print("After Confirmation: ", ticket.Details())

#polymorphism

class PaymentMethod:
    def process_payment(self,amount):
        raise NotImplementedError("Sub-class must implement Abstract Method")

class CreditCard(PaymentMethod):
    def process_payment(self, amount):
        return f"Processing {amount} via Credit Card."

class DebitCard(PaymentMethod):
    def process_payment(self, amount):
        return f"Processing {amount} via Debit Card."


class UPI(PaymentMethod): 
        def process_payment(self,amount):
            return f"Processing {amount} via UPI."

class NetBanking(PaymentMethod):
        def process_payment(self,amount):
            return f"Processing {amount} via Netbanking."

def make_payment(payment_method,amount):
        return payment_method.process_payment(amount)

print("==Payment Method==")

payment =[
    CreditCard(),
    DebitCard(),
    UPI(),
    NetBanking()
]
for method in payment:
    print(make_payment(method, 1500))

class ticket:
    def __init__(self,pnr,passenger_name):
        self.pnr = pnr
        self.passenger_name = passenger_name

    def __str__(self):
        return f"Ticket(pnr='{self.pnr}', Passenger_name='{self.passenger_name}')"

    def __repr__(self):
        return self.__str__()

    def __eq__(self,other):
        if isinstance(other,ticket):
            return self.pnr == other.pnr
        return False
    
print("== Ticket Magic Methods ==")

ticket1 = ticket("1234567890","Rahul Kumar")
ticket2 = ticket("1234567890","Rahul Kumar")
ticket3 = ticket("0987654321","Priya Singh")

print(f"Use-Friendly: {ticket1}")
print((f"Developer-Friendly: {repr(ticket2)}"))
print(f"Ticket1 == Ticket2: {ticket1 == ticket2}")
print(f"Ticket1 == Ticket3: {ticket1 == ticket3}")

# Train schedule management

train_schedule = []

train_schedule.append({
    "number":12301,
    "name":"Rajdhani Express",
    "departure":"14:00",
    "arrival":"10:30",
    "duration":"20h 30h"
})

train_schedule.append({
    "number":12001,
    "name":"Shatabdi Express",
    "departure":"06:00",
    "arrival":"4h 30h"
 })

# List Operation
print("Train Schedule")
print(f"Total Trains: {len(train_schedule)}")
first_train = train_schedule[0]
print(f"First Train: {first_train}")
morning_trains = train_schedule[:1]
print(f"morning train: {[t['name'] for t in morning_trains]}")
print(morning_trains)

def safe_file_read(filename):
    try:
        with open(filename,'r') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File' {filename}' not found!")
        return None
    except PermissionError:
        print(f"Error: No permission to read {filename}")
        return None
    except Exception as e:
        print(f"Error: Error reading file {e}")
        return None

def safe_file_write(filename,content):
        try:
            with open(filename,'w') as file:
                file.write(content)
                print(f"Successfully wrote to {filename}")
                return True
        except PermissionError:
            print(f'No Permission to write {filename}')
            return False
        except Exception as e:
            print(f"Error: Error writing file {e}")
            return False

def backup_file(filename):
    try:
        if filename:
            backup_name = f"{filename}.backup"
            with open(filename, 'r') as original:
                content = original.read()
                with open(backup_name,'w')as backup:
                    backup.write(content)
                    print(f"backup create: {backup_name}")
                    return True
        else:
            print(f"File: '{filename}' do not exists!")
    except Exception as e:
        print(f"Error: error creating backup {e}")
        return False

print("==Safe File Operations==")

content = safe_file_read("example.txt")

safe_file_write("date.txt","sample booking date")
backup_file("date.txt")
content = safe_file_read("date.txt")

if content:
    print(f"File Content: {content}")
                
            
        
