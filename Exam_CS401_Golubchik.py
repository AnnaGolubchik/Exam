temps =[
    {"date": 27.10,"morning": -1,"day": 2,"evening":1,"status":"хмарно"}
    {"date": 28.10,"morning": 0,"day": 0,"evening":-2 ,"status":"хмарно"}
    {"date": 29.10,"morning": -1,"day": 0,"evening":1,"status":"хмарно"}
    {"date": 30.10,"morning": 0,"day": 1,"evening":0,"status":"хмарно"}
    {"date": 31.10,"morning": 0,"day": 4,"evening":4,"status":"хмарно"}
    {"date": 01.11,"morning": 6,"day": 7,"evening":6,"status":"хмарно"}
    {"date": 02.11,"morning": 6,"day": 5,"evening":5,"status":"хмарно"}
    {"date": 03.11,"morning": 3,"day": 4,"evening":5,"status":"похмуро"}
    {"date": 04.11,"morning": 2,"day": 3,"evening":3,"status":"похмуро"}
    {"date": 05.11,"morning": 2,"day": 3,"evening":6,"status":"хмарно"}
]
for day in temps:
    averange_temp = ((day["morning"]+ day["evening"]+ day["day"]) /3)
    print(averange_temp)

print("Прогноз погоди у період з 27.10 по 05.11 для Рейк'явік")
print("Дата/Статус/Середня температура")










