#!/bin/bash

FILE="$1"

sort $FILE | uniq -c | sort -r | awk 'BEGIN {result=1}; NR < 4 {result *= $NF}; END {print result}'
sort $FILE | uniq -c | sort | awk 'BEGIN {result=1}; NR < 4 {result *= $NF}; END {print result}'
