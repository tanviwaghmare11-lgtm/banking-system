# Python Banking System
A menu-driven banking program built with Object-Oriented Programming.

## Features
- Create Savings or Current accounts
- Deposit and withdraw
- Transaction history

## Class diagram
```mermaid
classDiagram
    Account <|-- SavingsAccount
    Account <|-- CurrentAccount
    Bank "1" o-- "*" Account
    class Account {
        <<abstract>>
        +number
        +owner
        #_balance
        #_history
        +balance
        +deposit(amount)
        +withdraw(amount)
        +show_history()
        +withdraw_limit()*
    }
    class SavingsAccount {
        +MIN_BALANCE
        +withdraw_limit()
    }
    class CurrentAccount {
        +OVERDRAFT
        +withdraw_limit()
    }
    class Bank {
        +create_account(owner, kind)
        +find(number)
    }
```

## OOP design
- **Encapsulation:** balance and history are protected; they change through methods.
- **Inheritance:** both account types inherit from `Account`.
- **Polymorphism:** each type has it