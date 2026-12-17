students ={
    "id" : 1,
    "name": "Sok",
    "age": 20,
    "gender": "MAle",
    "score": 78.90,
    "status": True
}

#How to access value of dictionary
print(students['id'])
print(students['name'])
print(students['age'])
print(students['gender'])
print(students['score'])
print(students['status'])



print(students)

#Add new Key-Value pair to dictionary
students['address']= "Phnom Penh"
print(students)


#update Value Of Dictionary
students['name']= "Panha"
print(students)

# Loop through Dictionary
for key in students:
    print(f"{key} : {students[key]}")


print("------------------------")

for key, value in students.items():
    print(f"{key} : {value}")

print("-------------------------")

for value in students.values():
    print(value)
print("-------------------------")

for key in students.keys():
    print(key)

print("-------------------------")

employee = {
    "id" : 1,
    "name" : "Sok",
    "age" : 20,
    "address": {
        "Street" : "123 Main Str",
        "City": "Phnom penh",
        "Country": "Cambodia"
    }
}

for key, value in employee.items():
    if key == "address":
        for k, v in value.items():
            print(f"{k} : {v}")
    else:
        print(f"{key} : {value}")
print("---------------------")

#Dictionary in list

doctors =[
  {
    "id": 1,
    "name": "Dr. Sok",
    "age": 35,
    "specialization": "Cardiologist",
    "address": {
      "Street": "123 Main Street",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 2,
    "name": "Dr. Dara",
    "age": 40,
    "specialization": "Dentist",
    "address": {
      "Street": "45 Norodom Boulevard",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 3,
    "name": "Dr. Lina",
    "age": 32,
    "specialization": "Pediatrician",
    "address": {
      "Street": "78 Monivong Boulevard",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 4,
    "name": "Dr. Vanna",
    "age": 45,
    "specialization": "Neurologist",
    "address": {
      "Street": "12 Street 271",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 5,
    "name": "Dr. Srey",
    "age": 38,
    "specialization": "Dermatologist",
    "address": {
      "Street": "90 Street 310",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 6,
    "name": "Dr. Pisey",
    "age": 36,
    "specialization": "Gynecologist",
    "address": {
      "Street": "56 Russian Boulevard",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 7,
    "name": "Dr. Rith",
    "age": 42,
    "specialization": "Orthopedic Surgeon",
    "address": {
      "Street": "34 Street 2004",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 8,
    "name": "Dr. Mony",
    "age": 30,
    "specialization": "Ophthalmologist",
    "address": {
      "Street": "67 Street 1986",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 9,
    "name": "Dr. Chan",
    "age": 50,
    "specialization": "Oncologist",
    "address": {
      "Street": "21 Street 566",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  },
  {
    "id": 10,
    "name": "Dr. Kiri",
    "age": 37,
    "specialization": "General Practitioner",
    "address": {
      "Street": "88 Street 63",
      "City": "Phnom Penh",
      "Country": "Cambodia"
    }
  } 
]
for doctor in doctors:
    for key, value in doctor.items():
        print(f"{key} : {value}")
    print("*****-------------*****-------------*****")