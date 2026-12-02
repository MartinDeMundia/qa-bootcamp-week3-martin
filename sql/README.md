# SQL Data Quality Checks | Mugambi M.  Mundia

## Description
SQL queries used to check data quality in `shop.db` and identify records that break the expected business rules.

## Checks Covered
1. Orders linked to non-existent customers.
2. Customers sharing duplicate email addresses.
3. Order items with quantities below 1.
4. Products with negative stock.
5. Orders without any items.
6. Mismatches between recorded and calculated order totals.

## How to Run
- Open `shop.db` in DBeaver.
- Run each query separately.
- Check the returned records and capture screenshots as evidence.

**Note:** An empty result means no violations were found for that check.