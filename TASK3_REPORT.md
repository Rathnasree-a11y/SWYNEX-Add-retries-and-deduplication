
# Task 3: Add Retries and Deduplication

## Project Overview
This project demonstrates retry handling and deduplication in a simulated lead routing workflow using Python.

## Input Files
- practice-data.csv
- data-dictionary.csv
- validation-template.csv
- mock-input (1).json

## Features
- Uses event_id as the idempotency key.
- Prevents duplicate event processing.
- Implements bounded retries.
- Validates empty and invalid inputs.

## Retry Limit
Maximum retry attempts: 3

## Test Cases
1. Normal input test
2. Empty input test
3. Invalid attempt test

## Tools Used
- Python
- GitHub

## Limitations
This is a simulated practice project using synthetic data. No production systems or real customer data are used.
