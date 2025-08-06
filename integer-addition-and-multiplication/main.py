STUDENT_ID = 'a1946969'
DEGREE = 'PG'

def change_to_decimal(num, base):

    target = str(num)
    num_list = list(target)
    
    result = 0

    for i in range(len(num_list)):
        add = int(num_list.pop())
        result += add * (base ** i)

    return result

def sum_school_method(num1, num2):

    num1 = list(map(int, str(num1)))
    num2 = list(map(int, str(num2)))
    
    if len(num2) > len(num1):
        num1, num2 = num2, num1

    for i in range(len(num1) - len(num2)):
        num2.insert(0, 0)

    carry = 0

    result = []

    while len(num1) > 0:
        add1 = num1.pop()
        add2 = num2.pop()
        add = add1 + add2 + carry
        carry = 0
        if add >= 10:
            add -= 10
            carry = 1
        result.insert(0, add)

    if carry > 0:
        result.insert(0, carry)

    sum_result = 0

    result_length = len(result)

    for i in range(result_length):
        sum_result += ((result.pop()) * (10 ** i))

    return sum_result

def karatsuba_multiplication(num1, num2):

    if num1 < 10 or num2 < 10:
        return num1 * num2

    a = b = c = d = ""

    num1 = str(num1)
    num2 = str(num2)

    if len(num2) > len(num1):
        num1, num2 = num2, num1

    if len(num1) % 2 != 0:
        num1 = '0' + num1

    full_length = len(num1)
    half_length = full_length // 2

    for i in range(len(num1) - len(num2)):
        num2 = '0' + num2       
    
    for i in range(full_length):
        if i < (half_length):
            a += str(num1[i])
            c += str(num2[i])
        else:
            b += str(num1[i])
            d += str(num2[i])
        
    a, b, c, d = int(a), int(b), int(c), int(d)

    high = karatsuba_multiplication(a, c)
    low = karatsuba_multiplication(b, d)
    medium = karatsuba_multiplication((a+b), (c+d)) - high - low

    return high * (10 ** (half_length * 2)) + medium * (10 ** half_length) + low

def division(num1, num2):

    if num2 > num1:
        return 0

    dividend_list = list(str(num1))
    dividend = ""
    quotient = ""
    
    divisor = num2

    while dividend_list:
        dividend = str(dividend)
        dividend += dividend_list.pop(0)
        dividend = int(dividend)
        
        if dividend < divisor:
            quotient += "0"
            continue
        else:
            quotient += str(dividend // divisor)
            remainder = dividend % divisor
            dividend = remainder

    result = int(quotient)

    return result 

def number_representation(num, base):

    target = num
  
    result = ""

    if target < base:
        result = target
        return result

    while target >= base:
        partial_number = target % base
        target = target // base
        result = str(partial_number) + result
        if target < base:
            result = str(target) + result

    result = int(result)    
    
    return result

def main():
    
    line = input().strip()
    input1, input2, base = line.split()
    
    input1 = int(input1)
    input2 = int(input2)
    base = int(base)

    num1 = change_to_decimal(input1, base)
    num2 = change_to_decimal(input2, base)
    
    sum_result = sum_school_method(num1, num2)
    mul_result = karatsuba_multiplication(num1, num2)
    div_result = division(num1, num2)

    output1 = number_representation(sum_result, base)
    output2 = number_representation(mul_result, base)
    output3 = number_representation(div_result, base)

    print(f"{output1} {output2} {output3}")

if __name__ == '__main__':
    main()