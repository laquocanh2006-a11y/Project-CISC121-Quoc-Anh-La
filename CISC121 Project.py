import gradio as gr

max_step = 6 # number of steps show to the user

def binary_search(target, list):
    # Step 1: Validating user inputs
    try:
        list = sorted([int(x.strip()) for x in list.split(",")])
        # Delete all the space, taking all the strings between the comma and turn all of them into int then sorted the list
    except (TypeError, ValueError):
        return print_error_message("Invalid list!")
    if len(list) > 12:
        # Check if the length of the list is over 12 elements or not
        return print_error_message("More than 12 elements!")
    if not list:
        return print_error_message("Empty list!")
    try:
        int(target)
        # Turn the target into int and check if the user is putting an integers in target box or not
    except (TypeError, ValueError):
        return print_error_message("Invalid target!")

    # Step 2: Running binary search

    steps = []
    ranges = []
    low, high = 0, len(list) - 1
    found = False
    # Recording initial range
    ranges.append(f"Initial range: low={low}, high={high} -> {list[low:high+1]}")
    while low< high:
        mid = (low + high) // 2
        steps.append(f"Check index {mid} (middle number) -> value: {list[mid]}")
        if list[mid] == target:
            steps.append(f"Found {target} at {mid}")
            # Show remaining range to the user
            ranges.append(f"Remaining range [low={mid}, high={mid}] → [{list[mid]}]")
            found = True
            break
        elif list[mid] < target:
            low = mid + 1
            ranges.append(f"Move right -> new range: low={low}, high ={high} -> {list[low:high+1] if low <= high else []}")
        else:
            high = mid - 1
            ranges.append(f"Move left -> new range: low={low}, high={high} -> {list[low:high+1] if low <= high else []}")
    if not found:
        steps.append(f"{target} was not found")
    # If we do not need to use all the boxes, the rest boxes gonna be filled with ""
    while len(steps) < max_step:
        steps.append("")
    while len(ranges) < max_step:
        ranges.append("")

    final_message = f"{target} was found" if found else f"{target} was not found"
    list_display = list

    return list_display, *steps[:max_step], *ranges[:max_step], final_message
    # Return: list_display: the list after sorted
    # *step[:max_step]: all the step messages
    # *ranges[:max_step]: all the range messages
    # final_message: the final message to tell the user if the target was found or not


def print_error_message(message): # The error message, this will fill all the boxes with "" and return a message to let the user know their problems
    return (message,
            *["" for i in range(max_step)],
            *["" for i in range(max_step)],
            "")

# UI

with gr.Blocks(title="Binary search") as demo:
    gr.Markdown(
    "Step 1: Enter an integer (maximum of 12 elements) list each element is separated by a comma")
    gr.Markdown(
    "Step 2: Enter a target number and click run"
    )
# Create: a textbox which can interact with user so user can put in the list
# a box which just can fill with number
# a button to run the binary search
    with gr.Row():
        user_list = gr.Textbox(label="Enter list items", interactive=True)
        user_target = gr.Number(label="Enter a number to search", value=1, precision=0)
        run_search = gr.Button("Run Binary Search")
# display the list after sorted
    list_box = gr.Textbox(label="Sorted List", lines=2, interactive=False)
# Display all the search steps, each step in one line and all cannot be interacted
    gr.Markdown("Search Steps")
    step_boxes = [gr.Textbox(label=f"Step {i + 1}", lines=1, interactive=False) for i in range(max_step)]
# Display all the ranges after search, each range in one line and all cannot be interacted
    gr.Markdown("Remaining Range After Each Step")
    range_boxes = [gr.Textbox(label=f"Range {i + 1}", lines=1, interactive=False) for i in range(max_step)]

# Final result
    result_box = gr.Textbox(label="Final Result", lines=1, interactive=False)

# Wire up event
    run_search.click(
        fn = binary_search,
        inputs = [user_target, user_list],
        outputs = [list_box, *step_boxes, *range_boxes, result_box],
    )

    demo.launch()
