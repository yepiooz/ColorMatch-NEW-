#!/bin/bash
API_KEY="AIzaSyBE8wcYBuFLSfbMH5TxpKqA41SIxaavWyY"
MODELS=("gemini-1.5-flash" "gemini-1.5-flash-001" "gemini-1.5-flash-002" "gemini-1.5-flash-8b")

for model in "${MODELS[@]}"; do
    echo "Testing $model"
    curl -s -o /dev/null -w "%{http_code}" -X POST \
        "https://generativelanguage.googleapis.com/v1beta/models/$model:generateContent?key=$API_KEY" \
        -H "Content-Type: application/json" \
        -d '{ "contents": [{"parts":[{"text":"Hi"}]}] }'
    echo ""
done
