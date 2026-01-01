def fix_broken_expression(expr):
    if len(expr)<1 or len(expr)>25 :
        return
    count_left_paranthesis=0
    count_right_paranthesis=0
    count=0
    final_expression=[]
    result=set()

    for i in expr:
        if i=="(":
            count_left_paranthesis+=1
        elif i==")":
            if count_left_paranthesis>0:
                count_left_paranthesis-=1
            else:
                count_right_paranthesis+=1

    def dfs(index, path, left_count, right_count, left_rem, right_rem):
        if index==len(expr):
            if left_rem==0 and right_rem==0:
                result.add(path)
            return
        char=expr[index]
        if char=="(":
            if left_rem>0:
                dfs(index+1, path, left_count, right_count, left_rem-1, right_rem)
            dfs(index+1, path+char, left_count+1, right_count, left_rem, right_rem)

        elif char==")":
            if right_rem>0:
                dfs(index+1, path, left_count, right_count, left_rem, right_rem-1)
            if left_count>right_count:
                dfs(index+1, path+char, left_count, right_count+1, left_rem, right_rem)

        else:
            dfs(index + 1, path+char, left_count, right_count, left_rem, right_rem)

    dfs(0,"",0,0,count_left_paranthesis,count_right_paranthesis)
    return list(result)

expr="()())()"
print("Input :", expr)
expression_fix=fix_broken_expression(expr)
valid_strings=[]
for i in expression_fix:
    valid_strings.append(i)
print("Output ( for valid strings ):",valid_strings)