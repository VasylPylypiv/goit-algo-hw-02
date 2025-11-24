from collections import deque

def is_palindrome(s: str) -> bool:
    """
    Check if a given string is a palindrome using a stack and queue.

    This function implements a stack and a queue to determine if the input string is a palindrome.
    It considers all characters, including spaces and punctuation, and ignores case.

    Args:
    s (str): The input string to check.

    Returns:
    bool: True if the string is a palindrome, False otherwise.

    Example:
    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    >>> is_palindrome("race a car")
    False
    >>> is_palindrome("")
    True
    """
    # Convert to lowercase and remove non-alphanumeric characters
    s = ''.join(c.lower() for c in s if c.isalnum())
    
    stack = deque()
    queue = deque(s)
    
    # Push characters onto the stack and enqueue onto the queue
    for char in s:
        stack.append(char)
    
    # Compare characters from stack and queue
    while stack and queue:
        if stack.pop() != queue.popleft():
            return False
    
    # If we've made it through the loop, it's a palindrome
    return True

print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("race a car"))
print(is_palindrome(""))