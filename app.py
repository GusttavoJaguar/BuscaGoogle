from googlesearch import search

query = input('Digite o que deseja pesquisar:\n')

result = list(
    search(
        query, 
        lang='pt-br',
        num_results=5
    )
)

# Mostra os reaultados

print(result)