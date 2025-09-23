# Strip

weather = input("What is the weather today (sunny, rainy): ").strip()

if weather == "sunny":
    print("The weather is normal today, there is no need to take an umbrella")
else:
    print("It is rainy today, please take an umbrella")
