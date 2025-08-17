if __name__ == '__main__':
    # Example use case:
    from controller import Controller

    controller = Controller(comport='COM5')
    while True:
        events = controller.tick()
        if events:
            for event in events:
                if event.object_name == 'jst_R':
                    continue
                print(f'{event.object_name}: {event.new_value}', end='\t')
            print('\n')
