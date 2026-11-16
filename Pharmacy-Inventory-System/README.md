# Pharmacy Inventory System

**Project Number:** PS No. 60  
**Course:** Bachelor of Technology - Computer Science and Engineering  
**Programming Language:** Python 3  
**Main Concepts:** Functions, lists, dictionaries, loops, conditions, CSV file handling and CRUD operations.

---

## 1. What does this project do?

The Pharmacy Inventory System is a simple menu-based Python program. It helps a pharmacy manage its medicine records.

The user can:
- Add a new medicine.
- View all available medicines.
- Sell medicine and calculate the bill.
- Delete a medicine record.
- Check which medicines have low stock.
- Calculate the total value of all medicines in stock.

All medicine records are stored in a file named `medicines.csv`. This means the data remains saved even after the program is closed.

## 2. Files in this project

| File | Purpose |
|---|---|
| `main.py` | Contains the complete Python program. |
| `medicines.csv` | Stores medicine ID, name, quantity and price. |
| `README.md` | Explains the project and how to run it. |
| `test_cases.md` | Contains the four assignment test cases. |

## 3. How the project works — step by step

### Overall program flow

Read this flow from top to bottom:

```text
        ┌──────────────────────┐
        │     START PROGRAM    │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ Read medicines.csv   │
        │ and load the records │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │     Show Menu        │
        │  1 to 7 options      │
        └──────────┬───────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ User selects option  │
        └──────────┬───────────┘
                   │
       ┌───────────┼──────────────────────────────┐
       │           │             │                │
       ▼           ▼             ▼                ▼
   ┌────────┐ ┌────────┐   ┌────────┐       ┌──────────┐
   │ Add    │ │ View   │   │ Sell   │       │ Delete   │
   │ (1)    │ │ (2)    │   │ (3)    │       │ (4)      │
   └───┬────┘ └───┬────┘   └───┬────┘       └────┬─────┘
       │          │            │                 │
       ▼          ▼            ▼                 ▼
   Save CSV    Display      Check stock       Remove record
               records      and make bill     and save CSV

       ┌───────────────────────────────┐
       │ Option 5: Low Stock Report    │
       │ Option 6: Inventory Value     │
       │ Option 7: Exit                │
       └───────────────────────────────┘
                   │
                   ▼
        ┌──────────────────────┐
        │ If not Exit, show    │
        │ menu again           │
        └──────────────────────┘
```

### Step 1 — Starting the program

- Python checks whether `medicines.csv` exists.
- If it exists, the program reads its records.
- Each CSV row is converted into a dictionary.
- All dictionaries are stored inside a list named `medicines`.
- If the CSV file does not exist, the program creates it with column headings.

Example of one medicine dictionary:

```python
{
    "ID": "M1",
    "Name": "Paracetamol",
    "Quantity": 50,
    "Price": 2.50
}
```

### Step 2 — Adding a medicine (Option 1)

1. The user enters the medicine name, quantity and price.
2. The program checks that the name is not empty and the numbers are valid.
3. It generates the next medicine ID, such as `M1`, `M2` or `M3`.
4. It creates a dictionary containing the medicine details.
5. The dictionary is added to the medicines list.
6. `save_data()` writes the updated list to `medicines.csv`.

### Step 3 — Viewing stock (Option 2)

1. The program checks whether the medicines list is empty.
2. If it is empty, it displays a message.
3. Otherwise, it displays each medicine's ID, name, quantity and price.

### Step 4 — Selling a medicine (Option 3)

1. The user enters the medicine ID and quantity to sell.
2. The program searches for the medicine using its ID.
3. It checks that the entered quantity is valid and greater than zero.
4. It checks whether enough stock is available.
5. If stock is insufficient, the sale is stopped and the available quantity is shown.
6. If stock is sufficient, the bill is calculated:

   **Bill = Quantity Sold × Price per Unit**

7. The sold quantity is subtracted from the available stock.
8. The updated stock is saved in the CSV file.

Example:

```text
Quantity sold = 50
Price per unit = 2.50
Bill = 50 × 2.50 = 125.00
```

### Step 5 — Deleting a medicine (Option 4)

1. The user enters the medicine ID.
2. The program searches for that ID.
3. If found, the medicine is removed from the list.
4. The updated list is saved in the CSV file.

### Step 6 — Checking low stock (Option 5)

- The program checks the quantity of every medicine.
- If quantity is below 10, that medicine is displayed as **Low stock**.
- If no medicine has less than 10 units, a sufficient-stock message is displayed.

**Condition:** `Quantity < 10`

### Step 7 — Calculating inventory value (Option 6)

The program calculates the value of every medicine still in stock.

**Formula:**

`Inventory Value = Quantity × Price`

**Total Inventory Value = Sum of all medicine values**

Example:

| Medicine | Quantity | Price | Value |
|---|---:|---:|---:|
| Paracetamol | 50 | 2.50 | 125.00 |
| Cetirizine | 8 | 5.00 | 40.00 |
| **Total** | | | **165.00** |

### Step 8 — Exiting the program (Option 7)

- The program displays an exit message.
- The menu loop stops.
- All previously saved medicine records remain in `medicines.csv`.

## 4. How to run the project

**Requirements:** Python 3.8 or later. No external libraries are needed.

1. Extract the ZIP folder.
2. Open the extracted project folder.
3. Open a terminal or command prompt in that folder.
4. Run:

```bash
python main.py
```

If your system uses `python3`, run:

```bash
python3 main.py
```

5. Select an option from 1 to 7.

**Important:** Keep `main.py` and `medicines.csv` in the same folder. Do not delete `medicines.csv` if you want to keep your saved inventory.

## 5. Sample starting data

The supplied `medicines.csv` contains:

```csv
ID,Name,Quantity,Price
M1,Paracetamol,50,2.50
M2,Cetirizine,8,5.00
M3,Amoxicillin,30,12.00
```

These records are included to help run and verify the assignment test cases. You can change or add records while testing.

## 6. Concepts used

- **List:** Stores all medicine records.
- **Dictionary:** Stores the details of one medicine.
- **Functions:** Divide the program into small, understandable tasks.
- **Loops:** Repeat the menu and process medicine records.
- **Conditions:** Check menu choices, stock and user input.
- **CSV:** Saves and loads medicine data.
- **CRUD:** Create, Read, Update and Delete medicine records.

## 7. Assignment note

The low-stock limit is 10 units. A medicine is considered low stock when its quantity is less than 10, as specified in the problem statement.

This is an educational console application. It is intended for learning inventory management and does not provide medical advice.
