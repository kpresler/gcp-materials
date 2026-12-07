# -*- coding: utf-8 -*-
"""
Created on Tue Jul 22 10:52:42 2025

@author: Kai
"""


# Recursion!

# Recursion gives us a powerful technique for solving problems, and does
# so in a way that we've not seen before.  Recursion involves
# defining a problem _in terms of itself_

# what this means is that to solve big, complicated, problems, we define
# the solution in terms of one or more smaller versions _of the same problem_

# unfortunately, recursion tends to get a pretty bad reputation in Intro CS
# courses.  Recursion involves thinking about problems in a way that many
# students find to be deeply unnatural, and is often used to solve problems
# that are solved easily using loops.  So, it often feels like you're being
# told to tie one hand behind your back and then solve an easy problem,
# but in a more complicated way

# Why, then, do we bother to learn a technique that seems useless?  Well,
# when you get to more advanced classes, there are many data structures
# that are inherently recursive, and thus recursive algorithms are by far
# the tidier solution

# I'm going to show you a couple of these "tie your hand behind your back"
# algorithms first so that we can see the _structure_ of a recursive solution,
# and then we'll see a problem where recursion is genuinely the 
# best approach.  You'll learn more of these problems if you take Data Structures
# or Algorithms.



# Let's use recursion to calculate factorials
# It's easy enough to recursively define the factorial function -- I don't
# need to "know" the answer to n! -- it's simple enough to express the operation
# in terms of itself, saying that n! == n * (n-1)!
# We also need to figure out a base case -- what is a version of the problem
# that is simple enough to solve _without_ using more complicated techniques?


def factorial(n):
    
        
    # all recursive algorithms must include a _base case_
    # this is a version of the problem that is "simple enough" to solve as-is
    # and where we don't need to make any further recursive calls to solve it
    # If you _don't_ have a base case, the recursion continues "forever"
    # (or, at least, until your program crashes)

    
    # in particular, 0! and 1! are both 1
    if n < 2:
        return 1
    
    else:
        # otherwise, we have a recursively-defined answer.  5! = 5 * 4!
        # so, we make the recursive call to figure out the part of the 
        # answer that we don't yet have, and then build our overall solution
        return n * factorial(n-1)
    
print("5!")
print(factorial(5))

print("3!")
print(factorial(3))

print("10!")
print(factorial(10))




# let's calculate Fibonacci numbers
# This is a place where recurion is a decent solution -- while we can readily
# solve the problem _just_ using loops, Fibonacci numbers are a recursively-defined 
# sequence, and thus leads itself naturally to an implementation like this

def fib(n):
    
    # the first two Fibonacci numbers are 1, so we define that as our base case
    if n == 0 or n == 1:
        return 1
    
    
    # next, we have the _recursive case_.  This is a version of the problem 
    # that is complicated, so we make one or more recursive calls on a smaller
    # version of the problem, and then reassemble their answers into a cohesive
    # solution to the original problem
    
    # all other Fibonacci numbers are the sum of the proceeding two
    return fib(n-1) + fib(n-2) 
    

for i in range(12):
    print(fib(i))


# let's trace out on the board what actually happens, in terms of the recursive
# calls, from something like this



# Enough looking at examples where we tie a hand behind our back.  Let's see
# an example where recursion makes for an _actually good_ solution

# Suppose I want to sort the list [6, 5, 12, 10, 9, 1]
# Python has a built-in function that'll do this, but I want to actually learn 
# how to do it.  We'll talk more next class about sorting, but we'll get a 
# sneak-peak of it now

# One promising algorithm is called merge-sort.  Let's see how to trace through it



def mergesort(nums):
    """recursive mergesort implementation"""
    
    # base case -- a list of 0 or 1 elements is already implicitly sorted
    if len(nums) < 2:
        return nums
    
    
    # otherwise, split the list in half, and merge-sort each half
    med = len(nums)//2
    
    
    # recursive call on the first half
    left = mergesort(nums[:med])
    
    # recursive call on the second half
    right = mergesort(nums[med:])
    
    # reassemble into the overall solution
    return merge(left, right)
    
    
    
def merge(left, right):
    """merges two sorted lists together into a complete, also sorted, list"""
        
    total_to_merge = len(left) + len(right)

    l_idx = 0
    r_idx = 0
    out = list()
      
    
    while len(out) < total_to_merge:
        if r_idx == len(right):
            out.append(left[l_idx])
            l_idx += 1
        elif l_idx == len(left):
            out.append(right[r_idx])
            r_idx += 1
        elif left[l_idx] < right[r_idx]:
            out.append(left[l_idx])
            l_idx += 1
        else:
            out.append(right[r_idx])
            r_idx += 1
    return out
    
    
from random import randrange
nums = [randrange(100) for _ in range(100)]

sorted_nums = mergesort(nums)
sorted_with_python = sorted(nums)

for i in range(len(sorted_nums)):
    if sorted_nums[i] != sorted_with_python[i]:
        raise ValueError(f"error at idx={i}, expected={sorted_with_python[i]}, actual={sorted_nums[i]}")
print("Hey, it worked!")

print(f"original={nums}")
print(f"sorted={sorted_nums}")