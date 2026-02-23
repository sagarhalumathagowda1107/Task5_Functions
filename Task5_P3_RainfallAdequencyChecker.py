def rainfallAdequencyChecker(rainFall_data,required_value):

    total_rainFal_value = 0
    for data in rainFall_data:
        total_rainFal_value +=data
    
    average = total_rainFal_value//len(rainFall_data)

    if average >= required_value:
        status = "Adequate Rainfall"
    else:
        status = "Inadequate Rainfall"

    print(f"Average Rainfall: {average}")
    print(f"Rainfall status: {status}")




rainFall_data = [70, 70, 68, 79, 73]
required_value = 72

rainfallAdequencyChecker(rainFall_data,required_value)



