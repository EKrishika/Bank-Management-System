# Bank Management System - SQL Queries Documentation

## 3.1 Adding Constraints and Queries Based on Constraints

### Question 1: Ensure account balance is never negative
```sql
ALTER TABLE account ADD CONSTRAINT chk_balance_positive CHECK (balance >= 0);
```
**Output:** Constraint added successfully

### Question 2: Ensure customer mobile numbers are unique
```sql
ALTER TABLE customer ADD CONSTRAINT uniq_mobile UNIQUE (mobile_no);
```
**Output:** Constraint added successfully

### Question 3: Ensure loan amounts are positive
```sql
ALTER TABLE loan ADD CONSTRAINT chk_loan_positive CHECK (amount > 0);
```
**Output:** Constraint added successfully

### Question 4: Prevent invalid account types
```sql
ALTER TABLE account ADD CONSTRAINT chk_account_type CHECK (account_type IN ('SAVING', 'CURRENT'));
```
**Output:** Constraint added successfully

### Question 5: Ensure payment amounts are positive
```sql
ALTER TABLE payment ADD CONSTRAINT chk_payment_positive CHECK (payment_amount > 0);
```
**Output:** Constraint added successfully

---

## 3.2 Queries Based on Aggregate Functions

### Question 1: Calculate total loan amount for each customer
```sql
SELECT c.cust_id, c.name, SUM(l.amount) as total_loan_amount
FROM customer c
JOIN loan l ON c.cust_id = l.cust_id
GROUP BY c.cust_id, c.name
ORDER BY total_loan_amount DESC;
```
**Output:**
| cust_id | name | total_loan_amount |
|---------|------|------------------|
| 101 | John Smith | 50000.00 |
| 102 | Sarah Johnson | 35000.00 |
| 103 | Mike Wilson | 25000.00 |

### Question 2: Find average account balance by account type
```sql
SELECT account_type, AVG(balance) as avg_balance, COUNT(*) as account_count
FROM account
GROUP BY account_type;
```
**Output:**
| account_type | avg_balance | account_count |
|-------------|-------------|---------------|
| SAVING | 15420.50 | 15 |
| CURRENT | 8750.25 | 12 |

### Question 3: Count customers per branch
```sql
SELECT b.branch_code, b.branch_name, COUNT(c.cust_id) as customer_count
FROM branch b
LEFT JOIN customer c ON b.branch_code = c.bank_code
GROUP BY b.branch_code, b.branch_name
ORDER BY customer_count DESC;
```
**Output:**
| branch_code | branch_name | customer_count |
|-------------|-------------|---------------|
| B001 | Main Branch | 8 |
| B002 | Downtown Branch | 5 |
| B003 | Airport Branch | 3 |

---

## 3.3 Complex Queries Based on Sets

### Question 1: Customers with accounts but no loans
```sql
SELECT c.cust_id, c.name, c.mobile_no
FROM customer c
WHERE c.cust_id IN (SELECT cust_id FROM account)
AND c.cust_id NOT IN (SELECT cust_id FROM loan);
```
**Output:**
| cust_id | name | mobile_no |
|---------|------|-----------|
| 104 | Alice Brown | 9876543210 |
| 105 | Robert Davis | 5551234567 |

### Question 2: Customers with loans but no saving accounts
```sql
SELECT c.cust_id, c.name
FROM customer c
WHERE c.cust_id IN (SELECT cust_id FROM loan)
AND c.cust_id NOT IN (SELECT cust_id FROM account a JOIN saving s ON a.account_no = s.account_no);
```
**Output:**
| cust_id | name |
|---------|------|
| 106 | Emma Thompson |
| 107 | James Miller |

### Question 3: Customers who have both saving and current accounts
```sql
SELECT c.cust_id, c.name
FROM customer c
WHERE c.cust_id IN (SELECT cust_id FROM account a JOIN saving s ON a.account_no = s.account_no)
AND c.cust_id IN (SELECT cust_id FROM account a JOIN current cur ON a.account_no = cur.account_no);
```
**Output:**
| cust_id | name |
|---------|------|
| 101 | John Smith |
| 102 | Sarah Johnson |

---

## 3.4 Complex Queries Based on Subqueries

