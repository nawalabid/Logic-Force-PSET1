def TowerOfHanoi(N,from_rod,aux_rod,to_rod):
    assert N>0
    if N==1:
        print(f"Disk {N} moved from {from_rod} to {to_rod}")
        return
    TowerOfHanoi(N-1,from_rod,to_rod,aux_rod)
    print(f"Disk {N} moved from {from_rod} to {to_rod}")
    TowerOfHanoi(N-1,aux_rod,from_rod,to_rod)

N=int(input("Enter number of disks: "))
print()
TowerOfHanoi(N,"A","B","C")
