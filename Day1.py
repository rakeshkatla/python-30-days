x = 10
y = x
x = x + 5
print(x, y)                    # Prediction?

nums = [10, 20]
alias = nums
alias.append(30)
print(nums)                    # Prediction?

copy_ = nums.copy()
print(nums == copy_, nums is copy_)   # Prediction?

value = None
print(value is None, type(value))     # Prediction?