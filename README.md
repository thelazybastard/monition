# Monition

A simple CLI tool that tracks recurring subscriptions and notifies you of any due dates

## Installation

 - install uv on your system
 - install python on your system
 - clone this repository
 - cd into it

## Usage

add subscription:
```
uv run monition add streaming_site 
```

remove subscription:
```
uv run monition remove streaming_site
```

list all subscriptions:
```
uv run monition list
```

purge all subscriptions:
```
uv run monition purge
```

## Credits and Third Party Licenses

[uv](https://github.com/astral-sh/uv/blob/main/LICENSE-MIT)

[Python](https://www.python.org/)

[tabulate](https://github.com/astanin/python-tabulate/blob/master/LICENSE)

