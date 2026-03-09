import streamlit as st

# ------------------------------
# Vehicle Class
# ------------------------------

class Vehicle:
    def __init__(self, vehicle_id, brand, rent_per_day):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.rent_per_day = rent_per_day
        self.__available = True

    def calculate_rent(self, days):
        return self.rent_per_day * days

    def is_available(self):
        return self.__available

    def rent_vehicle(self):
        if self.__available:
            self.__available = False
            return True
        return False

    def return_vehicle(self):
        self.__available = True


# ------------------------------
# Car Class
# ------------------------------

class Car(Vehicle):
    def __init__(self, vehicle_id, brand, rent_per_day, doors):
        super().__init__(vehicle_id, brand, rent_per_day)
        self.doors = doors
        self.type = "Car"


# ------------------------------
# Bike Class
# ------------------------------

class Bike(Vehicle):
    def __init__(self, vehicle_id, brand, rent_per_day, engine_capacity):
        super().__init__(vehicle_id, brand, rent_per_day)
        self.engine_capacity = engine_capacity
        self.type = "Bike"


# ------------------------------
# Rental System
# ------------------------------

class RentalSystem:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def find_vehicle(self, vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id:
                return vehicle
        return None


# ------------------------------
# Initialize Session State
# ------------------------------

if "rental_system" not in st.session_state:

    rental_system = RentalSystem()

    rental_system.add_vehicle(Car(1, "Toyota", 2000, 4))
    rental_system.add_vehicle(Car(2, "Honda", 1800, 4))
    rental_system.add_vehicle(Car(3, "Mahindra Thar", 2500, 4))
    rental_system.add_vehicle(Car(4, "Hyundai", 2200, 4))

    rental_system.add_vehicle(Bike(5, "Yamaha", 800, 150))
    rental_system.add_vehicle(Bike(6, "Royal Enfield", 1200, 350))
    rental_system.add_vehicle(Bike(7, "Harley Davidson", 2000, 1800))
    rental_system.add_vehicle(Bike(8, "KTM 390 Duke", 1000, 399))

    st.session_state.rental_system = rental_system
    st.session_state.rented_vehicle = None

rental_system = st.session_state.rental_system


# ------------------------------
# Streamlit UI
# ------------------------------

st.title("🚗 Vehicle Rental System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Show Vehicles", "Rent Vehicle", "Return Vehicle"]
)

# ------------------------------
# Show Vehicles
# ------------------------------

if menu == "Show Vehicles":

    st.subheader("Available Vehicles")

    for vehicle in rental_system.vehicles:

        status = "✅ Available" if vehicle.is_available() else "❌ Not Available"

        st.write(f"**Vehicle ID:** {vehicle.vehicle_id}")
        st.write(f"**Type:** {vehicle.type}")
        st.write(f"**Brand:** {vehicle.brand}")
        st.write(f"**Rent per Day:** ₹{vehicle.rent_per_day}")
        st.write(f"**Status:** {status}")
        st.write("---")


# ------------------------------
# Rent Vehicle
# ------------------------------

elif menu == "Rent Vehicle":

    st.subheader("Rent a Vehicle")

    vehicle_id = st.number_input("Enter Vehicle ID", min_value=1, step=1)
    days = st.number_input("Enter Number of Days", min_value=1, step=1)

    vehicle = rental_system.find_vehicle(vehicle_id)

    if vehicle:

        total_cost = vehicle.calculate_rent(days)

        st.write(f"### Total Rent: ₹{total_cost}")

        st.write("### Scan QR to Pay")

        # Display QR Code
        st.image("C:\\Users\\alosh\\Downloads\\gpay.jpeg", width=250)

        st.info("Scan using Google Pay / PhonePe / Paytm")

        st.write("UPI ID: ampm80080@okhdfcbank")

        if st.button("I Have Paid"):

            if vehicle.rent_vehicle():

                st.session_state.rented_vehicle = vehicle
                st.success("Payment received! Vehicle rented successfully.")

            else:
                st.error("Vehicle not available")

    else:
        st.info("Enter a valid Vehicle ID")


# ------------------------------
# Return Vehicle
# ------------------------------

elif menu == "Return Vehicle":

    st.subheader("Return Vehicle")

    if st.session_state.rented_vehicle:

        vehicle = st.session_state.rented_vehicle

        st.write(f"You rented: **{vehicle.brand}**")

        if st.button("Return Now"):

            vehicle.return_vehicle()
            st.success("Vehicle returned successfully!")

            st.session_state.rented_vehicle = None

    else:
        st.warning("No vehicle rented currently.")