# 📊 Advanced Expense Tracker Engine

A high-efficiency, console-based financial ledger utility built using Python. This application demonstrates state management using key-value hashes (dictionaries), data aggregation, strict real-time mathematical sync, and conditional data purging.

---

## 🚀 Key Features

* **State Management via Dictionary Hash Maps:** Utilizes an optimized Python dictionary lookup model to organize and store financial data, making reads, updates, and deletes computationally efficient.
* **Smart Duplication & Aggregation Logic:** Automatically formats item tokens to lowercase to prevent redundant data entries. If an item already exists, the engine aggregates/merges the cost into the existing record instead of creating duplicate rows.
* **Double-Layer Data Integrity Validation:** * Rejects null or blank string variables for item entries.
  * Intercepts negative integers to maintain ledger consistency.
  * Captures `ValueError` exceptions to safeguard against non-numeric string inputs.
* **Real-Time Synchronized State Ledger:** Keeps a global runtime counter (`total_spent`) that instantly synchronizes and updates whenever an expense item is added, appended, or purged.
* **Conditional Data Purging (CRUD Delete):** Features a safe item-removal operation that calculates the specific item's value, deducts it from the running total, and pops the record entirely from memory.
* **Graceful Exit with Audit Summary:** Displays an immutable terminal verification overview showcasing final asset stats before breaking execution loops.

---

## 🏗️ Technical Architecture & Workflow

The ledger engine coordinates state across nested object entities:

### 📊 Financial Row Schema

{
  "item_lowercase_key": {
    "display_name": "Original User Casing String",
    "price": "Aggregated Integer Sum"
  }
}

### 🔁 Process Sequence Diagram
[User Action Input]
        │
        ├───> Option 1: [Add/Merge] ──> Validates Data ──> Lowercases Key ──> Updates Price & Global Total
        ├───> Option 2: [View Summary] ──> Reads Hash Entries ──> Iterates & Prints Key-Values
        ├───> Option 3: [Delete Record] ──> Finds Target Key ──> Subtracts Cost ──> Safe-Deletes Object
        └───> Option 4: [Shutdown] ──> Calculates Final Audit Summary ──> Terminals

---
### 🛠️ Tech Stack & Prerequisites
* **Environment:** Python 3.8 or higher
* **Core Libraries:** Uses native Python built-in modules (Zero external installations required)

---
### 🔮 Upcoming Updates & Production Roadmap
We are consistently scaling the code patterns to match corporate enterprise architecture layouts:

* **File System Persistence:** Implementing file operations (open/write) to write state arrays permanently onto a local JSON or flat .txt sheet so records stay saved between app reboots.
* **Visual Graph Dashboarding:** Integrating data parsing charts using standard plotting tools to map financial categories into custom terminal graphs.
* **Full CRUD Migration to SQL Server:** Porting the core in-memory state tracking to a dedicated relational schema via structured stored procedures or Entity Framework logic.

