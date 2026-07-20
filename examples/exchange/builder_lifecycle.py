from afx import AfxClient
from afx import Wallet
import time


builder = AfxClient(
    wallet=Wallet.from_env(
        master_env="AFX_BUILDER_MASTER_PRIVATE_KEY",
        agent_env="AFX_BUILDER_AGENT_PRIVATE_KEY",
    ),
    testnet=True,
)
trader = AfxClient(
    wallet=Wallet.from_env(
        master_env="AFX_TRADER_MASTER_PRIVATE_KEY",
        agent_env="AFX_TRADER_AGENT_PRIVATE_KEY",
    ),
    testnet=True,
)

builder.exchange.register_builder(f"example-builder-{int(time.time())}")
trader.exchange.approve_agent_to_builder(
    builder.wallet.master_address,
    "0.0002",
    7 * 24 * 60 * 60,
    agent_address=builder.wallet.agent_address,
)
print(builder.exchange.place_builder_order(
    symbol_code=1,
    px="65000",
    qty="0.001",
    builder=builder.wallet.master_address,
    builder_fee_rate="0.0002",
))
print(trader.exchange.revoke_agent_to_builder())
