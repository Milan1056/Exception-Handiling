valid = False

while not valid:
    try:
        bill = float(input("Enter the bill: "))
        discount = float(input("Enter discount percentage: "))
        people = int(input("Enter number of people: "))

        discount_amount = bill * (discount / 100)
        final_bill = bill - discount_amount
        each_person_pays = final_bill / people

    except ValueError:
        print("Please enter numbers only.")

    except ZeroDivisionError:
        print("People cannot be 0.")

    else:
        print("Final bill: £", round(final_bill, 2))
        print("Each person pays: £", round(each_person_pays, 2))
        valid = True

    finally:
        print("Attempt finished.")