def contribution_multiplier(contributions=[1,2,3,4]):
    print("\nInput: contributions = ",contributions)
    n=len(contributions)
    impact=[1]*n
    product_left=[1]*n

    left_var=1
    for i in range(n):
        product_left[i]=left_var
        left_var=contributions[i]*left_var

    product_right=[1]*n

    right_var=1
    for i in range(n-1,-1,-1):
        product_right[i]=right_var
        right_var=contributions[i]*right_var

    for i in range(n):
        final_product=product_left[i]*product_right[i]
        impact[i]=final_product
    print("Output: impact = ",impact)

contribution_multiplier()