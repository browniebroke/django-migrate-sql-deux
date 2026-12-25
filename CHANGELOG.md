# Changelog

<!-- version list -->

## v3.1.0 (2026-12-24)

### Bug Fixes

- Switch from mypy to ty for type checking and fix a few errors
  ([#432](https://github.com/browniebroke/django-migrate-sql-deux/pull/432),
  [`3d2c61b`](https://github.com/browniebroke/django-migrate-sql-deux/commit/3d2c61b34b64d28121be3587c0b1dcdfb7893c18))

### Features

- Remove old code left around for unsupported Django versions
  ([#431](https://github.com/browniebroke/django-migrate-sql-deux/pull/431),
  [`6ba5f99`](https://github.com/browniebroke/django-migrate-sql-deux/commit/6ba5f990eca61d7f1352b1622208c0c5a94a612d))


## v3.0.0 (2026-11-07)

### Features

- Drop support for Python 3.10
  ([#408](https://github.com/browniebroke/django-migrate-sql-deux/pull/408),
  [`4b466e5`](https://github.com/browniebroke/django-migrate-sql-deux/commit/4b466e58495e7c43606c7f9dfc0b43c7db4605f4))

### Testing

- Run tests using psycopg ([#376](https://github.com/browniebroke/django-migrate-sql-deux/pull/376),
  [`31c66ef`](https://github.com/browniebroke/django-migrate-sql-deux/commit/31c66efc13ce26d9d319a7292ba875aeb33328c9))


## v2.1.0 (2026-08-07)

### Features

- Add support for Python 3.15
  ([#363](https://github.com/browniebroke/django-migrate-sql-deux/pull/363),
  [`fd8ac4f`](https://github.com/browniebroke/django-migrate-sql-deux/commit/fd8ac4fdff91fd3c6c83c3c9ce130c2aa10d31b4))


## v2.0.0 (2026-07-26)

### Features

- Add Django 6.1 support ([#350](https://github.com/browniebroke/django-migrate-sql-deux/pull/350),
  [`509cf03`](https://github.com/browniebroke/django-migrate-sql-deux/commit/509cf03b9232a2d8afd318650550fe32cfce9a2f))

- Drop Django < 5.2 support
  ([#349](https://github.com/browniebroke/django-migrate-sql-deux/pull/349),
  [`71b1d27`](https://github.com/browniebroke/django-migrate-sql-deux/commit/71b1d27fd1e12295758abaaefeb523f8c4c2b853))


## v1.4.0 (2025-12-07)

### Features

- Add support for Django 6.0
  ([#166](https://github.com/browniebroke/django-migrate-sql-deux/pull/166),
  [`45b3da1`](https://github.com/browniebroke/django-migrate-sql-deux/commit/45b3da196d34f466478dff2450d6b5b8cc6826b2))


## v1.3.0 (2025-10-08)

### Features

- Apply `textwrap.dedent()` to SQL strings automatically
  ([#129](https://github.com/browniebroke/django-migrate-sql-deux/pull/129),
  [`eb58cd7`](https://github.com/browniebroke/django-migrate-sql-deux/commit/eb58cd74cf737389aa289f65dde2e86ee61fc729))


## v1.2.0 (2025-09-18)

### Features

- Add support for Python 3.14
  ([#112](https://github.com/browniebroke/django-migrate-sql-deux/pull/112),
  [`0a52d22`](https://github.com/browniebroke/django-migrate-sql-deux/commit/0a52d2293257ec288e2c1ef2647b9c68bfe247f0))

- Drop support for Python 3.9
  ([#111](https://github.com/browniebroke/django-migrate-sql-deux/pull/111),
  [`a920f24`](https://github.com/browniebroke/django-migrate-sql-deux/commit/a920f240e047af3337267601de7ce909cd409a16))


## v1.1.2 (2025-08-25)

### Bug Fixes

- Use SPDX expression for license
  ([#96](https://github.com/browniebroke/django-migrate-sql-deux/pull/96),
  [`02105fc`](https://github.com/browniebroke/django-migrate-sql-deux/commit/02105fc89c695eb3689f20f503d954cda280db77))

### Documentation

- Add BrutCZE as a contributor for bug, and ideas
  ([#61](https://github.com/browniebroke/django-migrate-sql-deux/pull/61),
  [`ffc11bd`](https://github.com/browniebroke/django-migrate-sql-deux/commit/ffc11bd6c079b363e7b64422838a9237a1f2880c))


## v1.1.1 (2025-06-18)

### Bug Fixes

- Add `migrate` command to pass system checks on Django 5.2
  ([#59](https://github.com/browniebroke/django-migrate-sql-deux/pull/59),
  [`b2eb676`](https://github.com/browniebroke/django-migrate-sql-deux/commit/b2eb6769382b26b711ceedf0d49e46193d0bf231))

### Refactoring

- Use iterable unpacking instead of concatenation
  ([`475ec6d`](https://github.com/browniebroke/django-migrate-sql-deux/commit/475ec6d2ab9e6a949e4506a20f677d0affe2860e))


## v1.1.0 (2025-04-14)

### Features

- Backport some changes to makemigrations command from Django
  ([`c1b4f13`](https://github.com/browniebroke/django-migrate-sql-deux/commit/c1b4f131ac53a2ce074b810f2aeac1653c89bada))

- Extract core command into a mixin
  ([`23cf182`](https://github.com/browniebroke/django-migrate-sql-deux/commit/23cf1823c99e1a21b54ac78e2c68782d3f4223a8))

This should make it easier to integrate with other reusable apps that provide a `makemigrations`
  command

- Leverage newly added autodetector command attribute on Django 5.2
  ([`733d74b`](https://github.com/browniebroke/django-migrate-sql-deux/commit/733d74b3feb8d9977aca0b9f61808f0d66a684aa))


## v1.0.1 (2025-04-14)

### Bug Fixes

- Run Ruff with unsafe fixes
  ([`45a85b2`](https://github.com/browniebroke/django-migrate-sql-deux/commit/45a85b253ba92f9da37645177b5668f908261fa2))

### Testing

- Tidy up and simplify test settings
  ([`affbd00`](https://github.com/browniebroke/django-migrate-sql-deux/commit/affbd00ae82cf90d2d46d9a75e9fa8f9c157caa8))


## v1.0.0 (2025-04-14)

### Bug Fixes

- Update PSR config to fix automated releases
  ([`5c77f58`](https://github.com/browniebroke/django-migrate-sql-deux/commit/5c77f58f673a1ed883b91f169a033285f7b81f00))

### Features

- Migrate to pyproject.toml
  ([`2d3c547`](https://github.com/browniebroke/django-migrate-sql-deux/commit/2d3c5476f72c67b9c49863fde6e3e53939ac0150))

BREAKING CHANGE: drop support for Django <4.2

### Refactoring

- Rename package to django_migrate_sql
  ([`c3bc1df`](https://github.com/browniebroke/django-migrate-sql-deux/commit/c3bc1df60e1c7580666f6978025391f2a279d3fd))

BREAKING CHANGE: rename package from `migrate_sql` to `django_migrate_sql` to follow Django reusable
  apps best practices

### Testing

- Re-organise test project
  ([`3417b0f`](https://github.com/browniebroke/django-migrate-sql-deux/commit/3417b0f6ae966fa4c89703facd04da09375fe2fa))

- Update tox file to run with uv
  ([`479a0af`](https://github.com/browniebroke/django-migrate-sql-deux/commit/479a0af2a294256980513a6e40cd1cc56ac3a52b))

### Breaking Changes

- Drop support for Django <4.2

- Rename package from `migrate_sql` to `django_migrate_sql` to follow Django reusable apps best
  practices


## v0.7.0 (2025-04-12)

### Features

- Add support for Django 4.1
  ([`53997f6`](https://github.com/browniebroke/django-migrate-sql-deux/commit/53997f65961c0f1b36d124432f496cbb1725e988))

- Add support for Django 4.2
  ([`a1599ec`](https://github.com/browniebroke/django-migrate-sql-deux/commit/a1599ec5e836140e2c1d035af29dcc604c63b6aa))

- Add support for Django 5.0
  ([`97faea1`](https://github.com/browniebroke/django-migrate-sql-deux/commit/97faea1a495638899a0ba05628c47cc9edba5824))

- Add support for Django 5.1
  ([`46bce08`](https://github.com/browniebroke/django-migrate-sql-deux/commit/46bce08a4ae020015594645a42b100f8ca71db96))

- Add support for Django 5.2
  ([`dd49703`](https://github.com/browniebroke/django-migrate-sql-deux/commit/dd4970395d58099a77cb5eb5307a266c5ee61005))

- Add support for Python 3.11
  ([`aa4549c`](https://github.com/browniebroke/django-migrate-sql-deux/commit/aa4549caacce7a83db8ff9997f96d1163934eb18))

- Add support for Python 3.12
  ([`3c8472f`](https://github.com/browniebroke/django-migrate-sql-deux/commit/3c8472f24fbf06606a770b120beaa437e0d5070f))

- Add support for Python 3.13
  ([`22d9078`](https://github.com/browniebroke/django-migrate-sql-deux/commit/22d90784e179f885b87b617ffdcf46abbc9a1664))

- Drop support for Django <3.2
  ([`35e90d8`](https://github.com/browniebroke/django-migrate-sql-deux/commit/35e90d8f3911d25f03df7d3f13b4a1b667ddfe06))

- Drop support for Python <3.9
  ([`73252f3`](https://github.com/browniebroke/django-migrate-sql-deux/commit/73252f333b4b87c1f0586874039d74b523e88580))


## v0.6.0 (2025-04-11)

### Bug Fixes

- Add missing long_description_content_type to setup call
  ([`eb96c57`](https://github.com/browniebroke/django-migrate-sql-deux/commit/eb96c57f29deb26fa98645abb0f9ca2f6f66abe2))

### Features

- Add support for Django 3.1
  ([`f9ad68e`](https://github.com/browniebroke/django-migrate-sql-deux/commit/f9ad68e1ed30da2f2b583a2bac953a3ff43c878b))

- Add support for Django 3.2
  ([`660e924`](https://github.com/browniebroke/django-migrate-sql-deux/commit/660e924a999244529964646388014fef78148226))

- Add support for Django 4.0
  ([`73c3743`](https://github.com/browniebroke/django-migrate-sql-deux/commit/73c374364745d957d60973d2e7c33cce3b12915b))

- Add support for Python 3.10
  ([`0e8ac4d`](https://github.com/browniebroke/django-migrate-sql-deux/commit/0e8ac4ddb42325f13eb4366f569eb376a7fa652a))

- Add support for Python 3.8 and 3.9
  ([`e557917`](https://github.com/browniebroke/django-migrate-sql-deux/commit/e557917ceb37a91d260a367b56408dd62df9f5c4))


## v0.5.3 (2025-04-11)

### Bug Fixes

- Update project URL and update README
  ([#6](https://github.com/browniebroke/django-migrate-sql-deux/pull/6),
  [`1d41ba8`](https://github.com/browniebroke/django-migrate-sql-deux/commit/1d41ba8e14fa1929ce656de44b12b1458b0ebeeb))


## v0.5.2 (2025-04-11)

### Bug Fixes

- Add build command to fix automatic release
  ([#5](https://github.com/browniebroke/django-migrate-sql-deux/pull/5),
  [`9568a7f`](https://github.com/browniebroke/django-migrate-sql-deux/commit/9568a7f499ad6e3733d2249c9f7da0fefd986e38))


## v0.5.1 (2025-04-11)

### Bug Fixes

- Migrate CI to GitHub actions and automate release using Python Semantic Release
  ([#4](https://github.com/browniebroke/django-migrate-sql-deux/pull/4),
  [`5cab3bf`](https://github.com/browniebroke/django-migrate-sql-deux/commit/5cab3bf94d3df000d8140f1da108117d0e2ded69))


## v0.5.0 (2020-03-31)

### Features

- Drop support for Django 2.0

### Bugfixes

- Disable translations while making migrations

## v0.4.0 (2020-03-27)

### Features

- Add support for Django 3.0

### Clean-up

- Cleanup Python 2 future imports
- Remove django.utils.six import
