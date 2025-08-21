from brownie import accounts, network, config, MockV3Aggregator  # type: ignore
from web3 import Web3

Decimals = 8
Starting_Value = 200000000000
Forked_Local_Environments = ["mainnet-fork", "mainnet-fork-dev"]
local_blockchain_environments = ["development", "ganache-local"]


def get_account():
    if network.show_active() in local_blockchain_environments or network.show_active() in Forked_Local_Environments:
        return accounts[0]
    else:
        return accounts.add(config["wallets"]["from_key"])


def deploy_mocks():
    print(f"The active network is {network.show_active()}")
    print("Deploying Mocks...")
    if len(MockV3Aggregator) <= 0:
        mock_aggregator = MockV3Aggregator.deploy(Decimals, Starting_Value, {"from": get_account()})
    print("Mocks Deployed")
