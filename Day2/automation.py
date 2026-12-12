import openpyxl 

# load_workbook() is a function in the openpyxl library that is used to load an existing Excel workbook. It allows you to read and manipulate the contents of an Excel file in Python.
inventory_file = openpyxl.load_workbook('./inventory.xlsx')
product_list = inventory_file['Sheet1']
 
products_per_supplier = {}
total_inventory_value_per_supplier = {}
products_less_than_10 = {}
# print(product_list.max_row)

for product_row in range(2, product_list.max_row + 1):
    supplier_name = product_list.cell(product_row, 4).value
    inventory = product_list.cell(product_row, 2).value
    price = product_list.cell(product_row, 3).value
    product_number = product_list.cell(product_row, 1).value
    inventory_price = product_list.cell(product_row, 5)

    # calcuation for the number of products per supplier
    if supplier_name in products_per_supplier:
        # current_count = products_per_supplier[supplier_name]
        products_per_supplier[supplier_name] = products_per_supplier.get(supplier_name) + 1
    else:
        products_per_supplier[supplier_name] = 1

    # calculation for the total inventory value per supplier
    
    if supplier_name in total_inventory_value_per_supplier:
        total_inventory_value_per_supplier[supplier_name] = total_inventory_value_per_supplier.get(supplier_name) + (inventory * price)
    else:
        total_inventory_value_per_supplier[supplier_name] = inventory * price


    #  calculation of inventory less than 10
    if inventory < 10:
        products_less_than_10[product_number] = inventory
   
    # Add value for total inventory value per supplier in the excel sheet
    inventory_price.value = inventory * price

print(products_less_than_10)
print(products_per_supplier)
print(total_inventory_value_per_supplier)

inventory_file.save('./inventory_with_total_value.xlsx')