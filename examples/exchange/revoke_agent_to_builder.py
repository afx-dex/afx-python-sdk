from afx import AfxClient

trader = AfxClient.from_env(testnet=True)
print(trader.exchange.revoke_agent_to_builder())
