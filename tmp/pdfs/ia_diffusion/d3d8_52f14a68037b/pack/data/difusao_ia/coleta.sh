#!/bin/sh
# Executar em data/difusao_ia. Não substitui arquivos brutos.
set -eu
mkdir -p raw processed docs tmp
obter_fonte() {
    [ ! -s "raw/$1" ] || return 0
    curl --retry 3 --max-time 100 -fsSL "$2" -o "tmp/$1.part" || return 1
    test -s "tmp/$1.part"
    mv "tmp/$1.part" "raw/$1"
    printf '%s\t%s\t%s\n' "$(date -u +%FT%TZ)" "$1" "$2" >> docs/coleta.tsv
}
obter_fonte microsoft_data.json https://api.github.com/repos/microsoft/ai-diffusion-report/contents/data
obter_fonte rand.pdf https://www.rand.org/content/dam/rand/pubs/research_reports/RRA4300/RRA4355-1/RAND_RRA4355-1.pdf ||
obter_fonte rand.pdf https://www.editionmultimedia.fr/wp-content/uploads/2026/02/Survey-RAND-US-China-Competition-for-AI-14-01-26.pdf
obter_fonte microsoft.pdf https://www.microsoft.com/en-us/research/wp-content/uploads/2026/01/Microsoft-AI-Diffusion-Report-2025-H2.pdf
obter_fonte microsoft_2026q2.csv https://raw.githubusercontent.com/microsoft/ai-diffusion-report/main/data/AI_Diffusion_Q22026_Update.csv
obter_fonte pib_pc.json 'https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.CD?date=2023&format=json&per_page=500'
obter_fonte ideal.dta 'https://dataverse.harvard.edu/api/access/datafile/11824371?format=original' || {
    cp ../../../LivreDocencia/data/raw/unga_ideal_points/IdealpointsJuly2025.tab raw/ideal.dta
    printf '%s\tideal.dta\tHarvard 11824371 via arquivo LivreDocencia\n' "$(date -u +%FT%TZ)" >> docs/coleta.tsv
}
obter_fonte api.html 'https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories'
