from afx import AfxClient

client = AfxClient.from_env(testnet=True)
print(client.exchange.place_builder_order(
    symbol_code=1, px="50000", qty="0.001", builder=client.wallet.master_address,
    builder_fee_rate="0.0002",
))
