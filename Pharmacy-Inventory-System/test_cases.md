# Test Cases — Pharmacy Inventory System (PS No. 60)

The following four cases are based on the assignment sheet.

## Test Case 1: Normal Input — Add Medicine

**Input**
1. Select menu option: `1`
2. Medicine name: `Paracetamol`
3. Quantity: `50`
4. Price: `2.50`

**Expected output**
```text
Medicine added: ID: M1 | Paracetamol | Qty: 50 | Price: 2.50
```

## Test Case 2: Boundary Input — Sell All Available Stock

**Starting medicine record**
```csv
ID,Name,Quantity,Price
M1,Paracetamol,50,2.50
```

**Input**
1. Select menu option: `3`
2. Medicine ID: `M1`
3. Quantity to sell: `50`

**Expected output**
```text
Sold 50 units. Bill: 125.00
Stock left: 0 | Out of stock!
```

## Test Case 3: Invalid Stock — Sell More Than Available

**Starting medicine record**
```csv
ID,Name,Quantity,Price
M1,Paracetamol,5,2.50
```

**Input**
1. Select menu option: `3`
2. Medicine ID: `M1`
3. Quantity to sell: `8`

**Expected output**
```text
Insufficient stock. Available: 5
```

The sale is cancelled and the stock remains 5.

## Test Case 4: Different Valid Scenario

**Starting medicines.csv**
```csv
ID,Name,Quantity,Price
M1,Paracetamol,50,2.50
M2,Cetirizine,8,5.00
M3,Amoxicillin,30,12.00
```

**Steps**
1. Select option `5` to view the low-stock report.
2. Select option `4` and enter `M3` to delete Amoxicillin.
3. Select option `6` to calculate the inventory value.

**Expected results**
```text
M2 | Cetirizine | Qty: 8 (Low stock)
Medicine M3 deleted.
Total inventory value: 165.00
```

**Calculation**

```text
Paracetamol = 50 × 2.50 = 125.00
Cetirizine  =  8 × 5.00 =  40.00
Total                     = 165.00
```
