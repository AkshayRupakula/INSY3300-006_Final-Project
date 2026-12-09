from decimal import Decimal
from typing import TypedDict


class TradeRecord(TypedDict):
    """Field types for the dictionary passed to the record writer."""

    stock_name: str
    number_of_orders: int
    execution_price: Decimal
    bidding_user_id: str
    asking_user_id: str


def find_match(bids, asks):
    """Find an eligible bid and ask, or return None."""

    for bid in bids:
        for ask in asks:
            same_stock = (
                bid.stock_name.strip().upper()
                == ask.stock_name.strip().upper()
            )

            if (
                same_stock
                and bid.bidding_price >= ask.asking_price
                and bid.amount > 0
                and ask.amount > 0
            ):
                return bid, ask

    return None


def execute_trade(bid, ask, write_trade_record) -> TradeRecord:
    """Execute one matching pair and return its trade details."""

    if find_match([bid], [ask]) is None:
        raise ValueError("These orders cannot be matched.")

    # The smaller quantity determines how many shares can trade.
    executed_amount = min(bid.amount, ask.amount)

    # Always execute at the bidding price.
    trade: TradeRecord = {
        "stock_name": bid.stock_name.strip().upper(),
        "number_of_orders": executed_amount,
        "execution_price": bid.bidding_price,
        "bidding_user_id": bid.user_id,
        "asking_user_id": ask.user_id,
    }

    # Call Member 2's record-writing function.
    # If writing raises an error, quantities remain unchanged.
    write_trade_record(**trade)

    # Update the quantities remaining in both orders.
    bid.amount -= executed_amount
    ask.amount -= executed_amount

    return trade


def match_orders(bids, asks, write_trade_record):
    """Execute available matches and update the shared order lists."""

    completed_trades = []

    while True:
        match = find_match(bids, asks)

        # Stop when no eligible pair remains.
        if match is None:
            break

        bid, ask = match

        trade = execute_trade(bid, ask, write_trade_record)
        completed_trades.append(trade)

        # Remove fully completed orders.
        # Partially filled orders stay in their lists.
        if bid.amount == 0:
            bids.remove(bid)

        if ask.amount == 0:
            asks.remove(ask)

        print(
            f"{trade['number_of_orders']} order(s) successfully has been "
            f"executed at {trade['execution_price']:.2f}"
        )

    return completed_trades
