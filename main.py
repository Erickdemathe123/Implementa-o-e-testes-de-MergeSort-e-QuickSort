import time

# -------------------------
# MERGESORT
# -------------------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    meio = len(arr) // 2
    esquerda = merge_sort(arr[:meio])
    direita = merge_sort(arr[meio:])
    return merge(esquerda, direita)

def merge(esq, dir):
    resultado = []
    i = j = 0
    while i < len(esq) and j < len(dir):
        if esq[i] < dir[j]:
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir[j])
            j += 1
    resultado.extend(esq[i:])
    resultado.extend(dir[j:])
    return resultado

# -------------------------
# QUICKSORT (pivô no meio)
# -------------------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivo = arr[len(arr) // 2]
    menores = [x for x in arr if x < pivo]
    iguais = [x for x in arr if x == pivo]
    maiores = [x for x in arr if x > pivo]
    return quick_sort(menores) + iguais + quick_sort(maiores)

# -------------------------
# FUNÇÃO DE TESTE
# -------------------------
def testar_ordenacao(arquivo):
    with open(arquivo, "r") as f:
        dados = [int(x.strip()) for x in f.readlines()]

    print(f"\nArquivo: {arquivo} | Elementos: {len(dados)}")

    # Testa MergeSort
    inicio = time.time()
    merge_sort(dados.copy())
    fim = time.time()
    print(f"MergeSort: {fim - inicio:.4f} segundos")

    # Testa QuickSort
    inicio = time.time()
    quick_sort(dados.copy())
    fim = time.time()
    print(f"QuickSort: {fim - inicio:.4f} segundos")


# -------------------------
# EXECUTAR TESTES
# -------------------------
if __name__ == "__main__":
    testar_ordenacao("entrada_20000.txt")
    testar_ordenacao("entrada_40000.txt")
    testar_ordenacao("entrada_160000.txt")
