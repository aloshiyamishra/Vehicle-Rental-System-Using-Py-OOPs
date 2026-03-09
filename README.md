
# 🚗 Vehicle Rental System

A **web-based Vehicle Rental System** built using **Python and Streamlit**.  
The application allows users to view available vehicles, rent them for a selected number of days, pay using a **UPI QR code**, and return the vehicle after use.

This project demonstrates **Object-Oriented Programming (OOP)** concepts along with an **interactive Streamlit interface**.

---

# 📌 Features

- View available vehicles
- Rent vehicles for a specific number of days
- Automatic rent calculation
- QR-based UPI payment option
- Return rented vehicles
- Simple and interactive web interface

---

# 🛠 Tech Stack

| Technology | Usage |
|------------|-------|
| Python | Core programming |
| Streamlit | Web interface |
| OOP Concepts | Code structure |
| UPI QR | Payment simulation |

---

# 🧠 OOP Concepts Implemented

**Encapsulation**
```
self.__available
```

**Inheritance**
```
class Car(Vehicle)
class Bike(Vehicle)
```

**Abstraction**
Users interact with simple functions like:
- Rent vehicle
- Return vehicle
- View vehicles

---

# 📂 Project Structure

```
Vehicle-Rental-System
│
├── VehicleRent.py
├── qr.png
├── screenshots
│   ├── homepage.png
│   ├── rent_vehicle.png
│
└── README.md
```

---

# 🖥 Application Preview

## Home Page
![Home Page](https://github.com/aloshiyamishra/Vehicle-Rental-System-Using-Py-OOPs/blob/bd67c0104e3f6c1010a31beaeaa60cb13cd72604/Screenshot%202026-03-09%20104548.png)

## Rent Vehicle Page
![Rent Vehicle](https://github.com/aloshiyamishra/Vehicle-Rental-System-Using-Py-OOPs/blob/bd67c0104e3f6c1010a31beaeaa60cb13cd72604/Screenshot%202026-03-09%20104618.png)

## Return Vehicle Page
![Return Vehicle](https://github.com/aloshiyamishra/Vehicle-Rental-System-Using-Py-OOPs/blob/bd67c0104e3f6c1010a31beaeaa60cb13cd72604/Screenshot%202026-03-09%20104639.png)

---

# ▶️ How to Run the Project

### 1. Install dependencies
```
pip install streamlit
```

### 2. Run the app
```
streamlit run VehicleRent.py
```

### 3. Open in browser
```
http://localhost:8501
```

---

# 💳 Payment Method

Users can scan the **UPI QR Code** using:
- Google Pay
- PhonePe
- Paytm
- Any UPI app

After payment, the user confirms the transaction to rent the vehicle.

---

# 🔮 Future Improvements

- User authentication system
- Database integration (MySQL / MongoDB)
- Admin dashboard
- Online payment gateway integration
- Booking history tracking
- Mobile application version

---

# 👩‍💻 Author

**Aloshiya Mishra**
