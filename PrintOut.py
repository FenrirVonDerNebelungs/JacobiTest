def pr(matrix):
    for row in matrix:
        for element in row:
            if(element>=0.0):
                print(f" {element:.3f}", end=" ")
            else:
                print(f"{element:.3f}", end=" ")
        print()