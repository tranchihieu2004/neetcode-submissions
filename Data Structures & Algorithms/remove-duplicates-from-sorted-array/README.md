## Remove Duplicates from Sorted Array

**Độ khó:** Easy

---

You are given an integer array `nums` sorted in **non-decreasing order**. Let `k` be the number of distinct elements in `nums`.



Your task is to:





	- Modify `nums` **in-place** so that its first `k` elements contain each distinct value exactly once, in sorted order.

	- Return `k`.




Only the first `k` elements of `nums` are checked. The remaining elements can have any value, and you do not need to change the length of the array.



**Custom Judge:**



The judge will test your solution with the following code:



```

int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i Example 1:**



```

**Input:** nums = [1,1,2]
**Output:** 2, nums = [1,2,_]
**Explanation:** Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).

```


Example 2:**



```

**Input:** nums = [0,0,1,1,1,2,2,3,3,4]
**Output:** 5, nums = [0,1,2,3,4,_,_,_,_,_]
**Explanation:** Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).

```


 


**Constraints:**





	- `1 4`

	- `-100 <= nums[i] <= 100`

	- `nums` is sorted in **non-decreasing** order.

---
## Gợi ý (Hints)

<details>
<summary><b>Gợi ý 1</b></summary>

In this problem, the key point to focus on is the input array being sorted. As far as duplicate elements are concerned, what is their positioning in the array when the given array is sorted? Look at the image below for the answer. If we know the position of one of the elements, do we also know the positioning of all the duplicate elements?

</details>

<details>
<summary><b>Gợi ý 2</b></summary>

We need to modify the array in-place and the size of the final array would potentially be smaller than the size of the input array. So, we ought to use a two-pointer approach here. One, that would keep track of the current element in the original array and another one for just the unique elements.

</details>

<details>
<summary><b>Gợi ý 3</b></summary>

Essentially, once an element is encountered, you simply need to bypass its duplicates and move on to the next unique element.

</details>

