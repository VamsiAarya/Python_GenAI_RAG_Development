# check if the kettle is boiled after 12 mins

is_kettle_boiled = False

for time in range (1, 15):
    print(f"Time: {time} mins, is the kettle boiled :{is_kettle_boiled}")
    if(time ==12):
        is_kettle_boiled = True
        print("Boiled...! and turning off the kettle")
        break



