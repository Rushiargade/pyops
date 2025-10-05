endpoints = ["/health", "/api/products", "/api/cart"]   # list with 3 strings
print("All endpoints:", endpoints)
print("First endpoint:", endpoints[0])   # index starts at 0
print("Last endpoint:", endpoints[-1])   # negative index: from the end

endpoints[1] = "/api/items"      # change item at position 1
print("After change:", endpoints)

endpoints.append("/api/checkout")  # add to the end
print("After append:", endpoints)

print("Total endpoints:", len(endpoints))

for i in range(len(endpoints)):
    print("Endpoint #", i, "is", endpoints[i])