#!/usr/bin/env bash


set -eu

llm embed-multi medical-query -m lv2 cleaned.csv -d embeddings.db --format csv --store
