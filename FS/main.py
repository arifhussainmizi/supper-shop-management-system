
from add import add_product
from delete import delete_product
from department import show_catagory
from report import generate_report 
from search import search_product
from show import display_products
from update import update_price

# MAIN FUNCTION: Menu-driven program new commit
def main():
    while True:
        print("\n" + "=" * 35)
        print("   FOOD MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add Product")
        print("2. Search Product")
        print("3. Update Price")
        print("4. Delete Product")
        print("5. Display All Product")
        print("6. Show Catagory")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            search_product()
        elif choice == "3":
            update_price()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            display_products()
        elif choice == "6":
            show_catagory()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()
