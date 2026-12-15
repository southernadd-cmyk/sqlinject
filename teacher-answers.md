# Byte Shop — teacher answer sheet

All records are fictional; the entire database runs inside the browser. Reset the database before demonstrating. Progress is stored locally and can be cleared separately.

1. Keyboard costs 24.99. The search statement uses a placeholder and a bound search value.
2. The apostrophe in the ordinary product name interferes with SQL text delimiters in unsafe mode.
3. The parameterised query returns O'Brien Notebook (4.25). Input is bound as data.
4. The displayed fictional credentials match the demonstration record.
5. Incorrect credentials return no matching record in parameterised mode.
6. Products: id INTEGER (primary key), name TEXT, price REAL.
7. Four products; COUNT(*) counts rows.
8. Order 1: Keyboard, quantity 2; order 2: Mouse, quantity 3. orders.product_id matches products.id.

9. Public view returns names and prices; excessive access reveals internal notes. Use access controls and explicit columns.
10. Keyboard price changes from 24.99 to 0 in the disposable copy. Least privilege can prevent an account from writing.
11. Two records become zero, then two after recovery. Backups aid recovery; restricted permissions reduce risk.

## Review answers

SQL injection is unintended interpretation of input as SQL instructions. Concatenation mixes data with code; parameter binding separates them. Generic client-facing errors avoid exposing internals. Least privilege restricts the database operations an account can perform. Real authentication requires server-side verification, appropriate salted password hashing and independent authorisation; this browser-only demo provides none of those guarantees.

Assessment: require evidence and explanations. Local completion is not tamper-resistant and does not constitute formal assessment.
