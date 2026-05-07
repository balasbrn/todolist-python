#!/usr/bin/env python3
# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    todo.py                                            :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: bthirupa <bthirupa@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/05/07 10:51:00 by bthirupa          #+#    #+#              #
#    Updated: 2026/05/07 11:00:14 by bthirupa         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def	print_welcome():
	print()
	print("-------------------")
	print(" 📝 TODO LIST : PY ")
	print("-------------------")

def	print_menu():
	print()
	print("1.Add Task  2.Mark Done  3.Delete  4.Quit")
	print()

def is_choice_valid(choice):
	return choice == "1" or choice == "2" or choice == "3" or choice == "4"

def print_tasks(tasks):
	for index, task in enumerate(tasks,1):
		if task[1] == True:
			print(f"[{index}] • {task[0]} ✅ ")
		else:
			print(f"[{index}] • {task[0]}")

def is_number_valid(number):
	return number.isdigit()

def	main():
	tasks = []
	while True:
		print_welcome()
		print_tasks(tasks)
		print_menu()
		choice = input("Choose an option:  ")
		if is_choice_valid(choice):
			if choice == "1":
				task = input("Enter a task: ")
				tasks.append([task, False])
				print("Added new task!")
			if choice == "2":
				number = input("Enter ID to mark done: ")
				if (is_number_valid(number)):
					number = int(number)
					if number >= 1 and number <= len(tasks):
						tasks[number - 1][1] = True
						print("Task marked done")
					else:
						print("Invalid Task ID")
				else:
					print("Invalid Task ID")
			if choice == "3":
				number = input("Enter ID to delete: ")
				if is_number_valid(number):
					number = int(number)
					if number >=1 and number <=len(tasks):
						tasks.pop(number - 1)
						print("Task Deleted")
					else:
						print("Invalid Task ID")
			if choice == "4":
				print("Have a Nice Day!")
				break
		else:
			print("InValid Choice")
main()