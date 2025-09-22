import sys
import time
import threading
from datetime import datetime

class LiveDisplay:
    def __init__(self):
        self.data = {
            'btc_price': 0,
            'eth_price': 0,
            'profit': 0,
            'trades': 0,
            'status': 'Starting...'
        }
        self.display_lines = 0
    
    def clear_previous_output(self):
        """Clear the previous display"""
        if self.display_lines > 0:
            # Move cursor up and clear each line
            for _ in range(self.display_lines):
                print('\033[F\033[K', end='')
    
    def print_header(self):
        """Print static header"""
        print("=" * 60)
        print("🤖 CRYPTO ARBITRAGE BOT - LIVE STATUS")
        print("=" * 60)
        return 3  # Return number of lines printed
    
    def print_live_data(self):
        """Print live updating data"""
        lines = []
        lines.append(f"⏰ Time: {datetime.now().strftime('%H:%M:%S')}")
        lines.append(f"₿  BTC: ${self.data['btc_price']:,.2f}")
        lines.append(f"⟠  ETH: ${self.data['eth_price']:,.2f}")
        lines.append(f"💰 Total Profit: ${self.data['profit']:,.2f}")
        lines.append(f"📈 Trades: {self.data['trades']}")
        lines.append(f"🔄 Status: {self.data['status']}")
        lines.append("-" * 60)
        
        for line in lines:
            print(line)
        
        return len(lines)
    
    def update_display(self):
        """Main display update function"""
        # Clear previous output (except header)
        if self.display_lines > 0:
            for _ in range(self.display_lines):
                print('\033[F\033[K', end='')
        
        # Print new data
        self.display_lines = self.print_live_data()
        sys.stdout.flush()
    
    def start_display(self):
        """Initialize the display"""
        # Clear screen and print header
        print('\033[2J\033[H', end='')  # Clear screen, go to top
        header_lines = self.print_header()
        self.display_lines = self.print_live_data()

# Usage in your trading bot
display = LiveDisplay()
display.start_display()

# Simulate live updates
while True:
    # Update your data
    display.data['btc_price'] = 50000 + (time.time() % 100) * 10
    display.data['eth_price'] = 3000 + (time.time() % 50) * 5
    display.data['profit'] += 0.50
    display.data['trades'] += 1 if time.time() % 10 < 1 else 0
    display.data['status'] = "🔍 Scanning for opportunities..."
    
    # Update the display
    display.update_display()
    time.sleep(1)
