import json
from pathlib import Path

# Этот мини проект я делал без задания курса который проходил. Тут я писал код для того что бы тренироваться собирать информацию, записывать её в JSON и открывать файлы JSON.

is_on = True
json_file = Path(__file__).with_name("test_cases.json")


def read_from_json():
    try:
        with open (json_file, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("File is corrupted")
        return []

def add_test():
    id_tc = int(input("Enter the id of the testCase"))
    name = input("Enter header for the test case:")
    test_type = input("What type is it?: API / MANUAL")
    expected_result = input("Expected Result: ")



    test_case = {
        "ID": id_tc,
        "Name": name,
        "Test Type" : test_type ,
        "Expected Result" : expected_result
    }
    print("Test Case has been added.")
    print(test_case)
    all_tests.append(test_case)
    write_to_json(all_tests)


def write_to_json(test_cases_list):
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(test_cases_list, f, ensure_ascii=False, indent=4)

all_tests = read_from_json()

def show_tests():
    tests = read_from_json()
    if not tests:
        print("No tests were found")

    for i, test in enumerate (tests, 1):
        print(f'\n==== TEST #{i}====')
        print(f"Test Case ID: {test['ID']}")
        print(f"Name: {test['Name']}")
        print(f"Test Type: {test['Test Type']}")
        print(f"Expected Result: {test['Expected Result']}")
        print('=====================')


while is_on:
    print("Welcome to the Wild Testing program!")
    # user_name = input("Please enter your name: ")
    #
    # if user_name == "QUIT":
    #     is_on = False
    work_type = input("What are we going to do? ADD/SHOW/QUIT: ").upper()
    if work_type == "ADD":
        add_test()
    elif work_type == "SHOW":
        show_tests()
    elif work_type == "QUIT":
        is_on = False
    else:
        print("Incorrect command!\nPrint Again")




