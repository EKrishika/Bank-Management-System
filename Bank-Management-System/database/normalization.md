# Database Normalization Documentation - Bank Management System

## Overview
This document demonstrates the normalization process from 1NF to 5NF for the Bank Management System database.

## Initial Unnormalized Data

```
Customer_Data: 
cust_id, name, mobile_no, address, bank_code, branch_name, location, 
account_no, balance, account_type, interest_rate, overdraft_limit,
loan_no, loan_amount, loan_status, payment_no, payment_amount, payment_date,
emp_id, emp_name, emp_position, salary
```

## 1NF (First Normal Form)

**Rules:**
- Atomic values only
- No repeating groups
- Primary key defined

**1NF Tables:**

### Customer
| cust_id | name | mobile_no | address | bank_code |
|----------|------|-----------|---------|----------|
| 101 | John Smith | 1234567890 | 123 Main St | B001 |

### Account
| account_no | cust_id | balance | account_type | interest_rate | overdraft_limit |
|------------|---------|---------|-------------|---------------|----------------|
| ACC001 | 101 | 50000.00 | CURRENT | NULL | 10000.00 |
| ACC002 | 101 | 25000.00 | SAVING | 4.5 | NULL |

### Loan
| loan_no | cust_id | amount | status | loan_date |
|---------|---------|--------|--------|-----------|
| L001 | 101 | 50000.00 | APPROVED | 2024-01-15 |

### Payment
| payment_no | loan_no | payment_amount | payment_date |
|------------|---------|---------------|--------------|
| P001 | L001 | 5000.00 | 2024-02-15 |

### Branch
| branch_code | branch_name | location | bank_code |
|-------------|-------------|----------|----------|
| B001 | Main Branch | 123 Main St | BK001 |

### Employee
| emp_id | emp_name | position | salary | branch_code |
|--------|---------|----------|---------|-------------|
| E001 | Alice Johnson | Manager | 75000.00 | B001 |

## 2NF (Second Normal Form)

**Rules:**
- Must be in 1NF
- No partial dependencies
- All non-key attributes depend on entire primary key

**2NF Tables:**

### Saving (subtype of Account)
| account_no | interest_rate |
|------------|---------------|
| ACC002 | 4.5 |

### Current (subtype of Account)
| account_no | overdraft_limit |
|------------|----------------|
| ACC001 | 10000.00 |

## 3NF (Third Normal Form)

**Rules:**
- Must be in 2NF
- No transitive dependencies
- Non-key attributes depend only on primary key

**3NF Tables:**

### Bank
| bank_code | bank_name |
|----------|-----------|
| BK001 | National Bank |

### Customer (updated)
| cust_id | name | mobile_no | address | bank_code |
|----------|------|-----------|---------|----------|
| 101 | John Smith | 1234567890 | 123 Main St | BK001 |

### Branch (updated)
| branch_code | branch_name | location | bank_code |
|-------------|-------------|----------|----------|
| B001 | Main Branch | 123 Main St | BK001 |

## BCNF (Boyce-Codd Normal Form)

**Rules:**
- Must be in 3NF
- Every determinant is a candidate key

**BCNF Analysis:**
All tables satisfy BCNF as every functional dependency has a determinant that is a candidate key.

### Employee Assignment (if needed for BCNF)
| emp_id | cust_id | assignment_date |
|--------|---------|----------------|
| E001 | 101 | 2024-01-01 |

## 4NF (Fourth Normal Form)

**Rules:**
- Must be in BCNF
- No multi-valued dependencies
- Independent multivalued attributes separated

**4NF Tables:**

### Customer_Services
| cust_id | service_type | service_value |
|---------|-------------|---------------|
| 101 | MOBILE | 1234567890 |
| 101 | EMAIL | john@email.com |

### Account_Features
| account_no | feature_type | feature_value |
|------------|-------------|---------------|
| ACC001 | OVERDRAFT | 10000.00 |
| ACC001 | CHECKING | TRUE |

## 5NF (Fifth Normal Form)

**Rules:**
- Must be in 4NF
- No join dependencies
- Cannot be reconstructed by joining other tables

**5NF Tables:**

### Customer_Account_Loan (ternary relationship)
| cust_id | account_no | loan_no |
|---------|------------|---------|
| 101 | ACC001 | L001 |
| 102 | ACC002 | L002 |

