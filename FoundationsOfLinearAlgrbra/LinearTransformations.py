import numpy as np

#define our coffee drink vectors
flat_white = np.array([2,150,0])
caramel_latte = np.array([1,200,3])
espresso = np.array([1,0,0])

#vector addition: adding extra shot of the flat white
stronger_flat_white = flat_white + espresso
print("Stronger flat white: ", stronger_flat_white)

#scalar multiplication: a "double" version of the caramel latte
double_latte = 2*caramel_latte
print("double caramel latte: ", double_latte)

#stacking drinks as rows gives us a data mtrix
menu_matrix = np.array([flat_white, caramel_latte, espresso])
print("\nMenu as matrix (Each row is one drink):")
print(menu_matrix)

print("Shape: ", menu_matrix.shape) # dimensions