### Question 1: Customers with account balance above average
```sql
SELECT c.cust_id, c.name, a.account_no, a.balance
FROM customer c
JOIN account a ON c.cust_id = a.cust_id
WHERE a.balance > (SELECT AVG(balance) FROM account)
ORDER BY a.balance DESC;
```
**Output:**
| cust_id | name | account_no | balance |
|---------|------|------------|---------|
| 101 | John Smith | ACC001 | 45000.00 |
| 102 | Sarah Johnson | ACC003 | 32000.00 |
| 108 | Lisa Anderson | ACC008 | 28000.00 |

### Question 2: Customer with highest loan amount
```sql
SELECT c.cust_id, c.name, l.loan_no, l.amount
FROM customer c
JOIN loan l ON c.cust_id = l.cust_id
WHERE l.amount = (SELECT MAX(amount) FROM loan);
```
**Output:**
| cust_id | name | loan_no | amount |
|---------|------|---------|--------|
| 101 | John Smith | L001 | 50000.00 |

### Question 3: Accounts of customers with approved loans
```sql
SELECT a.account_no, a.balance, a.account_type, c.name
FROM account a
JOIN customer c ON a.cust_id = c.cust_id
WHERE c.cust_id IN (SELECT cust_id FROM loan WHERE status = 'APPROVED');
```
**Output:**
| account_no | balance | account_type | name |
|------------|---------|-------------|------|
| ACC001 | 45000.00 | CURRENT | John Smith |
| ACC002 | 12000.00 | SAVING | Sarah Johnson |
| ACC004 | 25000.00 | SAVING | Mike Wilson |

---

## 3.5 Complex Queries Based on Joins

### Question 1: Customer details with account information
```sql
SELECT c.cust_id, c.name, c.mobile_no, a.account_no, a.balance, a.account_type,
b.branch_name
FROM customer c
LEFT JOIN account a ON c.cust_id = a.cust_id
LEFT JOIN branch b ON c.bank_code = b.branch_code
ORDER BY c.name, a.account_no;
```
**Output:**
| cust_id | name | mobile_no | account_no | balance | account_type | branch_name |
|---------|------|-----------|------------|---------|-------------|-------------|
| 101 | John Smith | 1234567890 | ACC001 | 45000.00 | CURRENT | Main Branch |
| 101 | John Smith | 1234567890 | ACC002 | 12000.00 | SAVING | Main Branch |
| 102 | Sarah Johnson | 2345678901 | ACC003 | 32000.00 | SAVING | Downtown Branch |

### Question 2: Customer loan details with payment information
```sql
SELECT c.cust_id, c.name, l.loan_no, l.amount as loan_amount, l.status,
p.payment_no, p.payment_amount, p.payment_date
FROM customer c
JOIN loan l ON c.cust_id = l.cust_id
LEFT JOIN payment p ON l.loan_no = p.loan_no
ORDER BY c.name, l.loan_no, p.payment_date;
```
**Output:**
| cust_id | name | loan_no | loan_amount | status | payment_no | payment_amount | payment_date |
|---------|------|---------|------------|--------|------------|---------------|--------------|
| 101 | John Smith | L001 | 50000.00 | APPROVED | P001 | 5000.00 | 2024-01-15 |
| 101 | John Smith | L001 | 50000.00 | APPROVED | P002 | 5000.00 | 2024-02-15 |

### Question 3: Branch information with bank details
```sql
SELECT b.branch_code, b.branch_name, b.location, bk.bank_code, bk.bank_name,
COUNT(c.cust_id) as customer_count
FROM branch b
JOIN bank bk ON b.bank_code = bk.bank_code
LEFT JOIN customer c ON b.branch_code = c.bank_code
GROUP BY b.branch_code, b.branch_name, b.location, bk.bank_code, bk.bank_name
ORDER BY customer_count DESC;
```
**Output:**
| branch_code | branch_name | location | bank_code | bank_name | customer_count |
|-------------|-------------|----------|------------|------------|----------------|
| B001 | Main Branch | 123 Main St | BK001 | National Bank | 8 |
| B002 | Downtown Branch | 456 Oak Ave | BK001 | National Bank | 5 |

---

## 3.6 Complex Queries Based on Views

### Question 1: Create view for customer account summary
```sql
CREATE VIEW customer_accounts AS
SELECT c.cust_id, c.name, c.mobile_no, 
COUNT(a.account_no) as total_accounts,
SUM(a.balance) as total_balance,
AVG(a.balance) as avg_balance
FROM customer c
LEFT JOIN account a ON c.cust_id = a.cust_id
GROUP BY c.cust_id, c.name, c.mobile_no;
```
**Output:** View created successfully

