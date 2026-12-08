def selection_sort(array):
	l = len(array)

	for i in range(l):
		cur_min_idx = i
		for j in range (i + 1, l):
			if array[j] < array[cur_min_idx]:
				cur_min_idx = j
		
		array[i], array[cur_min_idx] = array[cur_min_idx], array[i]
		
	return array

array_int = [-9, 5, 3, 0, -15, 27, 36]
array_char = ['z', 'y', 'w', 'u', 'a', 'o', 'b', 'c']

sorted_array_int = selection_sort(array_int)
print(sorted_array_int)
print(sorted_array_int == sorted(array_int))
print()

sorted_array_char = selection_sort(array_char)
print(sorted_array_char)
print(sorted_array_char == sorted(array_char))
print()

