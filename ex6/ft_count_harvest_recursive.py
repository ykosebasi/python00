def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def counter(i):
        if i <= days:
            print("Day", i)
            counter(i + 1)

    counter(1)
    print("Harvest time!")
