# Import necessary packages
import numpy as np
import config
import dataloader
import matplotlib.pyplot as plt

def visualisation():
    symbol = config.ticker
    period = config.period
    interval = config.interval

    try:
        df = dataloader.load_data(symbol, period, interval)
    except ValueError as e:
        print(f'Error: {e}')
        return
    
    plt.style.use('dark_background')
    fig, axe = plt.subplots(figsize=(12, 7))

    axe.plot(df['Close'], label=f'{symbol}')
    axe.set_title(f'{symbol} 5 min Interval Price')
    axe.set_ylabel('Price')
    axe.set_xlabel('Time')
    axe.legend()

    plt.grid()
    plt.show()

if __name__ == '__main__':
    visualisation()
