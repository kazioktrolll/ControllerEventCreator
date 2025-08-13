from controller import Controller


controller = Controller(comport='COM5')
while True:
    events = controller.tick()
    for event in events:
        print(event.kwargs.keys())
