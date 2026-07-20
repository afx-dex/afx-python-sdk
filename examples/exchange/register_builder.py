from afx import AfxClient

client = AfxClient.from_env(testnet=True)
print(client.exchange.register_builder("example-builder"))
