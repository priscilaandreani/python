number_to_convert = int(input("Por favor, entre com o número de segundos que deseja converter: "))

days = number_to_convert // 86400
hours = (number_to_convert % 86400) // 3600
minutes = (number_to_convert % 86400) % 3600 // 60
seconds = ((number_to_convert % 86400) % 3600) % 60 

print(days, "dias,", hours, "horas,", minutes, "minutos e", seconds, "segundos.")
 
