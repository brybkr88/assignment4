#!/bin/bash
read -p "Enter the first integer: " num1
read -p "Enter the second integer: " num2

if [ "$num1" -gt "$num2" ]; then
    echo "$num1 is larger."
elif [ "$num2" -gt "$num1" ]; then
    echo "$num2 is larger."
else
    echo "The numbers are equal."
fi
chmod +x max.sh
./max.sh

