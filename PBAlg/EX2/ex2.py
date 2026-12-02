arestas = []
municipios = set()

with open("rede.txt", "r", encoding="utf-8") as arquivo:
    primeira_linha = next(arquivo).split()
    
    N = int(primeira_linha[0])
    M = int(primeira_linha[1])

    for linha in arquivo:
        
        linha = linha.strip()
        
        if not linha:
            continue
        
        partes = linha.split()

        municipio_a = int(partes[0])
        municipio_b = int(partes[1])
        custo = int(partes[2])
        
        arestas.append((custo, municipio_a, municipio_b))
        municipios.add(municipio_a)
        municipios.add(municipio_b)


class UnionFind:
    
    def __init__(self, elementos):
        self.pai = {e: e for e in elementos}
        self.tamanho = {e: 1 for e in elementos}
        
    def find(self, x):
        raiz = x
        while self.pai[raiz] != raiz:
            raiz = self.pai[raiz]

        atual = x
        while atual != raiz:
            proximo = self.pai[atual]
            self.pai[atual] = raiz
            atual = proximo

        return raiz

    def union(self, a, b):
        raiz_a = self.find(a)
        raiz_b = self.find(b)

        if raiz_a == raiz_b:
            return False

        if self.tamanho[raiz_a] < self.tamanho[raiz_b]:
            raiz_a, raiz_b = raiz_b, raiz_a

        self.pai[raiz_b] = raiz_a
        self.tamanho[raiz_a] += self.tamanho[raiz_b]

        return True

    arestas.sort()

uf = UnionFind(municipios)
conexoes_selecionadas = []
custo_total = 0

for custo, a, b in arestas:
    if uf.union(a, b):
        conexoes_selecionadas.append((a, b, custo))
        custo_total += custo
            
        if len(conexoes_selecionadas) == N -1:
            break
        
        
custo_todas = sum(custo for custo, a, b in arestas)
economia = custo_todas - custo_total

if custo_todas > 0:
    economia_percentual = (economia / custo_todas) * 100
else:
    economia_percentual = 0.0

percentual_formatado = f"{economia_percentual:.2f}".replace(".", ",")

rede_viavel = (len(conexoes_selecionadas) == N - 1)

print("=== CONECTA BRASIL ===\n")
print(f"Municípios analisados: {N}")
print(f"Conexões disponíveis: {len(arestas)}\n")

print("Conexões selecionadas:\n")
for a, b, custo in conexoes_selecionadas:
    print(f"{a} - {b} | Custo: {custo}")

print("\n----------------------------\n")

if rede_viavel:
    print(f"Total de conexões: {len(conexoes_selecionadas)}")
    print(f"Custo total: {custo_total}\n")
    print(f"Custo de todas as conexões: {custo_todas}")
    print(f"Economia obtida: {economia}")
    print(f"Economia percentual: {percentual_formatado}%\n")
    print("Situação: REDE COMPLETAMENTE CONECTADA")
else:
    print("Situação: PROJETO INVIÁVEL (Existem grupos isolados)")
print(f"\nConexões selecionadas ({len(conexoes_selecionadas)}): {conexoes_selecionadas}")
print(f"Custo total: {custo_total}")