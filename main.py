#[1.split list into even and odd number]
def is_odd_or_even():
    num = [10, 501, 22, 37, 100, 999, 87, 351]
    even = []
    odd = []
    for i in num:
        if i % 2 == 0:
            even.append(i)
        else:
            odd.append(i)
    print("even number is :", even)
    print("odd number is :", odd)


#[2.find prime number in the list]
def find_prime_numbers():
    num = [10, 501, 22, 37, 100, 999, 87, 351]

    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    prime_num = [n for n in num if is_prime(n)]
    print("Prime number is :", prime_num)
    print("Total prime number is :", len(prime_num))


# [3.Find out how many happy number in the given list]
def find_happy_numbers():
    number = [10, 501, 22, 37, 100, 999, 87, 351]

    def is_happy(num):
        s = set()
        while num != 1 and num not in s:
            s.add(num)
            num = sum(int(digit) ** 2 for digit in str(num))
        return num == 1

    happy_number = []
    for i in number:
        if is_happy(i):
            happy_number.append(i)
    print("Happy number in the list is :", happy_number)
    print("Total happy number is :", len(happy_number))


#[4.Find the sum of thr first and last digit of an integer]
def sum_first_last():
    num = int(input("Enter number you want to check: "))
    num_str = str(num)
    first_num = int(num_str[0])
    last_num = int(num_str[-1])
    total = first_num + last_num
    print("sum of first and last number : ", total)


#[5.All ways to make Rs.10 using coins]
def coins_10():
    target = 10
    ways = 0
    for one in range(0, 11):
        for two in range(0, 6):
            for five in range(0, 3):
                for ten in range(0, 2):
                    if one*1 + two*2 + five*5 + ten*10 == target:
                        print(f"1x{one}, 2x{two}, 5x{five}, 10x{ten}")
                        ways += 1
    print("Total ways to make Rs,10 :", ways)


#[6.Find duplicates in three list]
def list_3_duplicates():
    list1 = [1, 2, 3, 4]
    list2 = [3, 4, 5, 6]
    list3 = [4, 5, 6, 7]
    duplicate = list(set(list1) & set(list2) & set(list3))
    print("Duplicates in all three lists:", duplicate)


#[7.Find the non-repeating element]
def non_repeating():
    nums = [10, 22, 10, 37, 22, 87, 351, 87]
    for n in nums:
        if nums.count(n) == 1:
            print("First non repeating element is :", n)
            break


#[8.Find the minimum element]
def find_min():
    arr = [50, 60, 70, 80, 10, 20, 30, 40]
    low = 0
    high = len(arr) - 1
    while low < high:
        mid = (low + high) // 2
        if arr[mid] > arr[high]:
            low = mid + 1
        else:
            high = mid
    print("Minimum element is:", arr[low])


#[9.Find the triplet in the list]
def find_triplet():
    arr = [10, 20, 30, 9]
    target = 59
    n = len(arr)
    found = False
    for a in range(n - 2):
        for b in range(a + 1, n - 1):
            for c in range(b + 1, n):
                total = arr[a] + arr[b] + arr[c]
                if total == target:
                    print(f"Triplet is: ({arr[a]}, {arr[b]}, {arr[c]}) and their sum is {total}")
                    found = True
    if not found:
        print("No triplet found with the given sum.")


#[10.Find if there is a sub-list with sum equal to Zero]
def sublist_sum_zero():
    arr = [4, 2, -3, 1, 6]
    sum_set = set()
    curr_sum = 0
    for num in arr:
        curr_sum += num
        if curr_sum == 0 or curr_sum in sum_set:
            print("Yes, there is a sub-list with sum equal to 0.")
            return
        sum_set.add(curr_sum)
    print("No, there is no sub-list with sum equal to 0.")


# MAIN FUNCTION WITH CHOICE
def main():
    while True:
        print("\n--- GUVI TASK MENU ---")
        print("1. Split list into even & odd numbers")
        print("2. Find prime numbers")
        print("3. Find happy numbers")
        print("4. Sum of first and last digit")
        print("5. Ways to make Rs.10 using coins")
        print("6. Find duplicates in three lists")
        print("7. Find non-repeating element")
        print("8. Find minimum element")
        print("9. Find triplet with given sum")
        print("10. Check if sublist sum equals 0")
        print("0. Exit")

        choice = input("\nEnter your choice (0–10): ")

        if choice == '1':
            is_odd_or_even()
        elif choice == '2':
            find_prime_numbers()
        elif choice == '3':
            find_happy_numbers()
        elif choice == '4':
            sum_first_last()
        elif choice == '5':
            coins_10()
        elif choice == '6':
            list_3_duplicates()
        elif choice == '7':
            non_repeating()
        elif choice == '8':
            find_min()
        elif choice == '9':
            find_triplet()
        elif choice == '10':
            sublist_sum_zero()
        elif choice == '0':
            print("-------Exiting program. Goodbye!:)------- ")
            break
        else:
            print("Invalid choice! Please enter a number between 0 and 10.")


# Run program
if __name__ == "__main__":
    main()
