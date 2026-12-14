def saudar(nome):
    print(f"Olá, {nome}!")

    saudar("Ana ")

    def estatisticas(nums):
        total = sum(nums)
        media = total / len(nums)
        return total, media

    t, m = estatisticas([8, 9, 7])
    print(f"Total: {t}, Média: {m} ")

    t1, m1 = estatisticas([1])
    print(f"Total: {t1}, Média: {m1} ")