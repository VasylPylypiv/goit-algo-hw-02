from queue import Queue

queue = Queue()

def generate_request():
    # Creating new request
    new_request = 'New request'

    # Adding request to the queue
    queue.put(new_request)

def process_request():
    # Checking if queue is not empty
    if not queue.empty():
        # Processing the request
        request = queue.get()
        print(f'Processing request: {request}')
    else:
        print('The queue is empty.')


if __name__ == '__main__':
    while True:
        user_input = input('Enter "exit" to quit or press Enter to continue: ')
        if user_input.lower() == 'exit':
            break
        generate_request()
        process_request()