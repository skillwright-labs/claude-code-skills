---
name: solidity-smart-contracts
description: Write, review and test Solidity smart contracts for Ethereum and EVM chains with security first, covering Solidity 0.8.x features (checked arithmetic, custom errors), OpenZeppelin Contracts (ERC-20, ERC-721, ERC-1155, AccessControl, Ownable, ReentrancyGuard, Pausable), the checks-effects-interactions pattern, common vulnerabilities (reentrancy, access control, oracle manipulation, front-running, unchecked external calls, signature replay, delegatecall and proxy storage collisions), upgradeable proxies, gas optimization trade-offs, testing and fuzzing with Foundry or Hardhat, static analysis (Slither), deployment and verification on testnets, and audit preparation. Use when someone is writing or reviewing a smart contract, testing with Foundry/Hardhat, or worried about contract security. Not financial or investment advice.
---

# Solidity Smart Contracts

## Scope and safety

Smart contracts are usually immutable and hold real value: bugs can mean permanent loss. Recommend testnets, thorough tests, static analysis and an independent professional audit before deploying anything holding meaningful funds. Don't help build scams (rug pulls, honeypots, hidden mint/drain functions, phishing approvals), evade sanctions or launder funds. No investment advice about tokens or prices.

## 1. Context

Chain(s) and compiler version, framework (Foundry, Hardhat), libraries (OpenZeppelin version: v5 changed some APIs, e.g. `Ownable` requires an initial owner), whether the contract is upgradeable, the asset types handled, and trust assumptions (admins, oracles, external protocols).

## 2. Example: a simple ERC-20 vault (illustrative)

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {ReentrancyGuard} from "@openzeppelin/contracts/utils/ReentrancyGuard.sol";

contract SimpleVault is ReentrancyGuard {
    using SafeERC20 for IERC20;

    IERC20 public immutable token;
    mapping(address => uint256) public balanceOf;

    error ZeroAmount();
    error InsufficientBalance(uint256 requested, uint256 available);

    event Deposited(address indexed user, uint256 amount);
    event Withdrawn(address indexed user, uint256 amount);

    constructor(IERC20 token_) {
        token = token_;
    }

    function deposit(uint256 amount) external nonReentrant {
        if (amount == 0) revert ZeroAmount();
        uint256 before = token.balanceOf(address(this));
        token.safeTransferFrom(msg.sender, address(this), amount);
        uint256 received = token.balanceOf(address(this)) - before; // handles fee-on-transfer tokens
        balanceOf[msg.sender] += received;
        emit Deposited(msg.sender, received);
    }

    function withdraw(uint256 amount) external nonReentrant {
        uint256 available = balanceOf[msg.sender];
        if (amount == 0) revert ZeroAmount();
        if (amount > available) revert InsufficientBalance(amount, available);
        balanceOf[msg.sender] = available - amount;        // effects before interaction
        token.safeTransfer(msg.sender, amount);
        emit Withdrawn(msg.sender, amount);
    }
}
```
This vault does not support rebasing tokens (e.g. stETH-style). Checks → effects → interactions, `SafeERC20` for non-standard tokens, custom errors, events for every state change, `immutable`/`constant` where possible.

## 3. Vulnerability checklist

- **Reentrancy** (including read-only and cross-function): CEI pattern, `nonReentrant`.
- **Access control**: every privileged function restricted (`onlyOwner`, `AccessControl` roles); initializers protected in upgradeable contracts; avoid `tx.origin` for auth.
- **External calls**: check return values (`call`), beware arbitrary call targets and approvals, pull-over-push payments.
- **Oracles and pricing**: never use spot AMM prices (flash-loan manipulation); use robust oracles (with staleness checks) or TWAPs.
- **Front-running/MEV**: slippage limits, deadlines, commit-reveal where needed.
- **Signatures**: EIP-712 typed data, nonces and chain IDs to prevent replay, `ECDSA` library handling of malleability.
- **Math**: 0.8.x reverts on overflow, but watch precision loss (multiply before divide), rounding direction in vault share math (ERC-4626 inflation attacks).
- **Proxies**: storage layout compatibility, `_disableInitializers()` in constructors of implementations, `delegatecall` risks.
- **Denial of service**: unbounded loops over user-controlled arrays, reliance on `transfer`'s 2300 gas stipend.
- **Token quirks**: fee-on-transfer, rebasing, tokens without return values, ERC-777 hooks, blocklists.

## 4. Testing

Foundry: unit tests in Solidity (`forge test`), fuzz tests (random inputs), invariant tests (e.g. token balance ≥ sum of user balances; tokens can be sent directly to the contract), fork tests against mainnet state, `vm.expectRevert`, `vm.prank`; Hardhat: TypeScript tests with ethers/viem. Aim for meaningful invariants, not just line coverage.

## 5. Static analysis and review

Slither, Aderyn or similar analysers; compile with warnings addressed; manual review against the checklist; document roles, assumptions and known risks for auditors; consider bug bounties after launch.

## 6. Gas optimization (after correctness)

Pack storage variables, use `immutable`/`constant`, cache storage reads in memory, custom errors instead of revert strings, `calldata` for external array params, avoid unnecessary storage writes; never trade safety for small gas savings.

## 7. Deployment

Deploy scripts (`forge script`, Hardhat Ignition), testnets first (e.g. Sepolia), verify source on block explorers, use hardware wallets or multisigs (e.g. Safe) for admin keys, timelocks for sensitive upgrades, monitoring and an incident plan (pause functionality if appropriate).

## Output

Secure, commented Solidity code with events and custom errors, a vulnerability review of supplied contracts with severity and fixes, Foundry/Hardhat tests including fuzz and invariant tests, deployment steps for testnets, and an audit-readiness checklist.
