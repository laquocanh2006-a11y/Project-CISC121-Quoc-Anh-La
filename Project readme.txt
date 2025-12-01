# Algorithm Name: Binary search 

## I choose Binary Search because it is one of the most efficient and commonly used searching algorithms. Comparing with linear search, binary search time complexity is O(logn) while linear is O(n). This makes it faster than linear search although the data have to be sorted before searching.

### Problem Breakdown and Computational Thinking 
- Decomposition: 
 + Take user input for the list and the target  
 + Validate inputs, the list should be in right format, each element is an integer and separated by a comma and the list have maximum of 12 elements, target should be an integer
 + Apply binary search to the list
 + Return whether the item is found and at which index
 + Display the result in the app's interface 
 - Pattern Recognition: Using while loop to repeatedly comparing list[mid] with the target and adjusting the search range 
- Abstraction: User just need to input a list and the target number, the code can help in finding mid points, comparing mid points with target to find target position
- Algorithm Design: 
				Input(list, target)
					|
				 Sorting the list 
					|
		left, right = 0, len(list)-1, mid = (left + right)//2
					|
			If left > right => return -1 (not found)
					|
		- If list[mid] == target => return mid (found target at mid)
    - Elif list[mid] > target => return binary_search(list, target, mid +1, right)
    - Elif list[mid] < target => return binary_search(list, target, left, mid +1)
					|
			   Output: position of target

 + Step 1: Take user inputs and validate all inputs 
 + Step 2: Sorting the list before searching 
 + Step 3: Comparing the middle element of the list with the target 
 	   If list[mid] < target => keep searching for the target in the right half of the list 
	   If list[mid] > target => keep searching for the target in the left half of the list 
 	   If list[mid] == target => target found
 + Step 4: Return the position of the target in the list if target found and return not found otherwise 

### Hugging face link

https://huggingface.co/spaces/lqa0602/Binary_search_CISC121_Quoc_Anh_La/tree/main

##### Author and Acknonwledgment 
Author: Quoc Anh La

Student_ID: 20461855

Section: 001

Acknowledgment
I used ChatGPT to help me in validating user input for the list and in checking the code for me 

I used ChatGPT to explain for me some UI syntaxes from example code 
