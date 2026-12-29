tasks = [] 

while True:
    print('=== DO ===')
    print('1. add task ')
    print('2. delete task ')
    print('3. show all tasks ')
    print('4. exit ')
    print('5. test ')
    choice = input('\nChoose option: ')
    
    if choice == '5':
        for i in range(5):
            tasks.append(i+1)
    
    if choice == '4':
        break

    if choice == '1':
        print('=== ADD ===')
        task = input('input task: ')
        if task != '':
            tasks.append(task)
            print(f'\ntask \"{task}\" added!')
        else:
            print('\nnope')
        input('\nEnter to return')

    if choice == '3':
        print('=== TASKS ===')
        for i in range(len(tasks)):
            print(f'{i+1}.', tasks[i])
        input('\nEnter to return')

    if choice == '2':
        print('=== DELETE ===')
        if not tasks:
            print('\nNo tasks!')
            input('\nEnter to return')
        else:
            print('=== TASKS ===')
            for i in range(len(tasks)):
                print(f'{i+1}.', tasks[i])
            while True:
                try:
                    number = int(input('\ndelete: '))
                except ValueError:
                    print('\nnope')
                    input('\nEnter to return')
                    continue
                else:
                    if number > len(tasks) or number <= 0:
                        print('\nnope')
                        input('\nEnter to return')
                        continue
                    else:
                        print(f'\ndeleted \'{tasks[number - 1]}\'')
                        tasks.pop(number - 1)
                        input('\nEnter to return')
                        break

        
