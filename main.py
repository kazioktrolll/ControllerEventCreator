if __name__ == '__main__':
    from controller import Controller
    from time import sleep


    controller = Controller(comport='COM5')
    while True:
        events = controller.tick()
        if events:
            for event in events:
                print(f'{event.object_name}: {event.new_value}', end='\t')
            print('\n')
