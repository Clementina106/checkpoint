def leap_year_checker():
  year = int(input("Enter year: "))
  if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"{year} is a leap year")
  else:
    print(f"{year} is not a leap year")

  leap_year = []
  

  while len(leap_year) < 3:
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
      leap_year.append(year)
    year += 1
  print(leap_year)
leap_year_checker()