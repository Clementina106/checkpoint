def roman_figures(number):
  figures = {
    1000: "M",
    900: "CM",
    800: "DCCC",
    700: "DCC",
    600: "DC",
    500: "D",
    400: "CD",
    300: "CCC",
    200: "CC",
    100: "C",
    90: "XC",
    80: "LXXX",
    70: "LXX",
    60: "LX",
    50: "L",
    40: "XL",
    30: "XXX",
    20: "XX",
    10: "X",
    5: "V",
    4: "IV",
    3: "III",
    2: "II",
    1: "I",
  }
  roman = ""
  for key, value in figures.items():
    while number >= key:
      roman += value
      number -= key
  return roman
print(roman_figures(3500))
  