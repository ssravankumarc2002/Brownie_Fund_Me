from brownie import FundMe, network, config, MockV3Aggregator  # type: ignore
from scripts.helpful_scripts import get_account, deploy_mocks, local_blockchain_environments


def deploy_fundme():
    account = get_account()
    if network.show_active() not in local_blockchain_environments:
        price_feed_address = config["networks"][network.show_active()]["eth_usd_price_feed"]
    else:
        deploy_mocks()
        price_feed_address = MockV3Aggregator[-1].address

    fund_me = FundMe.deploy(
        price_feed_address, {"from": account}, publish_source=config["networks"][network.show_active()].get("verify")
    )
    print(f"Contract deployed to {fund_me.address}")
    return fund_me


def main():
    deploy_fundme()
