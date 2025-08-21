// SPDX-License-Identifier: MIT
pragma solidity >=0.6.6 <0.9.0;
import "@chainlink/contracts/src/v0.8/shared/interfaces/AggregatorV3Interface.sol";

contract FundMe {
    mapping(address => uint256) public addresstoamountfunded;

    address[] public funders;

    address public owner;

    AggregatorV3Interface public priceFeed;

    constructor(address _priceFeed) {
        priceFeed = AggregatorV3Interface(_priceFeed);
        owner = msg.sender;
    }

    function fund() public payable {
        uint256 minimumusd = 50 * 10 * 18;
        require(
            getconversionrate(msg.value) >= minimumusd,
            "You need to spend more ETH"
        );

        addresstoamountfunded[msg.sender] += msg.value;
        funders.push(msg.sender);
    }
    function getversion() public view returns (uint256) {
        return priceFeed.version();
    }
    function getprice() public view returns (uint256) {
        (, int256 answer, , , ) = priceFeed.latestRoundData();
        return uint256(answer * (10 ** 10));
    }

    function getconversionrate(
        uint256 ethamount
    ) public view returns (uint256) {
        uint256 ethprice = getprice();
        uint256 ethamountinusd = (ethprice * ethamount) / 10 ** 18;
        return ethamountinusd;
    }
    //enter ethamount in terms of wei
    //0.000004292408902850
    //4292408902850 answer/10**18 to get the value in usd

    function getEntranceFee() public view returns (uint256) {
        uint256 minimumUSD = 50 * 10 ** 18;
        uint256 price = getprice();
        uint256 precision = 1 * 10 ** 18;
        return (minimumUSD * precision) / price;
    }

    modifier onlyowner() {
        require(msg.sender == owner);
        _;
    }

    function withdraw() public payable onlyowner {
        payable(msg.sender).transfer(address(this).balance);
        for (
            uint256 funderindex = 0;
            funderindex < funders.length;
            funderindex++
        ) {
            address funder = funders[funderindex];
            addresstoamountfunded[funder] = 0;
        }
        funders = new address[](0);
    }
}
