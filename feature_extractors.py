from itertools import chain

def into_list(str):
    return list(str)
def into_list_last_n(str, n: int):
    return list(str[-n:])
def digit_distribution(string, list_of_digits: list):
    list_length = len(string)
    return [string.count(str(d))/list_length for d in list_of_digits]
def digit_distribution_last_n(str, list_of_digits, n):
    return digit_distribution(str[-n:], list_of_digits)
def if_change(string):
    return True if string[-1]!=string[-2] else False
def longest_consecutive(str):
    # returns the number of the longest consecutive chain of digits
    last= str[-1]
    qu = 0
    for j in str[::-1]:
        if j==last:
            qu += 1
        else:
            break
    return qu
#------------------------------------------
'''
To emphesize the importance of most recent digits as additional features we consider not only all digits, but last n digits where n
is iterated over the list last_subsequence_n.
Also we consider the distribution over last n digits, where n iterates over last_distribution_ns
'''
def extract_features(window, list_of_digits, last_subsequence_n, last_distribution_ns):
    features = [
        *chain.from_iterable([into_list_last_n(window,n) for n in last_subsequence_n]),
        *chain.from_iterable([digit_distribution_last_n(window,list_of_digits, n) for n in last_distribution_ns]),
        int(if_change(window)),
        longest_consecutive(window)
                ]
    #print(chain.from_iterable([into_list_last_n(window,n) for n in last_subsequence_n]))
    return features
