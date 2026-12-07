Class Diagram

# Class Diagram

## Inventory Management System (IMS)

The class diagram represents the main entities of the Inventory Management System and illustrates how they relate to one another.

## Main System Entities

### User
Stores user information, including name, email, hashed password, and assigned role.

### Role
Defines the four user roles in the system:
- Owner
- Manager
- Storekeeper
- Sales Personnel

### Product
Stores product information, including product name, SKU, price, available quantity, and reorder level.

### Sale
Stores sales transaction information, including the product sold, quantity, selling price, and responsible user.

### IncomingStock
Records incoming inventory, including product information, supplier, quantity received, and the responsible user.

### StockAuditLog
Records inventory changes and identifies the users responsible for those changes.

## Entity Relationships

- A user can record multiple sales.
- A user can record multiple incoming stock transactions.
- A user can be associated with multiple stock audit records.
- A product can be associated with multiple sales.
- A product can be associated with multiple incoming stock transactions.
- A product can have multiple stock audit records.
- Each user is assigned a role that determines their system permissions.

## Class Diagram

![Class Diagram](Class%20diagram.png)

## Implementation

The diagram represents the conceptual domain model of the application. The actual system is implemented using Python, Flask functions, MySQL tables, and SQL queries.

## Conclusion

The class diagram provides an overview of how inventory data, user information, and transaction records are organized and connected within the system.