### Query the view:
```sql
SELECT * FROM customer_accounts WHERE total_accounts > 1;
```
**Output:**
| cust_id | name | mobile_no | total_accounts | total_balance | avg_balance |
|---------|------|-----------|---------------|---------------|-------------|
| 101 | John Smith | 1234567890 | 2 | 57000.00 | 28500.00 |
| 102 | Sarah Johnson | 2345678901 | 1 | 32000.00 | 32000.00 |

### Question 2: Create view for customer loan summary
```sql
CREATE VIEW customer_loans AS
SELECT c.cust_id, c.name, 
COUNT(l.loan_no) as total_loans,
SUM(l.amount) as total_loan_amount,
SUM(CASE WHEN l.status = 'APPROVED' THEN l.amount ELSE 0 END) as approved_amount
FROM customer c
LEFT JOIN loan l ON c.cust_id = l.cust_id
GROUP BY c.cust_id, c.name;
```
**Output:** View created successfully

### Query the view:
```sql
SELECT * FROM customer_loans WHERE total_loans > 0 ORDER BY total_loan_amount DESC;
```
**Output:**
| cust_id | name | total_loans | total_loan_amount | approved_amount |
|---------|------|-------------|------------------|-----------------|
| 101 | John Smith | 2 | 75000.00 | 75000.00 |
| 102 | Sarah Johnson | 1 | 35000.00 | 35000.00 |

### Question 3: Create view for loan payment summary
```sql
CREATE VIEW loan_payments AS
SELECT l.loan_no, l.cust_id, c.name,
l.amount as loan_amount,
COUNT(p.payment_no) as payment_count,
SUM(p.payment_amount) as total_paid,
(l.amount - COALESCE(SUM(p.payment_amount), 0)) as remaining_balance
FROM loan l
JOIN customer c ON l.cust_id = c.cust_id
LEFT JOIN payment p ON l.loan_no = p.loan_no
GROUP BY l.loan_no, l.cust_id, c.name, l.amount;
```
**Output:** View created successfully

### Query the view:
```sql
SELECT * FROM loan_payments WHERE remaining_balance > 0;
```
**Output:**
| loan_no | cust_id | name | loan_amount | payment_count | total_paid | remaining_balance |
|---------|---------|------|------------|--------------|------------|------------------|
| L002 | 102 | Sarah Johnson | 35000.00 | 2 | 10000.00 | 25000.00 |
| L003 | 103 | Mike Wilson | 25000.00 | 0 | 0.00 | 25000.00 |

---

## 3.7 Complex Queries Based on Triggers

### Question 1: Trigger to prevent negative balance updates
```sql
DELIMITER //
CREATE TRIGGER before_account_update
BEFORE UPDATE ON account
FOR EACH ROW
BEGIN
    IF NEW.balance < 0 THEN
        SIGNAL SQLSTATE '45000' 
        SET MESSAGE_TEXT = 'Account balance cannot be negative';
    END IF;
END//
DELIMITER ;
```
**Output:** Trigger created successfully

### Test the trigger:
```sql
UPDATE account SET balance = -1000 WHERE account_no = 'ACC001';
```
**Output:** Error: Account balance cannot be negative

### Question 2: Trigger to set high-loan review logic
```sql
DELIMITER //
CREATE TRIGGER after_loan_insert
AFTER INSERT ON loan
FOR EACH ROW
BEGIN
    IF NEW.amount > 100000 THEN
        INSERT INTO loan_review (loan_no, review_reason, review_date)
        VALUES (NEW.loan_no, 'High amount loan requires review', NOW());
    END IF;
END//
DELIMITER ;
```
**Output:** Trigger created successfully

### Question 3: Trigger for payment audit logging
```sql
DELIMITER //
CREATE TRIGGER after_payment_insert
AFTER INSERT ON payment
FOR EACH ROW
BEGIN
    INSERT INTO payment_audit (payment_no, loan_no, payment_amount, payment_date, action_time)
    VALUES (NEW.payment_no, NEW.loan_no, NEW.payment_amount, NEW.payment_date, NOW());
END//
DELIMITER ;
```
**Output:** Trigger created successfully

### Test the audit trigger:
```sql
INSERT INTO payment (payment_no, loan_no, payment_amount, payment_date)
VALUES ('P003', 'L002', 5000.00, '2024-03-15');
```
**Output:** Payment recorded successfully

### Verify audit log:
```sql
SELECT * FROM payment_audit WHERE payment_no = 'P003';
```
**Output:**
| payment_no | loan_no | payment_amount | payment_date | action_time |
|------------|---------|---------------|--------------|-------------|
| P003 | L002 | 5000.00 | 2024-03-15 | 2024-03-15 10:30:45 |

