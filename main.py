if __name__ == '__main__':
    # Example use case:
    from controller import Controller

    controller = Controller(comport='COM5')
    while True:
        events = controller.tick()
        if events:
            for event in events:
                if event.subject in controller.jst_R.components:
                    continue
                print(f'{event.subject}: {event.new_value}', end='\t')
            print('\n')
