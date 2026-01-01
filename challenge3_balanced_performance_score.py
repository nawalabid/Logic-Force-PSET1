def balanced_performance_score(scoresA,scoresB):
    m=len(scoresA)
    n=len(scoresB)
    t=m+n
    pointer_A=0
    pointer_B=0
    count=0
    median_values=[]

    if t%2!=0:
        middle1=middle2=(t//2)+1
    elif t%2==0:
        middle1=(t//2)
        middle2=(t//2 +1)

    while pointer_A<m or pointer_B<n:
        if pointer_A<m:
            if pointer_B>=n:
                value=scoresA[pointer_A]
                pointer_A+=1
            elif scoresA[pointer_A]<scoresB[pointer_B]:
                value = scoresA[pointer_A]
                pointer_A += 1
            else:
                value=scoresB[pointer_B]
                pointer_B += 1
        else:
            value = scoresB[pointer_B]
            pointer_B += 1

        count+=1

        if count==middle1 or count==middle2:
            median_values.append(value)
        if len(median_values)==2 or (middle1==middle2 and len(median_values)==1):
            break
    if t%2==0:
        median=(median_values[0]+median_values[1])/2
        print("Median:", float(median))
    else:
        median=median_values[0]
        print("Median:", float(median))

scoresA=[1,2]
scoresB=[3,4]
print("ScoresA = ", scoresA)
print("ScoresB = ", scoresB)
balanced_performance_score(scoresA,scoresB)