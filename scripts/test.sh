#!/bin/bash

echo "================================"
echo "   RUNNING PROJECT TESTS"
echo "================================"

python -m unittest discover -s tests -v

echo "================================"
echo "       TESTING COMPLETED"
echo "================================"
