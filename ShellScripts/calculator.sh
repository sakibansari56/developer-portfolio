#!/bin/bash

echo "Enter first number:"
read a

echo "Enter second number:"
read b

sum=$((a + b))
difference=$((a - b))
product=$((a * b))

echo "Addition: $sum"
echo "Subtraction: $difference"
echo "Multiplication: $product"
