def solution(s):

    result = []

    for index in range(0 , len(s), 2):
        double = s[index : index + 2]

        if len(double) == 1:
            double = double + "_"
        result.append(double)

    return result
print(solution("abc"))