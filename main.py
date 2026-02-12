from pyscript import display, document

def verify_account(username, password):
    """
    Verifies all required conditions for account creation.
    Returns tuple: (is_valid, error_message)
    """
    # Check username length (at least 7 characters)
    if len(username) < 7:
        return False, "Username must contain at least 7 characters."
    
    # Check password length (at least 10 characters)
    if len(password) < 10:
        return False, "Password must be at least 10 characters long."
    
    # Check password contains at least one letter
    has_letter = any(char.isalpha() for char in password)
    if not has_letter:
        return False, "Password must contain at least one letter."
    
    # Check password contains at least one number
    has_number = any(char.isdigit() for char in password)
    if not has_number:
        return False, "Password must contain at least one number."
    
    # All conditions met
    return True, "Account created successfully!"

def create_account(event):
    """
    Event handler for the create account button
    """
    # Get input values
    username = document.querySelector("#username").value
    password = document.querySelector("#password").value
    message_div = document.querySelector("#message")
    
    # Verify account credentials
    is_valid, message = verify_account(username, password)
    
    # Display result
    message_div.innerText = message
    if is_valid:
        message_div.className = "success"
    else:
        message_div.className = "error"

# Attach event listener to the button
btn = document.querySelector("#createBtn")
btn.onclick = create_account