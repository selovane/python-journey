
tasks = ['Read book', 'Do homework', 'Clean room', 'Go for a walk', 'Call parents']
while True:
    choice = int(input('''
Choose operation
1. Add task
2. Show tasks
3. Mark done
4. Quit
    
Operation: '''))

    if choice == 1:
        task = input('Enter the task: ')
        tasks.append(task)
        print('Task was added successfully!')

    elif choice == 2:
        if len(tasks) == 0:
            print('No tasks')
        else:
            for i, task in enumerate(tasks, start=1):
                print(f'{i}. {task}')

    elif choice == 3:
        while True:
            task_id = int(input('Enter task id to mark it done: '))
            if 0 < task_id <= len(tasks):
                tasks.pop(task_id - 1)
                print('Task was deleted successfully!')
                break
            else:
                print('Invalid task id')

    elif choice == 4:
        break

    else:
        print('Invalid option')

