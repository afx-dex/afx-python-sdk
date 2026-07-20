from afx import AfxClient

client = AfxClient.from_env(testnet=True)
print(client.info.get_builder_agents(client.wallet.master_address))
