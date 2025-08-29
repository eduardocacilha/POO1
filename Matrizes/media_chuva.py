ano = [[int(x) for x in input().split()] for _ in range(12)]
medias = [sum(meses)/len(meses) for meses in ano]
medias_2f = [f"{x:.2f}" for x in medias]
print(" ".join(medias_2f))
