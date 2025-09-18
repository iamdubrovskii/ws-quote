# WebSocket Quotes

## Description

Asynchronous server that is sending current price of assets to subscribed clients
through websockets.

Web page for manual testing: [localhost:8080](http://localhost:8080)

Tech used: FastApi, SqlAlchemy, Alembic, PostgreSQL, Redis, Docker, Poetry, Pytest

*Note: Redis is used to broadcast fresh quotes to multiple FastApi workers.*


## Launch Instructions

- Run service:
```shell
make run
```

- Down service:
```shell
make down
```

- Test service *(warning: poetry package installation)*:
```shell
make test
```
