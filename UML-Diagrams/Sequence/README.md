Sequence Diagram

# Sequence Diagram

## Inventory Management System (IMS)

The sequence diagram illustrates how the Inventory Management System processes a sales transaction, from the moment the Sales Personnel enters the sales information until the transaction is completed.

## System Participants

- Sales Personnel: Initiates the sales transaction.
- Sales Form: Collects and submits sales information.
- Flask Backend: Validates and processes the transaction.
- MySQL Database: Stores product, sales, and stock audit records.

## Sales Transaction Process

1. The Sales Personnel selects a product and enters the quantity to be sold.
2. The sales form submits the information to the Flask backend.
3. The backend checks the available stock in the database.
4. If sufficient stock is available:
   - The sale is recorded.
   - The product quantity is reduced.
   - The stock change is recorded in the stock audit log.
   - The database transaction is committed.
   - A confirmation message is displayed.
5. If insufficient stock is available:
   - The transaction is rejected.
   - An error message is displayed.
   - The inventory quantity remains unchanged.

## Low-Stock Notifications

Low-stock notifications are calculated when the Owner or Manager opens the inventory dashboard.

Products that reach or fall below their reorder level are identified for restocking.

## Sequence Diagram

![Sequence Diagram](Sequence%20Diagram.png)

## Conclusion

The sequence diagram demonstrates how the system processes sales, maintains accurate inventory records, and prevents users from selling more products than are available in stock.
