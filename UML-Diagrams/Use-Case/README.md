Use-Case Diagram

# Use Case Diagram

## Inventory Management System (IMS)

The use case diagram illustrates how different users interact with the Inventory Management System based on their assigned roles and responsibilities.

## System Actors

### Owner
- Log in to the system.
- Register Managers, Storekeepers, and Sales Personnel.
- Manage inventory.
- View the inventory dashboard.
- View low-stock notifications.
- Generate and download reports.

### Manager
- Log in to the system.
- Register authorized staff accounts.
- Manage inventory.
- View the inventory dashboard.
- View low-stock notifications.
- Generate and download reports.

### Storekeeper
- Log in to the system.
- Add products.
- Search for products.
- Record incoming stock.

### Sales Personnel
- Log in to the system.
- Add products.
- Search for products.
- Record sales.
- Record incoming stock.

## System Functionality

The system automatically updates inventory quantities when sales and incoming stock transactions are recorded. Stock changes are recorded in the stock audit log for accountability.

Low-stock notifications are calculated when the management dashboard loads.

Owners and Managers can generate sales, purchase, and current stock level reports. Reports can also be downloaded in PDF and CSV formats.

## Use Case Diagram

![Use Case Diagram](Use-Case%20Diagram.png)

## Conclusion

The use case diagram provides an overview of the system's functionality and shows how role-based access control separates user responsibilities.
