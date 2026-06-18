def salesreport():
    try:
        with open ("Cashier/sales.txt","r") as sales_file:
            print("==================================================")
            print("================= SALES REPORT ===================")
            for line in sales_file:
                print(line.strip())
            print("================== THANK YOU =====================")
            print("==================================================\n")
    except FileNotFoundError:
        print("Error: Sales.Txt Not Found")

