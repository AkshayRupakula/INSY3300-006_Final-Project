
def record_trade(
    stock_name: str,
    number_of_orders: int,
    execution_price: float,
    bidding_user_id: int,
    asking_user_id: int,
):
    """Appends one executed trade record to trade_records.txt."""
    # Open in append mode ('a') to preserve earlier trades and close the file safely
    with open("trade_records.txt", "a") as file:
        file.write(
            f"Stock: {stock_name} | Shares: {number_of_orders} | "
            f"Execution Price: ${execution_price:.2f} | "
            f"Buyer ID: {bidding_user_id} | Seller ID: {asking_user_id}\n"
        )
