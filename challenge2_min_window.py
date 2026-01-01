def password_recovery(log,pattern):
    ch_freq={}
    for ch in pattern:
        ch_freq[ch]=ch_freq.get(ch,0)+1
    m=len(log)
    n=len(pattern)

    if m<n:
        return ""

    left=0
    windows_freq={}
    count_windows=0
    count_pattern=len(ch_freq)
    min_start=None
    min_len=10**5

    for right in range(m):
        char_right=log[right]

        windows_freq[char_right]=windows_freq.get(char_right,0)+1
        if char_right in ch_freq and windows_freq[char_right]==ch_freq[char_right]:
            count_windows+=1

        while count_pattern==count_windows:
            window_len=right-left+1

            if min_start is None or window_len<min_len:
                min_start=left
                min_len=window_len

            char_left=log[left]
            windows_freq[char_left]-=1
            if char_left in ch_freq and windows_freq[char_left]<ch_freq[char_left]:
                count_windows-=1

            left+=1

    if min_start is None:
        return ""
    if min_len==10**5:
        return ""
    return log[min_start:min_start+min_len]

log="ADOBECODEBANC"
pattern="ABC"
print("log:", log)
print("pattern:", pattern)
recovered_pattern=password_recovery(log,pattern)
if not recovered_pattern:
    print('The smallest continuous substring is: "" ')
else:
    print("The smallest continuous substring is:", recovered_pattern)