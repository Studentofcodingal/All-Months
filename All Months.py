import calendar

print("=" * 130)
print("      YEAR CALENDAR PROJECT")
print("=" * 130)

year = int(input("Enter Year : "))

# Loop through all 12 months
for month in range(1, 13):
    print(calendar.month(year, month))
