import math

def calculate_circumference(radius):
    """
    Calculates and returns the circumference of a circle given its radius.
    """
    # Formula: 2 * pi * r
    circumference = 2 * math.pi * radius
    return circumference

# --- Example Usage ---
if __name__ == "__main__":
    try:
        # Prompt user for the radius input
        user_input = input("Enter the radius of the circle: ")
        radius = float(user_input)
        
        if radius < 0:
            print("Radius cannot be negative.")
        else:
            # Call the function and store the result
            result = calculate_circumference(radius)
            
            # Print the formatted result rounded to 2 decimal places
            print(f"The circumference of the circle is: {result:.2f}")
            
    except ValueError:
        print("Please enter a valid numerical value.")