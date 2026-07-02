# Ostium Market Explorer

This is my first personal project while working through the Boot.dev curriculum.

I wanted to build something related to Ostium since I'm interested in learning more about financial markets and eventually becoming a Go-to-Market Engineer. This project is a simple command-line application that lets users explore different markets and view live pricing data from the Ostium API.

Users can search for markets like Gold, Bitcoin, Tesla, Apple, NVIDIA, the S&P 500, and more. The program displays information about the selected market, including its category, a short description, the live price, bid, ask, trading pair, and whether the market is currently open.

## Features

- Search for a market by name
- View all available markets
- Browse markets by category
- Retrieve live market data from the Ostium API
- Simple interactive menu in the terminal

## How to Clone

```bash
git clone <repository-url>
cd personal_project1
```

## Install the Required Packages

```bash
pip install requests questionary
```

## How to Run

```bash
python3 main.py
```

## Technologies Used

- Python
- Requests
- Questionary
- Ostium Price API



