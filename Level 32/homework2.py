#1 codewar https://www.codewars.com/kata/628e3ee2e1daf90030239e8a/train/python

def interlockable(a, b):
    while a > 0 and b > 0:
        if (a & 1) and (b & 1):
            return False

        a >>= 1
        b >>= 1
    return True

#2 https://www.codewars.com/kata/5700c9acc1555755be00027e/train/python