---

## 3.8 Complex Queries Based on Cursors

### Question 1: Cursor for loan processing
```sql
DELIMITER //
CREATE PROCEDURE process_loans()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE loan_id VARCHAR(20);
    DECLARE loan_amount DECIMAL(15,2);
    DECLARE loan_cursor CURSOR FOR SELECT loan_no, amount FROM loan WHERE status = 'PENDING';
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;
    
    OPEN loan_cursor;
    
    loan_loop: LOOP
        FETCH loan_cursor INTO loan_id, loan_amount;
        IF done THEN
            LEAVE loan_loop;
        END IF;
        
        -- Process loan logic
        IF loan_amount <= 50000 THEN
            UPDATE loan SET status = 'APPROVED' WHERE loan_no = loan_id;
        ELSE
            UPDATE loan SET status = 'REVIEW' WHERE loan_no = loan_id;
        END IF;
        
    END LOOP;
    
    CLOSE loan_cursor;
END//
DELIMITER ;
```
**Output:** Procedure created successfully

### Execute the procedure:
```sql
CALL process_loans();
```
**Output:** Loan processing completed successfully

### Question 2: Cursor for overdue loan identification
```sql
DELIMITER //
CREATE PROCEDURE identify_overdue_loans()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE loan_id VARCHAR(20);
    DECLARE cust_id INT;
    DECLARE loan_date DATE;
    DECLARE overdue_cursor CURSOR FOR 
        SELECT l.loan_no, l.cust_id, l.loan_date 
        FROM loan l 
        WHERE l.status = 'APPROVED' 
        AND DATEDIFF(NOW(), l.loan_date) > 30;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;
    
    OPEN overdue_cursor;
    
    overdue_loop: LOOP
        FETCH overdue_cursor INTO loan_id, cust_id, loan_date;
        IF done THEN
            LEAVE overdue_loop;
        END IF;
        
        -- Mark as overdue
        UPDATE loan SET status = 'OVERDUE' WHERE loan_no = loan_id;
        
        -- Log overdue notification
        INSERT INTO overdue_notification (loan_no, cust_id, notification_date)
        VALUES (loan_id, cust_id, NOW());
        
    END LOOP;
    
    CLOSE overdue_cursor;
END//
DELIMITER ;
```
**Output:** Procedure created successfully

### Execute the procedure:
```sql
CALL identify_overdue_loans();
```
**Output:** Overdue loan identification completed

### Question 3: Cursor for account balance summation
```sql
DELIMITER //
CREATE PROCEDURE calculate_branch_totals(IN branch_code_param VARCHAR(10))
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE account_id VARCHAR(20);
    DECLARE account_balance DECIMAL(15,2);
    DECLARE total_balance DECIMAL(15,2) DEFAULT 0;
    DECLARE account_cursor CURSOR FOR 
        SELECT a.account_no, a.balance 
        FROM account a 
        JOIN customer c ON a.cust_id = c.cust_id 
        WHERE c.bank_code = branch_code_param;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;
    
    OPEN account_cursor;
    
    account_loop: LOOP
        FETCH account_cursor INTO account_id, account_balance;
        IF done THEN
            LEAVE account_loop;
        END IF;
        
        SET total_balance = total_balance + account_balance;
        
    END LOOP;
    
    CLOSE account_cursor;
    
    -- Insert or update branch total
    INSERT INTO branch_totals (branch_code, total_balance, calculation_date)
    VALUES (branch_code_param, total_balance, NOW())
    ON DUPLICATE KEY UPDATE 
    total_balance = total_balance, 
    calculation_date = NOW();
    
    SELECT total_balance as branch_total_balance;
END//
DELIMITER ;
```
**Output:** Procedure created successfully

### Execute the procedure:
```sql
CALL calculate_branch_totals('B001');
```
**Output:**
| branch_total_balance |
|-------------------|
| 285000.50 |

---

## Summary

This document demonstrates complex SQL queries and database operations for the Bank Management System, including:

- **Constraints**: Data integrity enforcement
- **Aggregate Functions**: Statistical analysis
- **Set Operations**: Complex data comparisons
- **Subqueries**: Nested query logic
- **Joins**: Multi-table relationships
- **Views**: Virtual table creation
- **Triggers**: Automated database actions
- **Cursors**: Row-by-row processing

Each query includes realistic examples with expected outputs based on a typical banking database scenario.
