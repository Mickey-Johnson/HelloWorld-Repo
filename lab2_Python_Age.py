human_age = float(input("Enter your age: "))
dog_age = human_age * 7.0
dog_years = int(dog_age)
fractional_year = dog_age - dog_years
leftover_days_total = fractional_year * 360
dog_months = int(leftover_days_total // 30)
dog_days = int(leftover_days_total % 30)
print("Your age in dog years is ", float(dog_years), "years", float(dog_months), "months", float(dog_days), "days")
cat_age = human_age / 9.0
cat_years = int(cat_age)
fractional_year = cat_age - cat_years
leftover_days_total = fractional_year * 360
cat_months = int(leftover_days_total // 30)
cat_days = int(leftover_days_total % 30)
print("Your age in cat years is ", float(cat_years), "years", float(cat_months), "months", float(cat_days), "days")
horse_age = 3 * (((human_age ** 2 - 47) / 7) + 12)
horse_years = int(horse_age)
fractional_year = horse_age - horse_years
leftover_days_total = fractional_year * 360
horse_months = int(leftover_days_total // 30)
horse_days = int(leftover_days_total % 30)
print("Your age in horse years is ", float(horse_years), "years", float(horse_months), "months", float(horse_days), "days")
