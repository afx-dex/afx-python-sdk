from afx import AfxClient

client = AfxClient.from_env(testnet=True)
print(client.exchange.approve_agent_to_builder(
    agent_address="0xagent", builder_address=client.wallet.master_address,
    max_fee_rate="0.0002", validity_seconds=3600,
))
