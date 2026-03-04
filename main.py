"""
Desafio 1: Trabalhando com CSV
Solução completa - Criar arquivo CSV com dados de produtos
"""

import csv

print("="*50)
print("  CRIADOR DE CSV - PRODUTOS")
print("="*50)
print()

# ==========================================
# Dados dos produtos
# ==========================================
produtos = [
    ["Notebook", "Eletrônicos", 3500.00, 15],
    ["Mouse", "Acessórios", 45.00, 50],
    ["Teclado", "Acessórios", 120.00, 30],
    ["Monitor", "Eletrônicos", 800.00, 20],
    ["Cadeira Gamer", "Móveis", 1200.00, 8],
    ["Mesa", "Móveis", 450.00, 12],
    ["Headset", "Acessórios", 250.00, 25],
    ["Webcam", "Eletrônicos", 180.00, 18],
    ["Mousepad", "Acessórios", 35.00, 100],
    ["SSD 500GB", "Eletrônicos", 350.00, 40]
]

# ==========================================
# Criar arquivo CSV
# ==========================================
nome_arquivo = 'produtos.csv'

print(f"Criando arquivo '{nome_arquivo}'...")
print()
print("Adicionando produtos:")

# Usar 'with open' para gerenciar arquivo automaticamente
with open(nome_arquivo, 'w', newline='', encoding='utf-8') as arquivo:
    # Criar writer
    writer = csv.writer(arquivo)
    
    # Escrever cabeçalho
    cabecalho = ['nome', 'categoria', 'preco', 'quantidade']
    writer.writerow(cabecalho)
    
    # Escrever dados produto por produto (para exibir progresso)
    for produto in produtos:
        writer.writerow(produto)
        print(f"✅ {produto[0]}")

print()
print("="*50)
print(f"✅ Arquivo '{nome_arquivo}' criado com sucesso!")
print(f"📊 Total: {len(produtos)} produtos cadastrados")
print("="*50)
print()

# ==========================================
# Exibir resumo dos dados
# ==========================================
print("📋 Resumo dos dados:")
print(f"  • Arquivo: {nome_arquivo}")
print(f"  • Colunas: nome, categoria, preco, quantidade")
print(f"  • Linhas de dados: {len(produtos)}")
print()

# Calcular estatísticas (opcional)
total_estoque = sum(produto[3] for produto in produtos)
valor_total = sum(produto[2] * produto[3] for produto in produtos)

print("📊 Estatísticas:")
print(f"  • Total de itens em estoque: {total_estoque}")
print(f"  • Valor total do estoque: R$ {valor_total:,.2f}")
print()

# Categorias únicas
categorias = set(produto[1] for produto in produtos)
print(f"  • Categorias: {', '.join(categorias)}")
print()

print("💡 Dica: Abra 'produtos.csv' no Excel ou editor de texto!")
print("💡 Este arquivo será usado no próximo desafio!")
