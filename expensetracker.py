def expense_tracker_system():
    total_spent = 0
    expenses_dict = {}  

    print("=========================================")
    print("      DECODELABS: EXPENSE TRACKER        ")
    print("=========================================")

    while True:
        
        print("\n--- MAIN MENU ---")
        print("1. Add Expenses")
        print("2. View Expenses")
        print("3. Delete Any Expense")
        print("4. Quit System")
        
        choice = input("Please select an option (1-4): ").strip()

        
        if choice == '1':
            print("\n[ADD EXPENSE MODE]")
            item_name = input("Enter item name: ").strip()
            
            if not item_name:
                print("Invalid Data: Item name cannot be empty.")
                continue

            
            try:
                price_input = input(f"Enter price for '{item_name}': ")
                expense = int(price_input)  
                
                if expense < 0:
                    print("Invalid Data: Expense cannot be negative.")
                    continue
                
                item_key = item_name.lower()
                
                if item_key in expenses_dict:
                    
                    expenses_dict[item_key]['price'] = expenses_dict[item_key]['price'] + expense
                    
                else:
                    expenses_dict[item_key] = {'display_name': item_name, 'price': expense}
                
                
                total_spent = total_spent + expense
                print(f"Success: Added {item_name} -> {expense}")

            except ValueError:
                # Error message from PDF Page 9
                print("Invalid Data")

        
        elif choice == '2':
            print("\n=========================================")
            print("             EXPENSE SUMMARY             ")
            print("=========================================")
            if expenses_dict:
                for item_key, data in expenses_dict.items():
                    print(f"- {data['display_name']}: {data['price']}")
                print("-----------------------------------------")
                print(f"TOTAL SPENT: {total_spent}")
            else:
                print("No expenses recorded yet.")
            print("=========================================")

        
        elif choice == '3':
            print("\n[DELETE EXPENSE MODE]")
            if not expenses_dict:
                print("No expenses available to delete.")
                continue
                
            delete_name = input("Enter the name of the item to delete: ").strip()
            delete_key = delete_name.lower()  
            
            if delete_key in expenses_dict:
                
                removed_price = expenses_dict[delete_key]['price']
                total_spent = total_spent - removed_price
                
                
                actual_name = expenses_dict[delete_key]['display_name']
                del expenses_dict[delete_key]
                
                print(f"Success: '{actual_name}' has been deleted.")
            else:
                print(f"Invalid Data: '{delete_name}' not found in expenses.")

        
        elif choice == '4':
            print("\nExiting system...")
            print("Final Verification Summary:")
            print(f"Final Total Spent: {total_spent}")
            print("Thank you for using Zabdy Expense Tracker. Goodbye!\n")
            break  

        else:
            print("Invalid Choice! Please enter a number between 1 and 4.")

if __name__ == "__main__":
    expense_tracker_system()