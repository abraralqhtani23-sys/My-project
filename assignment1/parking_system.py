vehicles=0
revenue=0
# Function that returns the parking fee
def calculate_fee(hours,rate):
  return hours*rate
# Repeat for every car until the user stops
while True:
  # Get a valid plate number and parking time
  plate=input('Enter plate number: ')
  plate=plate.strip()
  plate=plate.upper()
  while len(plate)==0:
     print('Error! the plate cannot be empty')
     plate=input('Enter plate number: ')
     plate=plate.strip()
     plate=plate.upper()
  hours=0
  while hours<=0:
    try:
      hours=int(input('Enter the hours: '))
      if hours <=0:
        print('Error! hours must be greater than zero')
    except:
      print('Error! enter a whole number')
  # Choose the price per hour based on the parking time
  if hours<=3:
    rate=5
  elif hours<=6:
    rate=4
  else:
    rate=3.5
  Total_fee=calculate_fee(hours,rate)
  vehicles=vehicles+1
  revenue=revenue+Total_fee
  print('Plate Number:', plate)
  print('Parking Hours:', hours)
  print('Hourly Rate:', rate,'SAR')
  print('Parking Fee:',Total_fee,'SAR')
  # Ask if the user wants to add another car
  user_answer=None
  while user_answer is None:
    user_answer=input('Continue? (yes/no): ')
    user_answer=user_answer.strip()
    user_answer=user_answer.lower()
    if user_answer!='yes':
      if user_answer!='no':
        print('Error! please enter yes or no')
        user_answer=None
  if user_answer=='no':
    break
  print('----')
# Show the results of the day
print('----- Daily Summary -----')
print('Total vehichles:',vehicles)
print('Total revenue:',revenue,'SAR')
