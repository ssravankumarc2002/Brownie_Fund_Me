from scripts.helpful_scripts import get_account, local_blockchain_environments
from scripts.deploy import deploy_fundme
from brownie import network, accounts  # type: ignore
import pytest


def test_can_fund_and_withdraw():
    account = get_account()
    fund_me = deploy_fundme()
    entrance_fee = fund_me.getEntranceFee()
    tx = fund_me.fund({"from": account, "value": entrance_fee})
    tx.wait(1)
    assert fund_me.addresstoamountfunded(account.address) == entrance_fee
    tx2 = fund_me.withdraw({"from": account})
    tx2.wait(1)


def test_only_owner_can_withdraw():
    if network.show_active() not in local_blockchain_environments:
        pytest.skip("only for local environments")
    fund_me = deploy_fundme()
    bad_actor = get_account()
    fund_me.withdraw({"from": bad_actor})
