# დავალება 1 — დადებითი და უარყოფითი რიცხვი
# შექმენით ცვლადი number და მიანიჭეთ მას ნებისმიერი რიცხვითი მნიშვნელობა.

# პროგრამამ უნდა განსაზღვროს:
# თუ რიცხვი დადებითია, დაბეჭდოს Positive.
# თუ რიცხვი უარყოფითია, დაბეჭდოს Negative.
# თუ რიცხვი ნულის ტოლია, დაბეჭდოს Zero.
# დავალება 2 — ასაკის შემოწმება
# შექმენით ცვლადი age და მიანიჭეთ ასაკი.
# თუ ასაკი 18 ან მეტია, დაბეჭდეთ Adult.
# სხვა შემთხვევაში დაბეჭდეთ Minor.
# დავალება 3 — ქულების სისტემა
# შექმენით ცვლადი grade და მიანიჭეთ ქულა 0-დან 100-მდე.

# პროგრამამ უნდა განსაზღვროს შეფასება:
# 90-100 — A
# 80-89 — B
# 70-79 — C
# 60-69 — D
# 0-59 — F
# გაითვალისწინეთ არასწორი ქულაც.

num = 20

if num >= 15:
   print("positive")
elif num >= 30:
   print("negative")
elif num >= 0:
   print("zero")

age = 11
if age >= 18:
   print("you are adult")
else:
   print("you are minor")

grade = 70

if grade = 90-100:
   print("A")
elif grade = 80-89:
   print("B")
elif grade = 70-79:
   print("C")
elif grade = 60-69:
   print("D")
elif grade = 0-59:
   print("F")

# 1. პროგრამამ უნდა დაბეჭდოს შესაბამისი კვირის დღე:
# 1 — Monday
# 2 — Tuesday
# 3 — Wednesday
# 4 — Thursday
# 5 — Friday
# 6 — Saturday
# 7 — Sunday
# თუ შეყვანილი რიცხვი 1-ზე ნაკლები ან 7-ზე მეტია, დაბეჭდოს Invalid day.

# 2. მომხმარებელმა შეიყვანოს პროდუქტის საწყისი ფასი.

# პროგრამამ უნდა განსაზღვროს ფასდაკლება:
# თუ ფასი 500 ლარზე მეტია, ფასდაკლება არის 20%.
# თუ ფასი 200-დან 500 ლარამდეა, ფასდაკლება არის 10%.
# თუ ფასი 200 ლარზე ნაკლებია, ფასდაკლება არ მოქმედებს.

# 3. მომხმარებელმა შეიყვანოს მთელი რიცხვი.

# პროგრამამ უნდა განსაზღვროს:
# თუ რიცხვი ლუწია — Even.
# თუ რიცხვი კენტია — Odd.
# გამოიყენეთ % ოპერატორი.

day = int(input("enter day number:" ))

if day = 
   print("Monday")
elif day  = 
   print("Tuesday")
elif day =
   print("Wednesday")
elif day = 
   print("Thursday")
elif day = 
   print("Friday")
elif day = 
   print("Saturday")
elif day = 
   print("Sunday")
else:
   print("invalid day")

price = int(input("enter your price: "))

if price > 500:
   print(20%)
elif 200-500 > price:
   print(10%)
elif 200 < price:
   print("invalid fasdakleba")

num = int(inout("enter yor num: "))

if num % 2 == 0:
   print("Even")
else: 
   print("Odd")