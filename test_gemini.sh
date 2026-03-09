#!/bin/bash

API_KEY="AIzaSyBE8wcYBuFLSfbMH5TxpKqA41SIxaavWyY"
VERSIONS=("v1beta" "v1")
MODELS=("gemini-2.5-flash" "gemini-2.0-flash" "gemini-1.5-flash" "gemini-flash-latest")

# JSON payload
PAYLOAD='{
  "contents": [
    {
      "parts": [
        {
          "text": "Hello"
        }
      ]
    }
  ]
}'

for version in "${VERSIONS[@]}"; do
    for model in "${MODELS[@]}"; do
        echo "Testing $version/$model"
        # We use -d @- to read from stdin
        echo "$PAYLOAD" | curl -s -o response.json -w "%{http_code}" -X POST \
            "https://generativelanguage.googleapis.com/$version/models/$model:generateContent?key=$API_KEY" \
            -H "Content-Type: application/json" \
            -d @-
        
        echo ""
        cat response.json
        echo ""
        echo "----------------------------------------"
    done
done
