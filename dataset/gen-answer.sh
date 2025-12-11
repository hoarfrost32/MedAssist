#!/bin/bash

# Check if a query was provided
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 'Your query'"
    exit 1
fi

llm similar blog-paragraphs -c "query: $1" \
  | jq '.content | sub("passage: "; "")' -r \
  | llm -m mlc-chat-Llama-2-7b-chat-hf-q4f16_1 \
  "$1" -s 'You answer questions as a single paragraph'