### Branch_Employee_Customer (ternary relationship)
| branch_code | emp_id | cust_id |
|-------------|--------|---------|
| B001 | E001 | 101 |
| B002 | E002 | 102 |

## Normalization Chart

| Normal Form | Key Requirements | Tables in Bank System | Issues Resolved |
|-------------|------------------|----------------------|----------------|
| **1NF** | Atomic values, no repeating groups | Customer, Account, Loan, Payment, Branch, Employee | Eliminates repeating groups, ensures atomicity |
| **2NF** | No partial dependencies | + Saving, Current | Eliminates partial dependencies on composite keys |
| **3NF** | No transitive dependencies | + Bank | Eliminates transitive dependencies (branch → bank) |
| **BCNF** | Every determinant is candidate key | + Employee_Assignment | Ensures all functional dependencies are proper |
| **4NF** | No multi-valued dependencies | + Customer_Services, Account_Features | Separates independent multivalued attributes |
| **5NF** | No join dependencies | + Customer_Account_Loan, Branch_Employee_Customer | Eliminates join dependencies in complex relationships |

## Final Normalized Schema

### Core Entities
```sql
-- Bank Entity
CREATE TABLE bank (
    bank_code VARCHAR(10) PRIMARY KEY,
    bank_name VARCHAR(100) NOT NULL
);

-- Branch Entity
CREATE TABLE branch (
    branch_code VARCHAR(10) PRIMARY KEY,
    branch_name VARCHAR(100) NOT NULL,
    location VARCHAR(200),
    bank_code VARCHAR(10) REFERENCES bank(bank_code)
);

-- Customer Entity
CREATE TABLE customer (
    cust_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    mobile_no VARCHAR(20) UNIQUE NOT NULL,
    address VARCHAR(200),
    bank_code VARCHAR(10) REFERENCES bank(bank_code),
    managed_by INT REFERENCES employee(emp_id)
);

-- Employee Entity
CREATE TABLE employee (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(100) NOT NULL,
    position VARCHAR(50),
    salary DECIMAL(12,2),
    branch_code VARCHAR(10) REFERENCES branch(branch_code)
);

-- Account Entity (ISA pattern)
CREATE TABLE account (
    account_no VARCHAR(20) PRIMARY KEY,
    cust_id INT REFERENCES customer(cust_id),
    balance DECIMAL(15,2) CHECK (balance >= 0),
    account_type VARCHAR(10) CHECK (account_type IN ('SAVING', 'CURRENT'))
);

-- Saving Subtype
CREATE TABLE saving (
    account_no VARCHAR(20) PRIMARY KEY REFERENCES account(account_no),
    interest_rate DECIMAL(5,2) DEFAULT 4.0
);

-- Current Subtype
CREATE TABLE current (
    account_no VARCHAR(20) PRIMARY KEY REFERENCES account(account_no),
    overdraft_limit DECIMAL(15,2) DEFAULT 0
);

-- Loan Entity
CREATE TABLE loan (
    loan_no VARCHAR(20) PRIMARY KEY,
    cust_id INT REFERENCES customer(cust_id),
    amount DECIMAL(15,2) CHECK (amount > 0),
    status VARCHAR(20) DEFAULT 'PENDING',
    loan_date DATE DEFAULT CURRENT_DATE
);

-- Payment Entity
CREATE TABLE payment (
    payment_no VARCHAR(20) PRIMARY KEY,
    loan_no VARCHAR(20) REFERENCES loan(loan_no),
    payment_amount DECIMAL(15,2) CHECK (payment_amount > 0),
    payment_date DATE DEFAULT CURRENT_DATE
);
```

## Benefits of 5NF Normalization

1. **Data Integrity**: Eliminates anomalies and ensures consistency
2. **Reduced Redundancy**: Each piece of data stored only once
3. **Flexibility**: Easy to modify structure without affecting other data
4. **Scalability**: Handles complex relationships efficiently
5. **Maintainability**: Clear separation of concerns

## Normalization Summary

The Bank Management System database follows proper normalization principles:

- **1NF**: All tables have atomic values and primary keys
- **2NF**: No partial dependencies exist
- **3NF**: No transitive dependencies present
- **BCNF**: All functional dependencies are properly formed
- **4NF**: Multi-valued dependencies are separated
- **5NF**: Complex relationships are properly decomposed

This ensures data integrity, eliminates anomalies, and provides a robust foundation for banking operations.
