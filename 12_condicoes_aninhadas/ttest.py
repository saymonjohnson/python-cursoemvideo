import requests  # Biblioteca essencial para requisições HTTP


def bestUniversityByCountry(country):
    """
    Recupera o nome da universidade com a melhor classificação (menor rank_display)
    para o país fornecido, lidando com paginação, case sensitivity e dados faltantes.
    """
    base_url = "https://jsonmock.hackerrank.com/api/universities"
    all_universities = []
    current_page = 1
    total_pages = 1

    # Prepara o nome do país de entrada para comparação sem case sensitivity
    country_lower = country.lower()

    # 1. Lidar com a Paginação e Coletar Todos os Dados
    while current_page <= total_pages:
        url = f"{base_url}?page={current_page}"

        try:
            response = requests.get(url)
            # Verifica se o status é 200. Se houver erro HTTP, levanta uma exceção.
            response.raise_for_status()
            data = response.json()

            if current_page == 1:
                total_pages = data.get('total_pages', 1)

            all_universities.extend(data.get('data', []))
            current_page += 1

        except requests.exceptions.RequestException:
            # Retorna string vazia IMEDIATAMENTE em caso de falha na comunicação.
            # Este é o caminho mais comum para o NoneType se não for coberto.
            return ""

    # 2. Filtrar e Limpar os Dados
    universities_in_country = []
    for uni in all_universities:
        country_in_data = uni.get('localizacao', {}).get('pais')
        rank_value = uni.get('rank_display')

        # A) Verificação de País (Case-Insensitive)
        is_correct_country = country_in_data and country_in_data.lower() == country_lower

        if is_correct_country:
            # B) Validação de Rank: Garante que o rank é numérico
            try:
                int(rank_value)
                universities_in_country.append(uni)
            except (TypeError, ValueError):
                continue  # Pula este registro se o rank for inválido ou ausente

    # 3. Condição de Saída: Se não houver universidades válidas
    if not universities_in_country:
        return ""

    # 4. Encontrar a Universidade com a Melhor Classificação
    try:
        best_university = min(
            universities_in_country,
            key=lambda uni: int(uni.get('rank_display'))
        )
    except Exception:
        # Retorna string vazia se a classificação falhar (proteção extra)
        return ""

        # 5. Retornar o Nome da Universidade com proteção contra NoneType no retorno
    result = best_university.get('universidade', '')

    # Garantia final: sempre retorna uma string
    return result if isinstance(result, str) else ""