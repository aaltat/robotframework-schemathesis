# CHANGELOG

<!-- version list -->

## v3.1.4 (2026-12-15)

### Bug Fixes

- Report operations that yield no test case and stop negative mode from crashing robot
  ([`57c854f`](https://github.com/aaltat/robotframework-schemathesis/commit/57c854f970955fe37c83150236fb8ba4ef517249))

### Chores

- **deps**: Bump schemathesis from 4.35.2 to 4.35.3
  ([`581015a`](https://github.com/aaltat/robotframework-schemathesis/commit/581015a5ddf77b29165b4c042fc17c3322d73b09))

- **deps-dev**: Bump robotframework-robocop from 9.5.0 to 9.5.1
  ([`7b2cc71`](https://github.com/aaltat/robotframework-schemathesis/commit/7b2cc719419461191ef23f2f8d74ab5daa5be9ce))

- **deps-dev**: Bump ruff from 0.17.6 to 0.17.7
  ([`6ece7be`](https://github.com/aaltat/robotframework-schemathesis/commit/6ece7be63c5dcf6f2d4a3a86748e2b670efc5649))


## v3.1.3 (2026-12-11)

### Bug Fixes

- Fail the template test with the schema loading or generation error
  ([`d2094a5`](https://github.com/aaltat/robotframework-schemathesis/commit/d2094a5c091f95cf0e4330afda848d3fcf386f2a))

### Chores

- **deps**: Bump schemathesis from 4.34.4 to 4.35.0
  ([`55ebe4b`](https://github.com/aaltat/robotframework-schemathesis/commit/55ebe4b95e8f4a6d77f9c457c69d7d114b41877c))

- **deps**: Bump schemathesis from 4.35.0 to 4.35.2
  ([`d813f7b`](https://github.com/aaltat/robotframework-schemathesis/commit/d813f7b9ce7140836e6a5b3178b3c345e6388d53))


## v3.1.2 (2026-12-07)

### Bug Fixes

- Show the Schemathesis failure report as the test failure message
  ([`d2169e0`](https://github.com/aaltat/robotframework-schemathesis/commit/d2169e0b15477c3b701916a311b7de07af40c8c0))


## v3.1.1 (2026-12-07)

### Bug Fixes

- Convert the auth and case arguments to their declared types
  ([`3b18667`](https://github.com/aaltat/robotframework-schemathesis/commit/3b1866740c1d82624779d43eb1c3a2876ae7a394))


## v3.1.0 (2026-12-05)

### Bug Fixes

- Let the auth argument take precedence over [auth] in schemathesis.toml
  ([`30f0cfd`](https://github.com/aaltat/robotframework-schemathesis/commit/30f0cfdbe4c7ffa684e9bb2a3d077b86275697e4))

### Chores

- **deps**: Bump robotframework-datadriver from 1.11.2 to 1.12.0
  ([`dd9070b`](https://github.com/aaltat/robotframework-schemathesis/commit/dd9070b98d15ce9f2ed25df420fc758c15e5c4b9))

- **deps**: Bump schemathesis from 4.34.0 to 4.34.1
  ([`1b328a4`](https://github.com/aaltat/robotframework-schemathesis/commit/1b328a4f0d66e5137658e554f16cf88fd8691326))

- **deps**: Bump schemathesis from 4.34.1 to 4.34.2
  ([`eb24a3a`](https://github.com/aaltat/robotframework-schemathesis/commit/eb24a3aede74399f0d37bfccf008a287c56dc056))

- **deps**: Bump schemathesis from 4.34.2 to 4.34.4
  ([`1c38ecc`](https://github.com/aaltat/robotframework-schemathesis/commit/1c38ecc9630fb2dd4117d8e024406532ae9d56e2))

- **deps-dev**: Bump coverage from 7.17.4 to 7.17.5
  ([`60155be`](https://github.com/aaltat/robotframework-schemathesis/commit/60155bed6f586b0a95c3f094f2d04c314d38f4cc))

- **deps-dev**: Bump coverage from 7.17.5 to 7.18.0
  ([`e199b05`](https://github.com/aaltat/robotframework-schemathesis/commit/e199b0571820b1332361c3e902aa2f55ad79973d))

- **deps-dev**: Bump markdown from 3.11.3 to 3.11.4
  ([`941d6ae`](https://github.com/aaltat/robotframework-schemathesis/commit/941d6ae8549e4bd8e4814ee96bd342e2f48908ec))

- **deps-dev**: Bump robotframework-robocop from 9.4.0 to 9.5.0
  ([`c7828e2`](https://github.com/aaltat/robotframework-schemathesis/commit/c7828e2fa6b8a561264d29d72830cb01def58c72))

### Features

- Add a response argument to As cURL
  ([`c3d4541`](https://github.com/aaltat/robotframework-schemathesis/commit/c3d4541205ee74e2e7af0174d8cc50592ce28885))


## v3.0.1 (2026-11-26)

### Bug Fixes

- Mask credentials in the logged case argument by requiring schemathesis 4.34
  ([`8a48113`](https://github.com/aaltat/robotframework-schemathesis/commit/8a4811314a905b9f06d80c707a0ceaa027f6cc87))

### Chores

- **deps**: Bump dnspython from 2.8.0 to 2.9.0
  ([`dbf95b1`](https://github.com/aaltat/robotframework-schemathesis/commit/dbf95b16acb7730526e23b8d5583e762bb63f6c6))

- **deps**: Bump dnspython from 2.9.0 to 2.9.2
  ([`e6e290f`](https://github.com/aaltat/robotframework-schemathesis/commit/e6e290f645556075be98583a2ed616912db5c1f1))

- **deps**: Bump msgpack from 1.2.1 to 1.2.3
  ([`53df2fa`](https://github.com/aaltat/robotframework-schemathesis/commit/53df2fa09cff30b6bbf30b8d579a6f95b4698b79))

- **deps**: Bump robotframework from 7.5 to 7.5.1
  ([`3f3c19e`](https://github.com/aaltat/robotframework-schemathesis/commit/3f3c19ea983e5878dba2a4290551756146563f4e))

- **deps**: Bump schemathesis from 4.32.7 to 4.33.0
  ([`668713f`](https://github.com/aaltat/robotframework-schemathesis/commit/668713f785c9afa9236268c205d625a6e6e2d74e))

- **deps**: Bump schemathesis from 4.33.0 to 4.33.1
  ([`1bba605`](https://github.com/aaltat/robotframework-schemathesis/commit/1bba605b6fa3130c483d6f1e0050e4981485b654))

- **deps**: Bump schemathesis from 4.33.1 to 4.33.4
  ([`ae54c13`](https://github.com/aaltat/robotframework-schemathesis/commit/ae54c1384d07fc37865d51d16091a49ecd52126b))

- **deps**: Bump schemathesis from 4.33.4 to 4.34.0
  ([`f9965bd`](https://github.com/aaltat/robotframework-schemathesis/commit/f9965bd67a3431bcafc1841a8458afcb8c8a2e09))

- **deps-dev**: Bump coverage from 7.16.2 to 7.17.0
  ([`1106339`](https://github.com/aaltat/robotframework-schemathesis/commit/1106339e17311937ddc48bb9f30314d6b3545730))

- **deps-dev**: Bump coverage from 7.17.0 to 7.17.1
  ([`96ceefd`](https://github.com/aaltat/robotframework-schemathesis/commit/96ceefd85f41f366128e82f28b8e16566f23dd7f))

- **deps-dev**: Bump coverage from 7.17.1 to 7.17.2
  ([`4f4225c`](https://github.com/aaltat/robotframework-schemathesis/commit/4f4225cdf2c120e1b458d8ac7450143d86b73fed))

- **deps-dev**: Bump coverage from 7.17.2 to 7.17.3
  ([`1ce383b`](https://github.com/aaltat/robotframework-schemathesis/commit/1ce383b04dcc4880c1359115ae459ec9de0a02ed))

- **deps-dev**: Bump coverage from 7.17.3 to 7.17.4
  ([`5bc4a17`](https://github.com/aaltat/robotframework-schemathesis/commit/5bc4a179404fdf1a4fe933a081ae46181c00e7ac))

- **deps-dev**: Bump markdown from 3.10.3 to 3.11.2
  ([`0a82233`](https://github.com/aaltat/robotframework-schemathesis/commit/0a822333ea0e42ebb56da3fb499af9a26105848c))

- **deps-dev**: Bump markdown from 3.11.2 to 3.11.3
  ([`dcd9af1`](https://github.com/aaltat/robotframework-schemathesis/commit/dcd9af16d17089d0ec4d81b990a3f029098da932))

- **deps-dev**: Bump mypy from 2.4.0 to 2.4.1
  ([`0529dac`](https://github.com/aaltat/robotframework-schemathesis/commit/0529daca11563357c0b60e418ddce95e1897bd5e))

- **deps-dev**: Bump pytest from 9.1.1 to 9.2.0
  ([`b23392a`](https://github.com/aaltat/robotframework-schemathesis/commit/b23392ab8b3bbffaa15c797ac9f99fb5bca0c40e))

- **deps-dev**: Bump robotframework-robocop from 9.1.2 to 9.2.0
  ([`a73ea7a`](https://github.com/aaltat/robotframework-schemathesis/commit/a73ea7aa4f2cb4ae6bd8aca27c2b9674a7e89f98))

- **deps-dev**: Bump robotframework-robocop from 9.2.0 to 9.3.0
  ([`61eb4a1`](https://github.com/aaltat/robotframework-schemathesis/commit/61eb4a10e6c42c7e3530625af23f10dd39696dad))

- **deps-dev**: Bump robotframework-robocop from 9.3.0 to 9.4.0
  ([`50f2b1a`](https://github.com/aaltat/robotframework-schemathesis/commit/50f2b1acbd3d384c9a7089c5fec99098cf84c00f))

- **deps-dev**: Bump ruff from 0.17.2 to 0.17.3
  ([`00dc75a`](https://github.com/aaltat/robotframework-schemathesis/commit/00dc75aaae4d19cf2455b22e18036f3d7cab54eb))

- **deps-dev**: Bump ruff from 0.17.3 to 0.17.4
  ([`8f4e25d`](https://github.com/aaltat/robotframework-schemathesis/commit/8f4e25da89964ed53e9f0c038f4c0e90ade78932))

- **deps-dev**: Bump ruff from 0.17.4 to 0.17.5
  ([`112e894`](https://github.com/aaltat/robotframework-schemathesis/commit/112e894ea0739e05b226c332fb3b9a0ee73f7d0f))

- **deps-dev**: Bump ruff from 0.17.5 to 0.17.6
  ([`ee14bb4`](https://github.com/aaltat/robotframework-schemathesis/commit/ee14bb4b852f1f72c3269893e75454fee0f066fd))

### Continuous Integration

- Measure coverage from acceptance tests
  ([`1ec595a`](https://github.com/aaltat/robotframework-schemathesis/commit/1ec595ae9e90c46d78ef6c0e92f708b0f51ef099))


## v3.0.0 (2026-10-30)

### Bug Fixes

- Keep the type of a sanitized body in the logs
  ([`b71ae32`](https://github.com/aaltat/robotframework-schemathesis/commit/b71ae32ebce1a2bca9e9a4319506b7ef1bb02acc))

### Chores

- **deps**: Bump certifi from 2026.7.22 to 2026.10.19
  ([`d87e307`](https://github.com/aaltat/robotframework-schemathesis/commit/d87e3079ecdc4682bbf8f7a2dc18e37c2858d218))

- **deps**: Bump graphql-core from 3.2.11 to 3.2.12
  ([`797969e`](https://github.com/aaltat/robotframework-schemathesis/commit/797969e69dc9cf8bfd4239259d454d247f3dce6e))

- **deps**: Bump schemathesis from 4.29.4 to 4.30.1
  ([`ab502a9`](https://github.com/aaltat/robotframework-schemathesis/commit/ab502a915327b725adf9bc2414a111888104097b))

- **deps**: Raise schemathesis floor to 4.32.7
  ([`fdbaab8`](https://github.com/aaltat/robotframework-schemathesis/commit/fdbaab874a6aec385e79f801ae4733da64090b7f))

- **deps-dev**: Bump robotframework-robocop from 9.1.0 to 9.1.2
  ([`94189f6`](https://github.com/aaltat/robotframework-schemathesis/commit/94189f64524d602a7838846dbae6da2a4f7376f5))

- **deps-dev**: Bump ruff from 0.16.10 to 0.17.0
  ([`1d0802b`](https://github.com/aaltat/robotframework-schemathesis/commit/1d0802b78d0d0d148ae2f73eda1002f6e0bc918e))

- **deps-dev**: Bump ruff from 0.17.0 to 0.17.1
  ([`7307dbd`](https://github.com/aaltat/robotframework-schemathesis/commit/7307dbda60aba9d698161e20540409010c89608a))

- **deps-dev**: Bump ruff from 0.17.1 to 0.17.2
  ([`6253099`](https://github.com/aaltat/robotframework-schemathesis/commit/62530991ef6e91204d18548f9e378ddf34c6f503))

### Features

- Require Python 3.11 or newer
  ([`86e36b1`](https://github.com/aaltat/robotframework-schemathesis/commit/86e36b1b91bd2970e8c61a43b051696f38de93a2))

### Refactoring

- Import auth and hook extensions in one place before schema load
  ([`e5eed23`](https://github.com/aaltat/robotframework-schemathesis/commit/e5eed23122e5dc054f7dc327f31d5add4c86a5f9))

### Testing

- Prove that a Schemathesis check failure fails a Robot test
  ([`cbf2472`](https://github.com/aaltat/robotframework-schemathesis/commit/cbf2472dcec135a283d660b4febe52861665be1f))

- Prove that an auth provider's Case._auth reaches the server
  ([`4de7b4a`](https://github.com/aaltat/robotframework-schemathesis/commit/4de7b4ab4563b7ae24c632ac2e6197d1e253bca7))

### Breaking Changes

- Python 3.10 is no longer supported.


## v2.8.2 (2026-10-11)

### Bug Fixes

- Import hooks before loading the schema
  ([`28c44aa`](https://github.com/aaltat/robotframework-schemathesis/commit/28c44aa2ccb6bff739c774b81ea3db2fdf1566e8))

- Quote atest-lib arguments so suite names with spaces work
  ([`468bc92`](https://github.com/aaltat/robotframework-schemathesis/commit/468bc929d15214b8a833b5d9ad9824cba581dac1))

### Testing

- Add tls_verify acceptance tests against a self-signed HTTPS test app
  ([`b6d01dc`](https://github.com/aaltat/robotframework-schemathesis/commit/b6d01dc4e59ae8e98e725776b2e2e4e90fa42bdc))


## v2.8.1 (2026-10-11)

### Bug Fixes

- Apply tls_verify when downloading the schema from url
  ([`567d062`](https://github.com/aaltat/robotframework-schemathesis/commit/567d062628987096e6c4b30ad3712cc1b7eea938))


## v2.8.0 (2026-10-11)

### Chores

- **deps**: Bump schemathesis from 4.29.2 to 4.29.3
  ([`6243cdf`](https://github.com/aaltat/robotframework-schemathesis/commit/6243cdf773dd3fcbdbf9d945aed7ffffc695da23))

- **deps**: Bump schemathesis from 4.29.3 to 4.29.4
  ([`640840c`](https://github.com/aaltat/robotframework-schemathesis/commit/640840c628ded289ad3a15dbf72dcb2d58bf0424))

### Features

- Add tls_verify library argument
  ([`20dcde9`](https://github.com/aaltat/robotframework-schemathesis/commit/20dcde90d45e515863d85e5d86474e9cea833f58))


## v2.7.1 (2026-10-08)

### Bug Fixes

- Send Validate Response checks to the server that answered
  ([`84f830f`](https://github.com/aaltat/robotframework-schemathesis/commit/84f830fcee9469d8bf7aef20cda1312ec1f53631))

### Chores

- Lint atest
  ([`9222be2`](https://github.com/aaltat/robotframework-schemathesis/commit/9222be2eb018531d8afa76567cd4e7e1bc82c1ae))

- RF 7.5 is out
  ([`d702d81`](https://github.com/aaltat/robotframework-schemathesis/commit/d702d81be4f74cc5171a2020106c04317064335f))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`9ea262d`](https://github.com/aaltat/robotframework-schemathesis/commit/9ea262d33dcff2e3adab694cf816f3ce1b335456))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`c8b90bd`](https://github.com/aaltat/robotframework-schemathesis/commit/c8b90bd6b9ba0978d339d6f73f01806f48281351))

- **deps**: Bump robotframework from 7.4.2 to 7.5
  ([`d30f2b2`](https://github.com/aaltat/robotframework-schemathesis/commit/d30f2b2e90333f88766f6c9ded6dcac5c7cd5a40))

- **deps**: Bump schemathesis from 4.25.2 to 4.26.0
  ([`0dc961a`](https://github.com/aaltat/robotframework-schemathesis/commit/0dc961a6beeb4a7d0adff529a83651dad83ad0d9))

- **deps**: Bump schemathesis from 4.26.0 to 4.26.1
  ([`26a27e2`](https://github.com/aaltat/robotframework-schemathesis/commit/26a27e205d6f3526f3df240212ccc00f960a3d3c))

- **deps**: Bump schemathesis from 4.26.1 to 4.27.0
  ([`cd890e7`](https://github.com/aaltat/robotframework-schemathesis/commit/cd890e71ffb5f9bc4be1f60a78eb9aca14617daf))

- **deps**: Bump schemathesis from 4.27.0 to 4.27.1
  ([`8526bcb`](https://github.com/aaltat/robotframework-schemathesis/commit/8526bcb8df96255c0136f1ef4041d6b4ad620d8e))

- **deps**: Bump schemathesis from 4.27.1 to 4.27.2
  ([`c73ab23`](https://github.com/aaltat/robotframework-schemathesis/commit/c73ab23d6bda013e0857eb490993a15536ec796f))

- **deps**: Bump schemathesis from 4.27.2 to 4.27.4
  ([`08d342c`](https://github.com/aaltat/robotframework-schemathesis/commit/08d342c39f199f41e9bb87b51f2a0a8b3544ade5))

- **deps**: Bump schemathesis from 4.27.4 to 4.27.5
  ([`b007a13`](https://github.com/aaltat/robotframework-schemathesis/commit/b007a1351af1617e47c09e47e4081fb31f439cc4))

- **deps**: Bump schemathesis from 4.27.5 to 4.28.0
  ([`98228fa`](https://github.com/aaltat/robotframework-schemathesis/commit/98228fa0eaba26e6c0b0153ec20c86c16a69660e))

- **deps**: Bump schemathesis from 4.28.0 to 4.29.0
  ([`131ef51`](https://github.com/aaltat/robotframework-schemathesis/commit/131ef511cc86ddc1e249b76882fd3827535c8322))

- **deps**: Bump schemathesis from 4.29.0 to 4.29.1
  ([`9d41563`](https://github.com/aaltat/robotframework-schemathesis/commit/9d41563b61e9c14d9d21058f8972575fa8887cd2))

- **deps**: Bump schemathesis from 4.29.1 to 4.29.2
  ([`a3c47f4`](https://github.com/aaltat/robotframework-schemathesis/commit/a3c47f487b27f3a40f7a4fbe43590d48454fd6ea))

- **deps**: Bump urllib3 from 2.7.0 to 2.8.0
  ([`6f19024`](https://github.com/aaltat/robotframework-schemathesis/commit/6f190248a8c6134cd5ea311a722e48783bb37c20))

- **deps**: Bump werkzeug from 3.1.8 to 3.1.9
  ([`89630d3`](https://github.com/aaltat/robotframework-schemathesis/commit/89630d39092f5fd3d42ce2601d0ee5fb2042add1))

- **deps-dev**: Bump coverage from 7.15.4 to 7.16.0
  ([`970f67f`](https://github.com/aaltat/robotframework-schemathesis/commit/970f67f8f6aa705002b016d613f204d9098cfd4e))

- **deps-dev**: Bump coverage from 7.16.0 to 7.16.1
  ([`a66c2e6`](https://github.com/aaltat/robotframework-schemathesis/commit/a66c2e61380f225bda4d0f00805c8aa4b543719b))

- **deps-dev**: Bump coverage from 7.16.1 to 7.16.2
  ([`e417e27`](https://github.com/aaltat/robotframework-schemathesis/commit/e417e2727f710f1585971f83482a6b6d0aa8006e))

- **deps-dev**: Bump mypy from 2.3.1 to 2.4.0
  ([`dde04ad`](https://github.com/aaltat/robotframework-schemathesis/commit/dde04adb260bb7decc4e87f7592dbeeb12f609c7))

- **deps-dev**: Bump robotframework-robocop from 8.8.0 to 9.0.0
  ([`d817e9b`](https://github.com/aaltat/robotframework-schemathesis/commit/d817e9bfaa38cb0ec2d2684acced83d542208064))

- **deps-dev**: Bump robotframework-robocop from 9.0.0 to 9.1.0
  ([`93aabc0`](https://github.com/aaltat/robotframework-schemathesis/commit/93aabc00790bf9930c2a6ced6e9c957231121caf))

- **deps-dev**: Bump ruff from 0.16.4 to 0.16.5
  ([`a3997e1`](https://github.com/aaltat/robotframework-schemathesis/commit/a3997e1274500006bc405a0be2734516f10a3eb3))

- **deps-dev**: Bump ruff from 0.16.5 to 0.16.6
  ([`84d1417`](https://github.com/aaltat/robotframework-schemathesis/commit/84d14173c303772c32877eff131de04eac162b40))

- **deps-dev**: Bump ruff from 0.16.6 to 0.16.7
  ([`d00f06d`](https://github.com/aaltat/robotframework-schemathesis/commit/d00f06d0e4e78ee19f6656ff19b4bb690425f050))

- **deps-dev**: Bump ruff from 0.16.7 to 0.16.8
  ([`9b10e3c`](https://github.com/aaltat/robotframework-schemathesis/commit/9b10e3c5cc9a3688698180908b3a78ad030cfeba))

- **deps-dev**: Bump ruff from 0.16.8 to 0.16.9
  ([`35a068b`](https://github.com/aaltat/robotframework-schemathesis/commit/35a068b0abd81ffdcfe2648d46d3e3031c5c9e73))

- **deps-dev**: Bump ruff from 0.16.9 to 0.16.10
  ([`83fd455`](https://github.com/aaltat/robotframework-schemathesis/commit/83fd45500fba41e0660474504941d950d111ef12))


## v2.7.0 (2026-08-28)

### Chores

- **deps**: Bump schemathesis from 4.25.0 to 4.25.2
  ([`7c2bace`](https://github.com/aaltat/robotframework-schemathesis/commit/7c2bace1166987278d9da66ab176aab0e2089138))

- **deps-dev**: Bump ruff from 0.16.3 to 0.16.4
  ([`7d04cd4`](https://github.com/aaltat/robotframework-schemathesis/commit/7d04cd48652889609d3c1bee9e7a5134b074928b))

### Features

- Log the request and the response at INFO level
  ([`f5bf59b`](https://github.com/aaltat/robotframework-schemathesis/commit/f5bf59b531cb291dd2c1d4d9102bd8f56398dfe3))


## v2.6.0 (2026-08-22)

### Bug Fixes

- Fail the run when no test cases are generated
  ([`7b89757`](https://github.com/aaltat/robotframework-schemathesis/commit/7b89757f900a5d896fbbc92c175f3cad99f50c7b))

- Only pass auth to Schemathesis when it is set
  ([`8e1ac95`](https://github.com/aaltat/robotframework-schemathesis/commit/8e1ac9553ae6ec2ec124153fc67cea8a149246ff))

- Sanitize credentials in log messages
  ([`3fddebc`](https://github.com/aaltat/robotframework-schemathesis/commit/3fddebc7041b2d747269da0637903d287940b60b))

- Sanitize credentials in the logged request body
  ([`d34c732`](https://github.com/aaltat/robotframework-schemathesis/commit/d34c732684d26620b9cd406bc40ff8cae4b94bc1))

- Stop reporting a misleading count of unparsed operations
  ([`178820d`](https://github.com/aaltat/robotframework-schemathesis/commit/178820d0e22d0a518d0ec5b1b46637864360aed9))

### Chores

- To see different libdoc styles
  ([`984b00a`](https://github.com/aaltat/robotframework-schemathesis/commit/984b00a830b26e746695a0e900e7844dea1ff0f0))

- **deps**: Bump EndBug/add-and-commit from 10 to 11
  ([`b98527c`](https://github.com/aaltat/robotframework-schemathesis/commit/b98527c036b0ead771d7eb8aee73490e9685e066))

- **deps-dev**: Bump coverage from 7.15.2 to 7.15.3
  ([`6bfd5a0`](https://github.com/aaltat/robotframework-schemathesis/commit/6bfd5a0c008fc5360d74860d97e5aa8309ae1a1e))

- **deps-dev**: Bump coverage from 7.15.3 to 7.15.4
  ([`70021bd`](https://github.com/aaltat/robotframework-schemathesis/commit/70021bdf798332583e9ad651463cd74b88825e21))

- **deps-dev**: Bump markdown from 3.10.2 to 3.10.3
  ([`6e6f8ed`](https://github.com/aaltat/robotframework-schemathesis/commit/6e6f8ed488c47b16c81b1917f9e341be9aa1f745))

- **deps-dev**: Bump mypy from 2.3.0 to 2.3.1
  ([`5708d52`](https://github.com/aaltat/robotframework-schemathesis/commit/5708d5211eab9864c342e8134c029b61190a367a))

- **deps-dev**: Bump robotframework-robocop from 8.3.2 to 8.5.0
  ([`726b95f`](https://github.com/aaltat/robotframework-schemathesis/commit/726b95f2c61838fb639d44ce630f8a4c519780ba))

- **deps-dev**: Bump robotframework-robocop from 8.5.0 to 8.6.0
  ([`634277d`](https://github.com/aaltat/robotframework-schemathesis/commit/634277dc6f786040b86a6088ad8c3390b15f43d4))

- **deps-dev**: Bump robotframework-robocop from 8.6.0 to 8.8.0
  ([`9e95107`](https://github.com/aaltat/robotframework-schemathesis/commit/9e951075a7e5f16848a952a78e85a0d5387ce7db))

- **deps-dev**: Bump ruff from 0.16.0 to 0.16.1
  ([`f8a4e61`](https://github.com/aaltat/robotframework-schemathesis/commit/f8a4e61e9fbeef017c567a5a243147559eb26d37))

- **deps-dev**: Bump ruff from 0.16.1 to 0.16.2
  ([`69322c3`](https://github.com/aaltat/robotframework-schemathesis/commit/69322c3f0a8f5de85458535df4fb215727985695))

- **deps-dev**: Bump ruff from 0.16.2 to 0.16.3
  ([`8e19990`](https://github.com/aaltat/robotframework-schemathesis/commit/8e199906f1b1aa5a418799d6c32256133b42a790))

### Documentation

- Add ADR and glossary for strict mode
  ([`76095d1`](https://github.com/aaltat/robotframework-schemathesis/commit/76095d10e9bfdcac26d41832e7773d110e8c01a9))

- Correct max_examples default value in documentation
  ([`7a9f8e6`](https://github.com/aaltat/robotframework-schemathesis/commit/7a9f8e67a361ae213d33921775000f99cc399d54))

- Recreate libdoc docs with rf 7.5b2
  ([`83b6b80`](https://github.com/aaltat/robotframework-schemathesis/commit/83b6b80ce94b48a6c6d1867599f29e2a368c8a01))

- Recreate libdoc version docs with rf 7.5b2
  ([`ced254d`](https://github.com/aaltat/robotframework-schemathesis/commit/ced254de9a0826421e452a7d6eba94a87ff98e80))

### Features

- Add strict argument to fail on operations that cannot be parsed
  ([`e1ffa4a`](https://github.com/aaltat/robotframework-schemathesis/commit/e1ffa4a4c8dfbb0a3c480dc8ff5aa98c258dfa9a))

- Update schemathesis>=4.25.0
  ([`ffc496c`](https://github.com/aaltat/robotframework-schemathesis/commit/ffc496c5ad67d7250b72b88b5655128a62b7cac0))

### Testing

- Escape the square brackets in the sanitized log expectations
  ([`60df310`](https://github.com/aaltat/robotframework-schemathesis/commit/60df3109e0ec76f8cd9f597b2b3349a1b5233f2a))

- Move downloaded test app schema under specs/test-app
  ([`9f6d602`](https://github.com/aaltat/robotframework-schemathesis/commit/9f6d60203c3bb16b5977bb2f5ad0af7145267133))

- Stop expecting a fixed property order in generated bodies
  ([`2e05ea9`](https://github.com/aaltat/robotframework-schemathesis/commit/2e05ea9fd99d1bb77bc9e88762f1e745bf0e2447))


## v2.5.0 (2026-07-26)

### Bug Fixes

- Bump schemathesis to 4.24.3
  ([`69a9a6b`](https://github.com/aaltat/robotframework-schemathesis/commit/69a9a6b914c3f4d1a27599c4154203d3e5ca2b67))

### Chores

- Update dev deps
  ([`33db65b`](https://github.com/aaltat/robotframework-schemathesis/commit/33db65b02a422ba629b8ab39a517c3a96912dd61))

- **deps**: Bump actions/checkout from 6 to 7
  ([`6b433e8`](https://github.com/aaltat/robotframework-schemathesis/commit/6b433e838faa54c2a0ad06a60c65377c7d5d4614))

- **deps**: Bump actions/setup-python from 6 to 7
  ([`f27c946`](https://github.com/aaltat/robotframework-schemathesis/commit/f27c946e47aa510b2d84fb76943cc499d7b275fc))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`083fd99`](https://github.com/aaltat/robotframework-schemathesis/commit/083fd999735e3fb8dd79f1966e41f55fee58febd))

- **deps**: Bump schemathesis from 4.21.10 to 4.22.0
  ([`9dc1840`](https://github.com/aaltat/robotframework-schemathesis/commit/9dc1840abbb21a5f07b4dde65eae7242b0fc9a75))

- **deps**: Bump schemathesis from 4.22.0 to 4.22.2
  ([`0405bba`](https://github.com/aaltat/robotframework-schemathesis/commit/0405bba3f1b3fbcab97ccdb05c9b51296441617c))

- **deps**: Bump schemathesis from 4.22.2 to 4.22.3
  ([`f815e70`](https://github.com/aaltat/robotframework-schemathesis/commit/f815e70540374e9a95edb593c297a2ba1c638fbb))

- **deps**: Bump schemathesis from 4.22.3 to 4.22.4
  ([`f58da5e`](https://github.com/aaltat/robotframework-schemathesis/commit/f58da5e50cceee132b1c95fa69ab0bc074a1d014))

- **deps**: Bump schemathesis from 4.23.0 to 4.24.0
  ([`86717a1`](https://github.com/aaltat/robotframework-schemathesis/commit/86717a1d18c296ba44183bf5ec6546640a3fb473))

- **deps**: Bump schemathesis from 4.24.0 to 4.24.1
  ([`3ce8ae3`](https://github.com/aaltat/robotframework-schemathesis/commit/3ce8ae347b64fbcac07261fe8ff9ab25225e8006))

- **deps**: Bump schemathesis from 4.24.1 to 4.24.2
  ([`8c7a8bf`](https://github.com/aaltat/robotframework-schemathesis/commit/8c7a8bf55920deb8c9ba9406a0a2225aa47adb3e))

- **deps-dev**: Bump coverage from 7.14.1 to 7.14.3
  ([`73f1272`](https://github.com/aaltat/robotframework-schemathesis/commit/73f12724e4cc85f92a955f7ffdb0b6211efefae9))

- **deps-dev**: Bump coverage from 7.14.3 to 7.15.0
  ([`65f0b42`](https://github.com/aaltat/robotframework-schemathesis/commit/65f0b420938b717c24fcaa2b9e9de51b318bde0c))

- **deps-dev**: Bump coverage from 7.15.0 to 7.15.1
  ([`9e63d73`](https://github.com/aaltat/robotframework-schemathesis/commit/9e63d73f4411669cf9ec527c292c215041cda5da))

- **deps-dev**: Bump coverage from 7.15.1 to 7.15.2
  ([`763aee5`](https://github.com/aaltat/robotframework-schemathesis/commit/763aee53bcce76ce973894ac59fb8000d61a0ba4))

- **deps-dev**: Bump mypy from 2.1.0 to 2.2.0
  ([`dc1f4dd`](https://github.com/aaltat/robotframework-schemathesis/commit/dc1f4dd33137baeffa53a61cc08d1b2e27bef7cc))

- **deps-dev**: Bump mypy from 2.2.0 to 2.3.0
  ([`9cc75dc`](https://github.com/aaltat/robotframework-schemathesis/commit/9cc75dc0e6c46e79097cc0a9765cfa57758e99e4))

- **deps-dev**: Bump ruff from 0.15.18 to 0.15.19
  ([`b71de66`](https://github.com/aaltat/robotframework-schemathesis/commit/b71de666ae7a61bb4aa6e55bbc3c6163ceb277db))

- **deps-dev**: Bump ruff from 0.15.19 to 0.15.20
  ([`fce7dcd`](https://github.com/aaltat/robotframework-schemathesis/commit/fce7dcdc884f2993bd8ff7db20631ca624c8337c))

- **deps-dev**: Bump ruff from 0.15.20 to 0.15.21
  ([`ce8e441`](https://github.com/aaltat/robotframework-schemathesis/commit/ce8e441a7ffc07b67efc2ee22f43bd1242602406))

- **deps-dev**: Bump ruff from 0.15.22 to 0.16.0
  ([`fe2306f`](https://github.com/aaltat/robotframework-schemathesis/commit/fe2306fe5904d41ab750bb00875ef38d6ed99d48))

### Features

- Conver documentaiton to markdown style with RF 7.5
  ([`6991e5a`](https://github.com/aaltat/robotframework-schemathesis/commit/6991e5ab91a4dcc4312cf5316a43ae34f7d58acf))


## v2.4.0 (2026-06-20)

### Bug Fixes

- No force for msgpack
  ([`1632dab`](https://github.com/aaltat/robotframework-schemathesis/commit/1632daba3f06b291ea2403356dceff70c18caa07))

- Update deps
  ([`0a0f8e8`](https://github.com/aaltat/robotframework-schemathesis/commit/0a0f8e8c83dffc9800af184c5f37680fd84cbc0b))

- Update msgpack>=1.2.1 for security vuln
  ([`8abf275`](https://github.com/aaltat/robotframework-schemathesis/commit/8abf2758920cd137896bcd54fcaf577e252e902a))

### Chores

- Update dev deps
  ([`8ca72f3`](https://github.com/aaltat/robotframework-schemathesis/commit/8ca72f31f6f0462254d40a949e644715d555cdbc))

- **deps**: Bump idna from 3.11 to 3.15
  ([`c675f74`](https://github.com/aaltat/robotframework-schemathesis/commit/c675f74b7b715f1e411dda2ddaba891bf5dac167))

- **deps**: Bump msgpack from 1.1.2 to 1.2.1
  ([`02f54f8`](https://github.com/aaltat/robotframework-schemathesis/commit/02f54f8883c6c2d91b4b3a874f8745867f7af4b3))

- **deps**: Bump pydantic-settings from 2.12.0 to 2.14.2
  ([`a99da6a`](https://github.com/aaltat/robotframework-schemathesis/commit/a99da6a83074531ebca1380d29ec9dcac55f9bfe))

- **deps**: Bump python-multipart from 0.0.27 to 0.0.31
  ([`242a387`](https://github.com/aaltat/robotframework-schemathesis/commit/242a387ae3b77ff0c457e75629b7f131d0c0f858))

- **deps**: Bump robotframework-pythonlibcore from 4.5.0 to 4.6.0
  ([`cd7ae56`](https://github.com/aaltat/robotframework-schemathesis/commit/cd7ae566daff7d153830764c3a86d033a7c9435d))

- **deps**: Bump schemathesis from 4.18.0 to 4.18.3
  ([`0516593`](https://github.com/aaltat/robotframework-schemathesis/commit/05165932e6dfea76307ada1b0191555857f501f7))

- **deps**: Bump schemathesis from 4.18.3 to 4.18.4
  ([`a750cdd`](https://github.com/aaltat/robotframework-schemathesis/commit/a750cdd6a7486a054e596df9cbd2071ef2b6721a))

- **deps**: Bump schemathesis from 4.18.4 to 4.18.5
  ([`bd606cb`](https://github.com/aaltat/robotframework-schemathesis/commit/bd606cbbe1b1c088d5e0f0206bf765c1b0176573))

- **deps**: Bump schemathesis from 4.18.5 to 4.19.0
  ([`04901c5`](https://github.com/aaltat/robotframework-schemathesis/commit/04901c5b96f21fec4ed7399f1f938d5b41ba24d0))

- **deps**: Bump schemathesis from 4.19.0 to 4.20.0
  ([`df89930`](https://github.com/aaltat/robotframework-schemathesis/commit/df89930d6a8b6d938da19b8498e62e7eeb43e145))

- **deps**: Bump schemathesis from 4.20.0 to 4.20.1
  ([`c221daa`](https://github.com/aaltat/robotframework-schemathesis/commit/c221daae0a3d2f92ffd1b913f5a77ad6cd9e8b6c))

- **deps**: Bump schemathesis from 4.20.1 to 4.20.2
  ([`d6fe34c`](https://github.com/aaltat/robotframework-schemathesis/commit/d6fe34c1839014ac8840ba2662aab3eb1b20aa13))

- **deps**: Bump schemathesis from 4.20.2 to 4.20.3
  ([`d55d215`](https://github.com/aaltat/robotframework-schemathesis/commit/d55d215d6f89f1dc758e38a6c024daa1a59c8a84))

- **deps**: Bump schemathesis from 4.20.3 to 4.21.0
  ([`162d5a3`](https://github.com/aaltat/robotframework-schemathesis/commit/162d5a3bbeb51ab043416adc034c85842b5bf040))

- **deps**: Bump schemathesis from 4.21.0 to 4.21.1
  ([`888d470`](https://github.com/aaltat/robotframework-schemathesis/commit/888d4702e7d3f76932735b7f87d8383dd6ccd171))

- **deps**: Bump schemathesis from 4.21.1 to 4.21.4
  ([`50c6537`](https://github.com/aaltat/robotframework-schemathesis/commit/50c6537871bf2699347a783449edffadf7d7d672))

- **deps**: Bump schemathesis from 4.21.4 to 4.21.5
  ([`cd1932d`](https://github.com/aaltat/robotframework-schemathesis/commit/cd1932dbdbd6744dc0590500e5eeab51e838e17e))

- **deps**: Bump schemathesis from 4.21.5 to 4.21.7
  ([`88540c2`](https://github.com/aaltat/robotframework-schemathesis/commit/88540c226eb3658861bc0e9082c94a1c3acb2312))

- **deps**: Bump schemathesis from 4.21.7 to 4.21.8
  ([`2c84302`](https://github.com/aaltat/robotframework-schemathesis/commit/2c843029aa85a07007031e1309d2d8506b8bf7e7))

- **deps**: Bump schemathesis from 4.21.8 to 4.21.9
  ([`2d08163`](https://github.com/aaltat/robotframework-schemathesis/commit/2d081631f268dec4155614a8f4b0d0d56fad29f2))

- **deps**: Bump starlette from 0.49.3 to 1.0.1
  ([`3bf0c21`](https://github.com/aaltat/robotframework-schemathesis/commit/3bf0c21eaf4a311d0a411bd97d6ee733d5bdf652))

- **deps**: Bump starlette from 1.0.1 to 1.3.1
  ([`18cf79d`](https://github.com/aaltat/robotframework-schemathesis/commit/18cf79d68af234c8205e2f6300f3ddd70e87cb43))

- **deps-dev**: Bump coverage from 7.13.5 to 7.14.0
  ([`fd4b322`](https://github.com/aaltat/robotframework-schemathesis/commit/fd4b322524819b9b7a28ed4960059dd00f8f6cd1))

- **deps-dev**: Bump coverage from 7.14.0 to 7.14.1
  ([`7b5e9ef`](https://github.com/aaltat/robotframework-schemathesis/commit/7b5e9ef88d73bd0520aad1c914e3118844821076))

- **deps-dev**: Bump mypy from 2.0.0 to 2.1.0
  ([`1c334d3`](https://github.com/aaltat/robotframework-schemathesis/commit/1c334d3e5c702552d15ba60cdf9991e204f2ab37))

- **deps-dev**: Bump pytest from 9.0.3 to 9.1.0
  ([`848f34d`](https://github.com/aaltat/robotframework-schemathesis/commit/848f34d44148026a3b05d7c9e2af2f8b6dd17d4e))

- **deps-dev**: Bump pytest from 9.1.0 to 9.1.1
  ([`e684afb`](https://github.com/aaltat/robotframework-schemathesis/commit/e684afb5d17b346d4421dc90f0d836dbf501eb3e))

- **deps-dev**: Bump requests from 2.33.1 to 2.34.0
  ([`173f897`](https://github.com/aaltat/robotframework-schemathesis/commit/173f8976d2231aabeba94c45554235b4cda1b7e7))

- **deps-dev**: Bump requests from 2.34.0 to 2.34.1
  ([`9b46fff`](https://github.com/aaltat/robotframework-schemathesis/commit/9b46fff615745ef8d778efc47d46f8c9fd3c7d7c))

- **deps-dev**: Bump requests from 2.34.1 to 2.34.2
  ([`f118f54`](https://github.com/aaltat/robotframework-schemathesis/commit/f118f54456c6abb296d0b0693873196c38c38179))

- **deps-dev**: Bump robotframework-robocop from 8.2.10 to 8.2.11
  ([`47aa377`](https://github.com/aaltat/robotframework-schemathesis/commit/47aa37729f7bc86a4e00f0691a9aafca5902846b))

- **deps-dev**: Bump robotframework-robocop from 8.2.11 to 8.3.1
  ([`d4f6e7f`](https://github.com/aaltat/robotframework-schemathesis/commit/d4f6e7fd9337a063c942db10e17b547e92f583cf))

- **deps-dev**: Bump robotframework-robocop from 8.2.7 to 8.2.8
  ([`5141097`](https://github.com/aaltat/robotframework-schemathesis/commit/514109731c143db326a2cd054237579ff5d0f6cd))

- **deps-dev**: Bump robotframework-robocop from 8.2.8 to 8.2.9
  ([`3e078fb`](https://github.com/aaltat/robotframework-schemathesis/commit/3e078fb1d94372588280e3e8e44b4383860a43fe))

- **deps-dev**: Bump robotframework-robocop from 8.2.9 to 8.2.10
  ([`380625f`](https://github.com/aaltat/robotframework-schemathesis/commit/380625f82721d06c7d5725de9288b3273e4e1b62))

- **deps-dev**: Bump robotframework-robocop from 8.3.1 to 8.3.2
  ([`3e34de1`](https://github.com/aaltat/robotframework-schemathesis/commit/3e34de1f1f42f63096a4e529c039ecb5e142fd1c))

- **deps-dev**: Bump ruff from 0.15.12 to 0.15.13
  ([`0014a01`](https://github.com/aaltat/robotframework-schemathesis/commit/0014a0181bc40bf354dd578e65b63cbd98107058))

- **deps-dev**: Bump ruff from 0.15.13 to 0.15.14
  ([`966a1dc`](https://github.com/aaltat/robotframework-schemathesis/commit/966a1dc46667dd854a5f9a40fab53b3ebe68adad))

- **deps-dev**: Bump ruff from 0.15.14 to 0.15.15
  ([`696a1a8`](https://github.com/aaltat/robotframework-schemathesis/commit/696a1a814148cc9f861ac5bc43622a8f2df87b33))

- **deps-dev**: Bump ruff from 0.15.15 to 0.15.16
  ([`b88a832`](https://github.com/aaltat/robotframework-schemathesis/commit/b88a832e8d282a1985c0cc42ee4e3eaebc90479f))

- **deps-dev**: Bump ruff from 0.15.16 to 0.15.17
  ([`012e54b`](https://github.com/aaltat/robotframework-schemathesis/commit/012e54b83857f50409cf87e94ba4901da0589a20))

- **deps-dev**: Bump ruff from 0.15.17 to 0.15.18
  ([`11adc5c`](https://github.com/aaltat/robotframework-schemathesis/commit/11adc5c1138271275289fb739d06e0074016c899))

- **deps-dev**: Bump types-requests
  ([`cf45867`](https://github.com/aaltat/robotframework-schemathesis/commit/cf458675e1f6ab1fca88c47bb797a96dccb7c6e1))

- **deps-dev**: Bump types-requests
  ([`5a48108`](https://github.com/aaltat/robotframework-schemathesis/commit/5a48108536907d606e7b9b871137435d6dcd1e19))

### Features

- Declare pabot support
  ([`1b8a1a6`](https://github.com/aaltat/robotframework-schemathesis/commit/1b8a1a64eb15e2550e42069974f9331adc348b50))


## v2.3.3 (2026-05-11)

### Bug Fixes

- Raise schemathesis minimum version
  ([`5d99d8e`](https://github.com/aaltat/robotframework-schemathesis/commit/5d99d8e64a6f6a334480e3647f977871333a0f26))

### Chores

- **deps**: Bump python-multipart from 0.0.26 to 0.0.27
  ([`ec697db`](https://github.com/aaltat/robotframework-schemathesis/commit/ec697db87ed00102f815d27ea17d23320295829b))

- **deps**: Bump schemathesis from 4.17.0 to 4.18.0
  ([`5483560`](https://github.com/aaltat/robotframework-schemathesis/commit/54835600b9b20709867ce4351f679d1b727806bb))

- **deps**: Bump urllib3 from 2.6.3 to 2.7.0
  ([`4eede52`](https://github.com/aaltat/robotframework-schemathesis/commit/4eede52b8fc3cf95fefc7ea2fc7d81e6d0707f5d))

- **deps-dev**: Bump mypy from 1.20.2 to 2.0.0
  ([`ac0f2c3`](https://github.com/aaltat/robotframework-schemathesis/commit/ac0f2c3de3440cf377e0096fc7ff012169d604f2))

- **deps-dev**: Bump types-requests
  ([`8d5a7ce`](https://github.com/aaltat/robotframework-schemathesis/commit/8d5a7ce131e6ea2593f000a6135ddf5e7666dc1f))


## v2.3.2 (2026-05-05)

### Bug Fixes

- Raise minumun required schemathesis to 4.17.0
  ([`16cf771`](https://github.com/aaltat/robotframework-schemathesis/commit/16cf77148c487bc730815637bca2d315fe5622b1))

### Chores

- Update dev deps
  ([`ea6c233`](https://github.com/aaltat/robotframework-schemathesis/commit/ea6c23348f75faac138fe6ff3c22d6c421872414))

- **deps**: Bump EndBug/add-and-commit from 9 to 10
  ([`ed5396f`](https://github.com/aaltat/robotframework-schemathesis/commit/ed5396f9823c3fb0f3d2c29ab69a2bdc38c9ebd5))

- **deps**: Bump pygments from 2.19.2 to 2.20.0
  ([`9c63400`](https://github.com/aaltat/robotframework-schemathesis/commit/9c63400a081537be60f4214fc608f73742817324))

- **deps**: Bump python-dotenv from 1.2.1 to 1.2.2
  ([`23d1dcf`](https://github.com/aaltat/robotframework-schemathesis/commit/23d1dcfbb567bf2accb1968ef569dd167d8992fd))

- **deps**: Bump python-multipart from 0.0.22 to 0.0.26
  ([`1b6e20f`](https://github.com/aaltat/robotframework-schemathesis/commit/1b6e20f24b6a33e186df963bccf32fee45e0fa90))

- **deps**: Bump robotframework from 7.4.1 to 7.4.2
  ([`3449e2b`](https://github.com/aaltat/robotframework-schemathesis/commit/3449e2bda76072345a13316ea98cc0dfcb4d5d0d))

- **deps**: Bump schemathesis from 4.12.0 to 4.12.1
  ([`42b9860`](https://github.com/aaltat/robotframework-schemathesis/commit/42b9860312fa288d78b2fe887d11582e067f1816))

- **deps**: Bump schemathesis from 4.12.1 to 4.12.2
  ([`537aa69`](https://github.com/aaltat/robotframework-schemathesis/commit/537aa6925e2682d8fc3b186c376e89a25e6d378c))

- **deps**: Bump schemathesis from 4.12.2 to 4.13.0
  ([`aeab315`](https://github.com/aaltat/robotframework-schemathesis/commit/aeab315f4744876c35f6580ea8863ec1f10c066c))

- **deps**: Bump schemathesis from 4.13.0 to 4.14.1
  ([`571431a`](https://github.com/aaltat/robotframework-schemathesis/commit/571431a44f2a111ca2b66f47875f44f2ae2bbe69))

- **deps**: Bump schemathesis from 4.14.1 to 4.14.2
  ([`a7dad6a`](https://github.com/aaltat/robotframework-schemathesis/commit/a7dad6a01fd139124860e1ce35ecbf87aedbfe06))

- **deps**: Bump schemathesis from 4.14.2 to 4.14.3
  ([`eeaa57d`](https://github.com/aaltat/robotframework-schemathesis/commit/eeaa57d4ee33340f605163b934d66b90af66b421))

- **deps**: Bump schemathesis from 4.14.3 to 4.15.0
  ([`494d8fe`](https://github.com/aaltat/robotframework-schemathesis/commit/494d8feda10e2a3900d8653c9976ba39f19d6837))

- **deps**: Bump schemathesis from 4.15.0 to 4.15.1
  ([`4d694c1`](https://github.com/aaltat/robotframework-schemathesis/commit/4d694c1f30938121b6f529b4a81245f03f4f2fdb))

- **deps**: Bump schemathesis from 4.15.1 to 4.15.2
  ([`a448d68`](https://github.com/aaltat/robotframework-schemathesis/commit/a448d68d8580cf853ee86c6bcc399b35e62f0526))

- **deps**: Bump schemathesis from 4.15.2 to 4.16.1
  ([`ec57ab5`](https://github.com/aaltat/robotframework-schemathesis/commit/ec57ab54ed9ab0e7da2d35166d7d603ec09d28bb))

- **deps**: Bump schemathesis from 4.16.1 to 4.17.0
  ([`d9156f7`](https://github.com/aaltat/robotframework-schemathesis/commit/d9156f71b34f621452811aa647f5de409957db5c))

- **deps-dev**: Bump coverage from 7.13.4 to 7.13.5
  ([`b5033b8`](https://github.com/aaltat/robotframework-schemathesis/commit/b5033b8f6854810a17d6a018065ee4b9215d41ef))

- **deps-dev**: Bump invoke from 2.2.1 to 3.0.1
  ([`25a6488`](https://github.com/aaltat/robotframework-schemathesis/commit/25a6488f982ce95466e5fc0e15fec45dcc63a59b))

- **deps-dev**: Bump invoke from 3.0.1 to 3.0.3
  ([`7c9b8ad`](https://github.com/aaltat/robotframework-schemathesis/commit/7c9b8ad88845e59dc2d74687da362199f2aa4089))

- **deps-dev**: Bump mypy from 1.19.1 to 1.20.0
  ([`1c48377`](https://github.com/aaltat/robotframework-schemathesis/commit/1c483770c879f0bfa9d7583048f60dd2519a3369))

- **deps-dev**: Bump mypy from 1.20.0 to 1.20.1
  ([`2b0eafc`](https://github.com/aaltat/robotframework-schemathesis/commit/2b0eafc871480f020771cea71fa54b610079f8c2))

- **deps-dev**: Bump mypy from 1.20.1 to 1.20.2
  ([`3568680`](https://github.com/aaltat/robotframework-schemathesis/commit/3568680988c3b9502485315e41ed39d2c658f679))

- **deps-dev**: Bump pytest from 9.0.2 to 9.0.3
  ([`e123046`](https://github.com/aaltat/robotframework-schemathesis/commit/e12304651aab3277144ec167a6bd19d859edc028))

- **deps-dev**: Bump requests from 2.32.5 to 2.33.0
  ([`29d6ec5`](https://github.com/aaltat/robotframework-schemathesis/commit/29d6ec56044f9de95029e5a8f7bfdee513faced0))

- **deps-dev**: Bump requests from 2.33.0 to 2.33.1
  ([`21c6907`](https://github.com/aaltat/robotframework-schemathesis/commit/21c6907e679a274e74f785d3d2c13512e9df485b))

- **deps-dev**: Bump robotframework-robocop from 8.2.2 to 8.2.3
  ([`285802d`](https://github.com/aaltat/robotframework-schemathesis/commit/285802dd91f51182027cd24b90c5fd216407053e))

- **deps-dev**: Bump robotframework-robocop from 8.2.3 to 8.2.4
  ([`fc21335`](https://github.com/aaltat/robotframework-schemathesis/commit/fc213353307f9fe1d2130c4d2c613a515b43f32f))

- **deps-dev**: Bump robotframework-robocop from 8.2.4 to 8.2.5
  ([`874f7ac`](https://github.com/aaltat/robotframework-schemathesis/commit/874f7ac887306fec5ace744a371e1def94619759))

- **deps-dev**: Bump robotframework-robocop from 8.2.5 to 8.2.6
  ([`3a95446`](https://github.com/aaltat/robotframework-schemathesis/commit/3a95446a3eb3c17f8dd35b577709ea517956cac3))

- **deps-dev**: Bump robotframework-robocop from 8.2.6 to 8.2.7
  ([`309e67f`](https://github.com/aaltat/robotframework-schemathesis/commit/309e67f7e3b65e3136b6503f44bc1f4db72ea903))

- **deps-dev**: Bump ruff from 0.15.10 to 0.15.11
  ([`a3a6356`](https://github.com/aaltat/robotframework-schemathesis/commit/a3a63564029925a06e053a2a3217bc2cdb62c886))

- **deps-dev**: Bump ruff from 0.15.11 to 0.15.12
  ([`cde9c70`](https://github.com/aaltat/robotframework-schemathesis/commit/cde9c70346dc4bbf2bf9bc5d34b4f1b476298ad0))

- **deps-dev**: Bump ruff from 0.15.6 to 0.15.7
  ([`cd3c7ba`](https://github.com/aaltat/robotframework-schemathesis/commit/cd3c7baf5be2d102c5d2bf955ee3905d7a7b9c3d))

- **deps-dev**: Bump ruff from 0.15.7 to 0.15.8
  ([`e8fac66`](https://github.com/aaltat/robotframework-schemathesis/commit/e8fac66090565dc1fd3e1b4475931557016bd30c))

- **deps-dev**: Bump ruff from 0.15.8 to 0.15.9
  ([`f8275a4`](https://github.com/aaltat/robotframework-schemathesis/commit/f8275a445f203f3a2aa80a9a9c4bbf5ec6cdeda4))

- **deps-dev**: Bump ruff from 0.15.9 to 0.15.10
  ([`a1a83d0`](https://github.com/aaltat/robotframework-schemathesis/commit/a1a83d046b35a6468d969033b7b6d10908a22f8e))

- **deps-dev**: Bump types-requests
  ([`3f82181`](https://github.com/aaltat/robotframework-schemathesis/commit/3f8218119db0ab09916cef5bd500f5223b2869a8))

- **deps-dev**: Bump types-requests
  ([`a0dba03`](https://github.com/aaltat/robotframework-schemathesis/commit/a0dba03dfc46b7d5dcf0eb0c0fe9eb6db2a62fbc))

- **deps-dev**: Bump types-requests
  ([`3ceae75`](https://github.com/aaltat/robotframework-schemathesis/commit/3ceae755edc27ddc3195d1d3d56d3d904665366b))

- **deps-dev**: Bump types-requests
  ([`278e442`](https://github.com/aaltat/robotframework-schemathesis/commit/278e4426028aa7638a2acbb96c57c7c77c64ddd1))

- **deps-dev**: Bump types-requests
  ([`467cfbf`](https://github.com/aaltat/robotframework-schemathesis/commit/467cfbfc705098ace08e92e9ad3625869ffa2f26))


## v2.3.1 (2026-03-15)

### Bug Fixes

- Write cURL properly in KW name
  ([`4561a51`](https://github.com/aaltat/robotframework-schemathesis/commit/4561a512a8c3271d41a0fe9216e7f19879572676))


## v2.3.0 (2026-03-15)

### Chores

- **deps**: Bump actions/upload-artifact from 6 to 7
  ([`d0d88f3`](https://github.com/aaltat/robotframework-schemathesis/commit/d0d88f3697a6682054491656df10d3e570db9dcd))

- **deps**: Bump schemathesis from 4.10.1 to 4.10.2
  ([`ed84940`](https://github.com/aaltat/robotframework-schemathesis/commit/ed84940b3afefad77ee311e5b9e3092069ad5728))

- **deps**: Bump schemathesis from 4.10.2 to 4.11.0
  ([`15ab551`](https://github.com/aaltat/robotframework-schemathesis/commit/15ab551d594b6170effbfdfe88b23e2bc4add5c2))

- **deps**: Bump schemathesis from 4.11.0 to 4.11.1
  ([`9b1c62c`](https://github.com/aaltat/robotframework-schemathesis/commit/9b1c62cf4200b5ca39ff6f6430cd89cd14df6ab2))

- **deps**: Bump schemathesis from 4.11.1 to 4.11.2
  ([`24e4469`](https://github.com/aaltat/robotframework-schemathesis/commit/24e4469d1b254f84260a57b40db994da19dd81ab))

- **deps**: Bump schemathesis from 4.11.2 to 4.12.0
  ([`8dc90db`](https://github.com/aaltat/robotframework-schemathesis/commit/8dc90db9b539a326b876056583806f81457dbc49))

- **deps**: Bump schemathesis from 4.9.5 to 4.10.1
  ([`ea11c23`](https://github.com/aaltat/robotframework-schemathesis/commit/ea11c234812b363aacaf79b05360b3c5248f72b7))

- **deps**: Bump werkzeug from 3.1.5 to 3.1.6
  ([`015d0f9`](https://github.com/aaltat/robotframework-schemathesis/commit/015d0f949dc27e69c50f7ffe39e91fde2213c10e))

- **deps-dev**: Bump coverage from 7.13.3 to 7.13.4
  ([`0508ee5`](https://github.com/aaltat/robotframework-schemathesis/commit/0508ee5ffdeb0930188970f39b089dd523c8fcd1))

- **deps-dev**: Bump robotframework-robocop from 7.2.0 to 8.0.0
  ([`f193b97`](https://github.com/aaltat/robotframework-schemathesis/commit/f193b97029a01112b39b7fb0094938a556f5e8c6))

- **deps-dev**: Bump robotframework-robocop from 8.0.0 to 8.1.1
  ([`3cec2f4`](https://github.com/aaltat/robotframework-schemathesis/commit/3cec2f4235862504a84bf4a863721c4f1dafbb2b))

- **deps-dev**: Bump robotframework-robocop from 8.1.1 to 8.2.0
  ([`e57b2fd`](https://github.com/aaltat/robotframework-schemathesis/commit/e57b2fd6eededb973b2cce4748fc259b890b6f81))

- **deps-dev**: Bump robotframework-robocop from 8.2.0 to 8.2.2
  ([`6297197`](https://github.com/aaltat/robotframework-schemathesis/commit/629719732acb058d69e79ad8c7bbb393805463f2))

- **deps-dev**: Bump ruff from 0.15.0 to 0.15.1
  ([`92e6a08`](https://github.com/aaltat/robotframework-schemathesis/commit/92e6a0853ea4065b82953d91424867dbd2cbf0b8))

- **deps-dev**: Bump ruff from 0.15.1 to 0.15.2
  ([`737fd81`](https://github.com/aaltat/robotframework-schemathesis/commit/737fd8192d8d867f93e3b3439b86c4fc0502b7d8))

- **deps-dev**: Bump ruff from 0.15.2 to 0.15.4
  ([`f2e321e`](https://github.com/aaltat/robotframework-schemathesis/commit/f2e321ec36c9cefdeb4d0b5c64b9dedbac3920cf))

- **deps-dev**: Bump ruff from 0.15.4 to 0.15.5
  ([`cf4a545`](https://github.com/aaltat/robotframework-schemathesis/commit/cf4a545a481d2368e65606e9bcaa0d6cdf72d7da))

- **deps-dev**: Bump ruff from 0.15.5 to 0.15.6
  ([`de13fea`](https://github.com/aaltat/robotframework-schemathesis/commit/de13fea8dc9e37c0be47822b1edc9039627bd904))

### Features

- Ass As cURL keywords
  ([`c1400ed`](https://github.com/aaltat/robotframework-schemathesis/commit/c1400edc8bc8c4905b366e5d58622817fd004a43))


## v2.2.0 (2026-02-05)

### Chores

- Ruff update
  ([`7ad8249`](https://github.com/aaltat/robotframework-schemathesis/commit/7ad8249ff0e1ee05b17cd21f4988df255ec12e34))

- **deps**: Bump python-multipart from 0.0.20 to 0.0.22
  ([`b410533`](https://github.com/aaltat/robotframework-schemathesis/commit/b410533033073b3e439d0fb3ba067ad124738cd0))

- **deps**: Bump schemathesis from 4.9.4 to 4.9.5
  ([`358f26e`](https://github.com/aaltat/robotframework-schemathesis/commit/358f26e92be05e38beb03c92d312e59c62e0611b))

- **deps-dev**: Bump coverage from 7.13.1 to 7.13.2
  ([`111b0f6`](https://github.com/aaltat/robotframework-schemathesis/commit/111b0f6d013e0e7e3a41e3aeea3f57b2befcb324))

- **deps-dev**: Bump coverage from 7.13.2 to 7.13.3
  ([`85d6d1e`](https://github.com/aaltat/robotframework-schemathesis/commit/85d6d1e9d62fca3755bb8271dadcb0f255b5c5ff))

### Features

- Support external session object
  ([`f7c00e5`](https://github.com/aaltat/robotframework-schemathesis/commit/f7c00e5d148bf8ba4cc31e0be4b937b657d432ec))


## v2.1.0 (2026-01-23)

### Chores

- Add atest for config file
  ([`cc5b410`](https://github.com/aaltat/robotframework-schemathesis/commit/cc5b410187e3d9914cc58e9fc6a015a6d646fb0b))

- Refacor coverage report creation
  ([`3f27887`](https://github.com/aaltat/robotframework-schemathesis/commit/3f278879ecf5972edaccafc4c6428e132678433d))

- Refactor utest and config loading
  ([`8980a83`](https://github.com/aaltat/robotframework-schemathesis/commit/8980a830bbf4f76d270d18524cf3a7bdc8e5f5ee))

- Remove S101 rule ignore
  ([`2aa8547`](https://github.com/aaltat/robotframework-schemathesis/commit/2aa854782cce0f29d2c0fd5dec7aa33990425bd2))

- **deps**: Bump robotframework-pythonlibcore from 4.4.1 to 4.5.0
  ([`6072ea3`](https://github.com/aaltat/robotframework-schemathesis/commit/6072ea39831979dcf1a0416d3baf7d3880dc77d5))

- **deps**: Bump schemathesis from 4.8.0 to 4.9.0
  ([`4e77f2f`](https://github.com/aaltat/robotframework-schemathesis/commit/4e77f2f340b4888e3bbb0fa30e0dadff1ca4431e))

- **deps**: Bump schemathesis from 4.9.0 to 4.9.1
  ([`2b66c02`](https://github.com/aaltat/robotframework-schemathesis/commit/2b66c0238ea25e9e75f62adb2d308d3ed925458a))

- **deps**: Bump schemathesis from 4.9.1 to 4.9.2
  ([`fa3f987`](https://github.com/aaltat/robotframework-schemathesis/commit/fa3f987d84329b9c68d5b74029567b270701184a))

- **deps**: Bump schemathesis from 4.9.2 to 4.9.3
  ([`c3d9d62`](https://github.com/aaltat/robotframework-schemathesis/commit/c3d9d62e9b743ece7a121c7323853056d0f479fc))

- **deps**: Bump schemathesis from 4.9.3 to 4.9.4
  ([`cad0315`](https://github.com/aaltat/robotframework-schemathesis/commit/cad031591c3fc24f518350ac2c7cfd56056600ad))

- **deps**: Bump urllib3 from 2.5.0 to 2.6.3
  ([`858e32d`](https://github.com/aaltat/robotframework-schemathesis/commit/858e32d7f7b82bfd81a89e8a645a0f8a2eedd751))

- **deps**: Bump werkzeug from 3.1.3 to 3.1.5
  ([`122b064`](https://github.com/aaltat/robotframework-schemathesis/commit/122b0647206cd012eca62bb6966bacd1c17efce1))

- **deps-dev**: Bump ruff from 0.14.11 to 0.14.13
  ([`aba5e93`](https://github.com/aaltat/robotframework-schemathesis/commit/aba5e93610fd02985e546f8d1c283b597fb6b58b))

- **deps-dev**: Bump ruff from 0.14.13 to 0.14.14
  ([`fd1f58b`](https://github.com/aaltat/robotframework-schemathesis/commit/fd1f58b99f64259cd009bd33035297de5655a721))

### Continuous Integration

- Run utest in CI
  ([`821ef4e`](https://github.com/aaltat/robotframework-schemathesis/commit/821ef4e023a7e600d02f73cca7841670b4138cf3))

### Documentation

- Make hook heading as major
  ([`ac56951`](https://github.com/aaltat/robotframework-schemathesis/commit/ac56951614b66d2e87dcb0ccb68d8aa3fb5e867e))

### Features

- Add configuration file discovery
  ([`5d4b29c`](https://github.com/aaltat/robotframework-schemathesis/commit/5d4b29c1c1f8dbc6b0cba2d44255a592a22944b7))

### Testing

- Add unit tests for config reader
  ([`e7931ab`](https://github.com/aaltat/robotframework-schemathesis/commit/e7931ab6759df88161d26e4fc024e490c27702e9))


## v2.0.0 (2026-01-11)

### Bug Fixes

- Change max_examples amount to 100
  ([`b89a6c4`](https://github.com/aaltat/robotframework-schemathesis/commit/b89a6c4ca79db03770a564b287a32e34f3204a55))

### Chores

- Dev deps
  ([`dd297ad`](https://github.com/aaltat/robotframework-schemathesis/commit/dd297ad01be523fbe2d557f39d24db9f9fe314d2))

- Lint fixes
  ([`7669852`](https://github.com/aaltat/robotframework-schemathesis/commit/7669852aa4fa9e268b45be8579af5458b226bf4c))

- Lint fixes
  ([`e9b4dd8`](https://github.com/aaltat/robotframework-schemathesis/commit/e9b4dd88eb23dc279a3d7eda1660661d8ab590e0))

- Python 3.14 in CI
  ([`e5dc72f`](https://github.com/aaltat/robotframework-schemathesis/commit/e5dc72f8387cc09f8a3a5eb75f036ee69e6af50b))

- Remove also specs folder
  ([`4f96ae8`](https://github.com/aaltat/robotframework-schemathesis/commit/4f96ae8d247087e08d752241a9fd8461b141e094))

- Tune test for Python 3.14
  ([`1220bf3`](https://github.com/aaltat/robotframework-schemathesis/commit/1220bf3002422a93c89168971188f4e3f3d1ffbc))

- Update test app docker to python:3.14-slim-bookworm
  ([`26c5e17`](https://github.com/aaltat/robotframework-schemathesis/commit/26c5e1783d4ecc5fed381dfebb4dfaf4bd13bd90))

- **deps**: Bump actions/upload-artifact from 5 to 6
  ([`c8c5a87`](https://github.com/aaltat/robotframework-schemathesis/commit/c8c5a8796aa79e76e78a143c9f5ca3173d148af9))

- **deps**: Bump pytest from 9.0.1 to 9.0.2
  ([`30f48a4`](https://github.com/aaltat/robotframework-schemathesis/commit/30f48a4f629b8cea0623e696102db5c07b55073b))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`806abcf`](https://github.com/aaltat/robotframework-schemathesis/commit/806abcf228f1aa97a66ea9f01a8c27430e2da8e2))

- **deps**: Bump robotframework from 7.3.2 to 7.4
  ([`3b3fd71`](https://github.com/aaltat/robotframework-schemathesis/commit/3b3fd717a49870ff1fe39cd095eaf6ab0650154f))

- **deps**: Bump robotframework from 7.4 to 7.4.1
  ([`36b4354`](https://github.com/aaltat/robotframework-schemathesis/commit/36b43542a0a2ffb10706de4a7e76015fa728d913))

- **deps**: Bump ruff from 0.14.8 to 0.14.9
  ([`e8f1f1a`](https://github.com/aaltat/robotframework-schemathesis/commit/e8f1f1ad3ce6b790414fe21dd6fe67f73585844b))

- **deps**: Bump schemathesis from 4.7.0 to 4.7.3
  ([`9975b42`](https://github.com/aaltat/robotframework-schemathesis/commit/9975b4252ff5017dd6a17a770a8522c589b8c052))

- **deps**: Bump schemathesis from 4.7.3 to 4.7.5
  ([`812e0f3`](https://github.com/aaltat/robotframework-schemathesis/commit/812e0f3125ab8b2f96951b2d1822c931e6b56d14))

- **deps**: Bump schemathesis from 4.7.5 to 4.7.6
  ([`b31ff70`](https://github.com/aaltat/robotframework-schemathesis/commit/b31ff70eee45d48bdcded588a841dbe812713f50))

- **deps**: Bump schemathesis from 4.7.6 to 4.7.7
  ([`3adc148`](https://github.com/aaltat/robotframework-schemathesis/commit/3adc1483c06148614043df5a2ea96c7e0e34b7ad))

- **deps**: Bump schemathesis from 4.7.7 to 4.7.8
  ([`069f391`](https://github.com/aaltat/robotframework-schemathesis/commit/069f391f375e1aafebb29178c80f9bc721e7022b))

- **deps**: Bump schemathesis from 4.7.8 to 4.7.9
  ([`e199ae4`](https://github.com/aaltat/robotframework-schemathesis/commit/e199ae4358b0ad362579df2d06b89b3328eabd3c))

- **deps**: Bump schemathesis from 4.7.9 to 4.8.0
  ([`dfca30e`](https://github.com/aaltat/robotframework-schemathesis/commit/dfca30e1c99f50f1493a34bd49913dc93ea79526))

- **deps-dev**: Bump mypy from 1.19.0 to 1.19.1
  ([`c0bfff2`](https://github.com/aaltat/robotframework-schemathesis/commit/c0bfff2459eb05b1f72d2783969a542f3ce74d74))

- **deps-dev**: Bump robotframework-robocop from 6.13.0 to 7.0.0
  ([`1c18b35`](https://github.com/aaltat/robotframework-schemathesis/commit/1c18b35008d1f150169affc80eb269878d918d69))

- **deps-dev**: Bump robotframework-robocop from 7.0.0 to 7.1.0
  ([`be7cdd4`](https://github.com/aaltat/robotframework-schemathesis/commit/be7cdd43ba76d0e651d9c5c6ccf4cbbf0d760d63))

- **deps-dev**: Bump robotframework-robocop from 7.1.0 to 7.2.0
  ([`02a6ac6`](https://github.com/aaltat/robotframework-schemathesis/commit/02a6ac68fa41518227b906621a12ef0c4a6a0331))

- **deps-dev**: Bump ruff from 0.14.10 to 0.14.11
  ([`6ea0f9b`](https://github.com/aaltat/robotframework-schemathesis/commit/6ea0f9bc3e53b29b8cc61461149060d2bdb30871))

- **deps-dev**: Bump ruff from 0.14.9 to 0.14.10
  ([`f39ebd3`](https://github.com/aaltat/robotframework-schemathesis/commit/f39ebd3f3d91144a8098b711ee461b211d3a867e))

- **deps-dev**: Bump types-requests
  ([`7c90cf2`](https://github.com/aaltat/robotframework-schemathesis/commit/7c90cf2a9505cb4d5394b9cb0452b4afdd6f2137))

### Features

- Support Schemathesis hooks
  ([`34cc699`](https://github.com/aaltat/robotframework-schemathesis/commit/34cc699fd9f3cca8ca87aa001cf50311bcc9f663))


## v1.2.0 (2025-12-06)

### Bug Fixes

- Update schemathesis to 4.7.0
  ([`47590f5`](https://github.com/aaltat/robotframework-schemathesis/commit/47590f596c062d0b6c3653f483b26b4c0f9f2de7))

### Features

- Add support for auth in Call keywords
  ([`9e516eb`](https://github.com/aaltat/robotframework-schemathesis/commit/9e516eba75c1b44eff5a34f20b17cc31572148de))


## v1.1.2 (2025-12-06)

### Bug Fixes

- Added example for dynamic token auth
  ([`2e0ddcb`](https://github.com/aaltat/robotframework-schemathesis/commit/2e0ddcb3beb5febcc71c4816d92781d7a1891c47))


## v1.1.1 (2025-12-05)

### Bug Fixes

- Use latest schemathesis 4.6.8
  ([`7abf58e`](https://github.com/aaltat/robotframework-schemathesis/commit/7abf58e2354b51cabbe7be5cc2368ad622e3a7fe))

### Chores

- Update dev deps
  ([`c647726`](https://github.com/aaltat/robotframework-schemathesis/commit/c64772605c0d99a0a1e14bb31fa2bbfebaef8bca))

- **deps**: Bump actions/checkout from 5 to 6
  ([`76b820c`](https://github.com/aaltat/robotframework-schemathesis/commit/76b820c86cfd36d70ef55ed4f39f3c2c3d3926e4))

- **deps**: Bump mypy from 1.18.2 to 1.19.0
  ([`6ebc13a`](https://github.com/aaltat/robotframework-schemathesis/commit/6ebc13a07d8480d5599c62fe66ca356bd0d4d555))

- **deps**: Bump robotframework-robocop from 6.10.0 to 6.10.1
  ([`c65698f`](https://github.com/aaltat/robotframework-schemathesis/commit/c65698ffd5476b7fbab0345f6ef3b56faab2fa0c))

- **deps**: Bump robotframework-robocop from 6.10.1 to 6.11.0
  ([`34aea47`](https://github.com/aaltat/robotframework-schemathesis/commit/34aea47670cf58f602419d930ec22ce3c4b72c09))

- **deps**: Bump robotframework-robocop from 6.11.0 to 6.12.0
  ([`cf88e5a`](https://github.com/aaltat/robotframework-schemathesis/commit/cf88e5a95f7ece920eab1a7272a22a4f76bd8073))

- **deps**: Bump robotframework-robocop from 6.12.0 to 6.13.0
  ([`bf1c786`](https://github.com/aaltat/robotframework-schemathesis/commit/bf1c7860fddaf306ca5cde7253dd426477cb0a16))

- **deps**: Bump ruff from 0.14.4 to 0.14.5
  ([`5bc4dc0`](https://github.com/aaltat/robotframework-schemathesis/commit/5bc4dc04e02c6409048969222269b471a8c0dd82))

- **deps**: Bump ruff from 0.14.5 to 0.14.6
  ([`a70446d`](https://github.com/aaltat/robotframework-schemathesis/commit/a70446d9b34572a31d96489d8d9f0da613cfc21e))

- **deps**: Bump ruff from 0.14.6 to 0.14.7
  ([`ba41084`](https://github.com/aaltat/robotframework-schemathesis/commit/ba410848d977f2723c7cdea8c8f4df103e29b36c))

- **deps**: Bump ruff from 0.14.7 to 0.14.8
  ([`f9438eb`](https://github.com/aaltat/robotframework-schemathesis/commit/f9438eb6e03b0650b804fef78984a64f1d496df8))

- **deps**: Bump schemathesis from 4.5.1 to 4.5.3
  ([`154c868`](https://github.com/aaltat/robotframework-schemathesis/commit/154c868430218dc0c728e2b3d3e54b8e0f6bdc28))

- **deps**: Bump schemathesis from 4.5.3 to 4.5.4
  ([`68b0f8a`](https://github.com/aaltat/robotframework-schemathesis/commit/68b0f8a6d81aba6d6226d6c21bdb45b4e657f59d))

- **deps**: Bump schemathesis from 4.5.4 to 4.6.1
  ([`f1da50d`](https://github.com/aaltat/robotframework-schemathesis/commit/f1da50d728baedd69bef54ab67bf15bf28b5ff51))

- **deps**: Bump schemathesis from 4.6.1 to 4.6.2
  ([`c7de967`](https://github.com/aaltat/robotframework-schemathesis/commit/c7de967d3fc9e1e99c0959910718290495ed629f))

- **deps**: Bump schemathesis from 4.6.2 to 4.6.3
  ([`944fd56`](https://github.com/aaltat/robotframework-schemathesis/commit/944fd563393c146ddc49fd0b6f8840724b0b5810))

- **deps**: Bump schemathesis from 4.6.3 to 4.6.4
  ([`322cecc`](https://github.com/aaltat/robotframework-schemathesis/commit/322cecc23ed65f620f9dc58195f0ffe49ca4d0dd))

- **deps**: Bump schemathesis from 4.6.4 to 4.6.6
  ([`c4e8e63`](https://github.com/aaltat/robotframework-schemathesis/commit/c4e8e637d97d8354fc7e91d60dcb7671737fdc42))

- **deps**: Bump schemathesis from 4.6.6 to 4.6.8
  ([`e0c9f75`](https://github.com/aaltat/robotframework-schemathesis/commit/e0c9f756f72fe249c631fd75a90eee38b6bddd8d))


## v1.1.0 (2025-11-12)

### Bug Fixes

- Use latest schemathesis
  ([`0bd2166`](https://github.com/aaltat/robotframework-schemathesis/commit/0bd2166025464682efb91214817a6aa1b71bee17))

### Chores

- Lint fixes
  ([`973eb96`](https://github.com/aaltat/robotframework-schemathesis/commit/973eb9600b2dafe7eeb469d3ecf588f0d1529311))

- Use robocop
  ([`855abc4`](https://github.com/aaltat/robotframework-schemathesis/commit/855abc42f0ba839edeebeeda92a26faa186631a5))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`3e3ddc6`](https://github.com/aaltat/robotframework-schemathesis/commit/3e3ddc6986c70a8fb7820108376a68c7f0a228e2))

- **deps**: Bump ruff from 0.14.3 to 0.14.4
  ([`33fdaeb`](https://github.com/aaltat/robotframework-schemathesis/commit/33fdaebf90181cdfaa99c6945756beb5a53bbc79))

- **deps**: Bump schemathesis from 4.3.17 to 4.3.18
  ([`d7be02d`](https://github.com/aaltat/robotframework-schemathesis/commit/d7be02deb16f24753d6dd7abb9aeb655c50cbca7))

- **deps**: Bump schemathesis from 4.3.18 to 4.4.0
  ([`92dac71`](https://github.com/aaltat/robotframework-schemathesis/commit/92dac71e0b4f6355839c18ab062877f0220dd0fc))

- **deps**: Bump schemathesis from 4.3.4 to 4.3.16
  ([`d909636`](https://github.com/aaltat/robotframework-schemathesis/commit/d9096364177bf49d495a0666cf6de404a8e4a2d5))

- **deps**: Bump schemathesis from 4.4.0 to 4.4.1
  ([`edec0f6`](https://github.com/aaltat/robotframework-schemathesis/commit/edec0f6ef93ee15e8c7884a94448f2db4553f01d))

- **deps**: Bump schemathesis from 4.4.1 to 4.4.3
  ([`f250ece`](https://github.com/aaltat/robotframework-schemathesis/commit/f250ece421b986037486138afbed9030a57a09be))

- **deps**: Bump schemathesis from 4.4.3 to 4.4.4
  ([`de523c4`](https://github.com/aaltat/robotframework-schemathesis/commit/de523c49aaf2b58c62983ad19f224f59c64fdb97))

### Features

- Support latest schemathesis to fix base_url
  ([`ebd5349`](https://github.com/aaltat/robotframework-schemathesis/commit/ebd5349f223f74b8df8a371989229b6618abd391))


## v1.0.0 (2025-11-02)

### Features

- New schemathesis support
  ([`b9c8982`](https://github.com/aaltat/robotframework-schemathesis/commit/b9c8982702f8ce4a6ede0cbe87e96cc29f700b11))

### Breaking Changes

- Call* keywords have removed the auth argumement because it did not work properly anymore with
  latest Schemathesis versions. Instead use auth argument in library import and implement a class
  with Schemathesis auth section: https://schemathesis.readthedocs.io/en/stable/guides/auth/


## v0.53.0 (2025-11-01)

### Chores

- **deps**: Bump ruff from 0.14.2 to 0.14.3
  ([`46db1d1`](https://github.com/aaltat/robotframework-schemathesis/commit/46db1d19c906d1b11cce9dc2ac45706de3ad829b))


## v0.52.0 (2025-10-28)

### Chores

- **deps**: Bump actions/upload-artifact from 4 to 5
  ([`4acbc10`](https://github.com/aaltat/robotframework-schemathesis/commit/4acbc100192e0b4f8ce9a90f852b6b4847089ae7))


## v0.51.0 (2025-10-24)

### Chores

- Tune CI steps names
  ([`513ceb0`](https://github.com/aaltat/robotframework-schemathesis/commit/513ceb094bd3aa5e87747bbfe0e2edb1f09d2caa))


## v0.50.0 (2025-10-24)


## v0.49.0 (2025-10-24)

### Chores

- **deps**: Bump ruff from 0.14.1 to 0.14.2
  ([`2ea805e`](https://github.com/aaltat/robotframework-schemathesis/commit/2ea805e489f3d97961c4ed9016113d8fd3443d14))


## v0.48.0 (2025-10-18)

### Chores

- **deps**: Bump schemathesis from 4.3.3 to 4.3.4
  ([`5d8994a`](https://github.com/aaltat/robotframework-schemathesis/commit/5d8994a738b3d49b41e4ef413f042e1eb12d072c))


## v0.47.0 (2025-10-17)

### Chores

- **deps**: Bump ruff from 0.14.0 to 0.14.1
  ([`3081801`](https://github.com/aaltat/robotframework-schemathesis/commit/3081801a0de294072543c5ee93fba69982450b6b))

- **deps**: Bump schemathesis from 4.3.2 to 4.3.3
  ([`d93d6e8`](https://github.com/aaltat/robotframework-schemathesis/commit/d93d6e87c433fca19ba702799d9fc2e17aec3dfc))


## v0.46.0 (2025-10-15)

### Chores

- **deps**: Bump schemathesis from 4.3.0 to 4.3.2
  ([`48dcf91`](https://github.com/aaltat/robotframework-schemathesis/commit/48dcf913bedf0082864e67afb33c006f9b562410))


## v0.45.0 (2025-10-14)

### Chores

- **deps**: Bump astral-sh/setup-uv from 6 to 7
  ([`27fe7a8`](https://github.com/aaltat/robotframework-schemathesis/commit/27fe7a8ea28c709c59c971ce46bda670035da171))

- **deps**: Bump invoke from 2.2.0 to 2.2.1
  ([`3ca2f73`](https://github.com/aaltat/robotframework-schemathesis/commit/3ca2f7355dd605a80a01955be03fa9d486deab22))

- **deps**: Bump schemathesis from 4.2.1 to 4.3.0
  ([`b0bfe41`](https://github.com/aaltat/robotframework-schemathesis/commit/b0bfe419af29e1d78ff5f86ba0b23d0b5a64b109))


## v0.44.0 (2025-10-10)

### Chores

- **deps**: Bump schemathesis from 4.2.0 to 4.2.1
  ([`7e73279`](https://github.com/aaltat/robotframework-schemathesis/commit/7e7327925a2a056f785ff621461b509d8b44422b))


## v0.43.0 (2025-10-08)

### Chores

- **deps**: Bump ruff from 0.13.3 to 0.14.0
  ([`c9690b1`](https://github.com/aaltat/robotframework-schemathesis/commit/c9690b1bcd47be2000f2d90e8bb9fc5f60626276))


## v0.42.0 (2025-10-04)

### Chores

- **deps**: Bump schemathesis from 4.1.4 to 4.2.0
  ([`5f059d0`](https://github.com/aaltat/robotframework-schemathesis/commit/5f059d04849a20b8dea6f63011b40fa6a2523848))


## v0.41.0 (2025-10-03)

### Chores

- **deps**: Bump ruff from 0.13.2 to 0.13.3
  ([`bee0705`](https://github.com/aaltat/robotframework-schemathesis/commit/bee0705b84c34fadbe3b13c3333f91e3eb954298))


## v0.40.0 (2025-09-26)

### Chores

- **deps**: Bump ruff from 0.13.1 to 0.13.2
  ([`708bce1`](https://github.com/aaltat/robotframework-schemathesis/commit/708bce1cb685060f3eb1d795e8ebc903db927939))


## v0.39.0 (2025-09-20)

### Chores

- **deps**: Bump mypy from 1.18.1 to 1.18.2
  ([`7b649ac`](https://github.com/aaltat/robotframework-schemathesis/commit/7b649acc448d53f7ef9feefc5f2c433d2a7c163f))


## v0.38.0 (2025-09-19)

### Chores

- **deps**: Bump ruff from 0.13.0 to 0.13.1
  ([`b6353e4`](https://github.com/aaltat/robotframework-schemathesis/commit/b6353e452776fe0704b84349e2371c2404a4cf8d))


## v0.37.0 (2025-09-15)

### Chores

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`489a8f9`](https://github.com/aaltat/robotframework-schemathesis/commit/489a8f92e59c31c8a46bfea93317688e1f26f005))


## v0.36.0 (2025-09-12)

### Chores

- **deps**: Bump mypy from 1.17.1 to 1.18.1
  ([`4bb98e1`](https://github.com/aaltat/robotframework-schemathesis/commit/4bb98e1ed605484648b310cb12f7ae25cdd442d8))


## v0.35.0 (2025-09-11)

### Chores

- **deps**: Bump ruff from 0.12.12 to 0.13.0
  ([`56af257`](https://github.com/aaltat/robotframework-schemathesis/commit/56af2570dc19186a4d5acc6e8ab7eac5c02341dd))


## v0.34.0 (2025-09-09)

### Chores

- **deps**: Bump actions/setup-python from 5 to 6
  ([`8c65c0e`](https://github.com/aaltat/robotframework-schemathesis/commit/8c65c0e00d0d6296fa7865cb2e1c756497a1b5e2))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`7308bc5`](https://github.com/aaltat/robotframework-schemathesis/commit/7308bc53559351be1e7b5b8f1abb4d2daf3b17f7))


## v0.33.0 (2025-09-05)

### Chores

- **deps**: Bump pytest from 8.4.1 to 8.4.2
  ([`a8935de`](https://github.com/aaltat/robotframework-schemathesis/commit/a8935deac466992be402b8c7cd8f0a380703baae))

- **deps**: Bump ruff from 0.12.11 to 0.12.12
  ([`c5fd824`](https://github.com/aaltat/robotframework-schemathesis/commit/c5fd8244d372c9782c1cbb2fae5b812b69a4e7c5))


## v0.32.0 (2025-09-02)

### Chores

- **deps**: Bump schemathesis from 4.1.3 to 4.1.4
  ([`446a0f4`](https://github.com/aaltat/robotframework-schemathesis/commit/446a0f4068b1cae6dcee8135723607a865b6a6bd))


## v0.31.0 (2025-08-29)

### Chores

- **deps**: Bump ruff from 0.12.10 to 0.12.11
  ([`6e0bd36`](https://github.com/aaltat/robotframework-schemathesis/commit/6e0bd364274b6c2249a4e91f19d6767b9200eb56))

- **deps**: Bump schemathesis from 4.1.2 to 4.1.3
  ([`2ee9d59`](https://github.com/aaltat/robotframework-schemathesis/commit/2ee9d59795cdfd729754e200e9065cf4028ca9e7))


## v0.30.0 (2025-08-27)

### Chores

- **deps**: Bump schemathesis from 4.1.0 to 4.1.2
  ([`ade705a`](https://github.com/aaltat/robotframework-schemathesis/commit/ade705a50f64ebd39989c14c6f5645e897242616))


## v0.29.0 (2025-08-22)

### Chores

- **deps**: Bump ruff from 0.12.9 to 0.12.10
  ([`a9face5`](https://github.com/aaltat/robotframework-schemathesis/commit/a9face501b0b2089e97da99836d66172b8eac04b))


## v0.28.0 (2025-08-20)

### Chores

- **deps**: Bump schemathesis from 4.0.26 to 4.1.0
  ([`b22eaa9`](https://github.com/aaltat/robotframework-schemathesis/commit/b22eaa9581ee00975f840c689e6af02c9f42a87d))


## v0.27.0 (2025-08-20)

### Chores

- **deps**: Bump requests from 2.32.4 to 2.32.5
  ([`c74ad65`](https://github.com/aaltat/robotframework-schemathesis/commit/c74ad659e73337d7f923c8b814ef444582119b0f))


## v0.26.0 (2025-08-15)

### Chores

- **deps**: Bump ruff from 0.12.8 to 0.12.9
  ([`59def4a`](https://github.com/aaltat/robotframework-schemathesis/commit/59def4af3ba13d5811033f3e6ac9759bfeb9fc42))


## v0.25.0 (2025-08-13)

### Chores

- **deps**: Bump schemathesis from 4.0.25 to 4.0.26
  ([`a3812c3`](https://github.com/aaltat/robotframework-schemathesis/commit/a3812c3bdc6dbf719c3a3937bb1fbf994723fff2))


## v0.24.0 (2025-08-12)

### Chores

- **deps**: Bump actions/checkout from 4 to 5
  ([`7afdb16`](https://github.com/aaltat/robotframework-schemathesis/commit/7afdb16f8a82817729d5d2de2b3aa24101a8e4f7))


## v0.23.0 (2025-08-12)

### Chores

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`64150d4`](https://github.com/aaltat/robotframework-schemathesis/commit/64150d483cbe878d0e26ff898629becb1cc5e5a3))

- **deps**: Bump schemathesis from 4.0.23 to 4.0.25
  ([`ce8d5e9`](https://github.com/aaltat/robotframework-schemathesis/commit/ce8d5e9d1aee6008b8a29958e0c15d443fb7b7ae))


## v0.22.0 (2025-08-08)

### Chores

- **deps**: Bump ruff from 0.12.7 to 0.12.8
  ([`d9f77cd`](https://github.com/aaltat/robotframework-schemathesis/commit/d9f77cdfc8740ae11fd8c3ee4067d4a5e65cc53d))

- **deps**: Bump schemathesis from 4.0.21 to 4.0.23
  ([`473e2dc`](https://github.com/aaltat/robotframework-schemathesis/commit/473e2dcc2debedd6ef6f7567a39a1b3296b196b0))


## v0.21.0 (2025-08-05)

### Chores

- **deps**: Bump schemathesis from 4.0.16 to 4.0.21
  ([`daa8bf1`](https://github.com/aaltat/robotframework-schemathesis/commit/daa8bf15676c9eb67c1e7df7fc7597ca2c184e67))


## v0.20.0 (2025-08-05)

### Chores

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`d38427a`](https://github.com/aaltat/robotframework-schemathesis/commit/d38427a2806205a3dca76300b2b7339de9e1a450))


## v0.19.0 (2025-08-01)

### Chores

- **deps**: Bump mypy from 1.17.0 to 1.17.1
  ([`defb8fe`](https://github.com/aaltat/robotframework-schemathesis/commit/defb8fe4f0be727072080297c4bb5f54c472644f))

- **deps**: Bump schemathesis from 4.0.15 to 4.0.16
  ([`f8e30fc`](https://github.com/aaltat/robotframework-schemathesis/commit/f8e30fc1ab9bb1e84e88efe552764f8e594ade1e))


## v0.18.0 (2025-07-31)

### Chores

- **deps**: Bump mypy from 1.16.0 to 1.17.0
  ([`4ac87c0`](https://github.com/aaltat/robotframework-schemathesis/commit/4ac87c0dbeb24bd5ad35e4c6ccbaf082f843701b))

- **deps**: Bump pytest from 8.4.0 to 8.4.1
  ([`0b34d21`](https://github.com/aaltat/robotframework-schemathesis/commit/0b34d21f2c2b193107c903d5721298af7129b3d9))

- **deps**: Bump robotframework-tidy from 4.17.0 to 4.18.0
  ([`da0983d`](https://github.com/aaltat/robotframework-schemathesis/commit/da0983d12c8a1a7e2045080c26ac54259ef67c54))

- **deps**: Bump ruff from 0.12.1 to 0.12.7
  ([`dcca852`](https://github.com/aaltat/robotframework-schemathesis/commit/dcca852e114a10b21fea9a1dab37ac430ed8c4b3))


## v0.17.0 (2025-07-26)

### Chores

- **deps**: Bump schemathesis from 4.0.13 to 4.0.15
  ([`bdb7c6c`](https://github.com/aaltat/robotframework-schemathesis/commit/bdb7c6c2b9ac5c4e158160abe69768f0690de497))


## v0.16.0 (2025-07-25)

### Chores

- **deps**: Bump schemathesis from 4.0.12 to 4.0.13
  ([`44c8297`](https://github.com/aaltat/robotframework-schemathesis/commit/44c829745b4bbffdf22955400a53d783a52611cd))


## v0.15.0 (2025-07-23)

### Chores

- **deps**: Bump schemathesis from 4.0.11 to 4.0.12
  ([`59cc0b1`](https://github.com/aaltat/robotframework-schemathesis/commit/59cc0b18afceeec59079e2efc6889149f16ee6af))


## v0.14.0 (2025-07-19)

### Chores

- **deps**: Bump schemathesis from 4.0.10 to 4.0.11
  ([`653ab13`](https://github.com/aaltat/robotframework-schemathesis/commit/653ab1333e891228cd3847380e09350099279027))


## v0.13.0 (2025-07-18)

### Chores

- **deps**: Bump schemathesis from 4.0.9 to 4.0.10
  ([`8d26dcb`](https://github.com/aaltat/robotframework-schemathesis/commit/8d26dcba23efd920d2e1f53f5e702bf5438e0cc1))


## v0.12.0 (2025-07-15)

### Chores

- **deps**: Bump actions/setup-python from 4 to 5
  ([`0dccb3d`](https://github.com/aaltat/robotframework-schemathesis/commit/0dccb3defbbedbf1682c4dcf1e131e13a5052fca))

- **deps**: Bump python-semantic-release/python-semantic-release
  ([`797c91c`](https://github.com/aaltat/robotframework-schemathesis/commit/797c91c5b4530e88e268fe25852ac349feeb1857))

- **deps**: Bump schemathesis from 4.0.8 to 4.0.9
  ([`b11973a`](https://github.com/aaltat/robotframework-schemathesis/commit/b11973a9aad65bb9f7afcc5669ab10fa7ba44ffd))


## v0.11.0 (2025-07-13)

### Bug Fixes

- Correct linking in keyword docs
  ([`ac284be`](https://github.com/aaltat/robotframework-schemathesis/commit/ac284be4751892cd92f07fdc66e4cf2ba0ac7814))

### Chores

- Clean CHANGELOG from not valid releases
  ([`0e85b19`](https://github.com/aaltat/robotframework-schemathesis/commit/0e85b1965b968ce6f3b51f6b54c712c29bdaee66))


## v0.10.0 (2025-07-13)

### Chores

- Simplify test log check logic
  ([`bfd2498`](https://github.com/aaltat/robotframework-schemathesis/commit/bfd2498e7c2a0f7e4351a9208a25a7dd47135ea6))

### Documentation

- Improve library keyword documentation
  ([`6c7fade`](https://github.com/aaltat/robotframework-schemathesis/commit/6c7fadedc63d690dd61544663c80e2609038bfab))

### Features

- Create seperate keyword call and validate
  ([`422d8bf`](https://github.com/aaltat/robotframework-schemathesis/commit/422d8bfa9dd8048ad7ee7aa513d826379e7c432c))


## v0.9.0 (2025-07-12)

### Bug Fixes

- Versions links
  ([`d9a0eba`](https://github.com/aaltat/robotframework-schemathesis/commit/d9a0eba6ecc9eb16c7ac4ab5f923b256d1bbf382))


## v0.8.0 (2025-07-12)

### Documentation

- Add link to older kw docs versions
  ([`ecd9360`](https://github.com/aaltat/robotframework-schemathesis/commit/ecd93609412333901d26c3b856487e3f82b9145b))


## v0.7.0 (2025-07-12)

### Bug Fixes

- Kw docs should have correct version
  ([`c34d241`](https://github.com/aaltat/robotframework-schemathesis/commit/c34d241f405ff9b73d89c0ff46e1e1efd671fb4d))


## v0.6.0 (2025-07-12)

### Bug Fixes

- Save version to repo
  ([`95bd8d2`](https://github.com/aaltat/robotframework-schemathesis/commit/95bd8d29d17f7dce7dd63e925bcb1ad25984faf5))


## v0.5.0 (2025-07-12)

### Bug Fixes

- Docs generation
  ([`40272a6`](https://github.com/aaltat/robotframework-schemathesis/commit/40272a649178e4182e990734fa58eb186928655a))


## v0.3.0 (2025-07-12)

### Bug Fixes

- Add library documentation
  ([`ca93797`](https://github.com/aaltat/robotframework-schemathesis/commit/ca93797417cd443cc42acb92dd876687d4635a49))


## v0.2.0 (2025-07-12)

### Chores

- Automatic release
  ([`d6fcf30`](https://github.com/aaltat/robotframework-schemathesis/commit/d6fcf30e59769534046bfba1e7ad2f01fc312de7))

- Automatic release part 2
  ([`d1f33f3`](https://github.com/aaltat/robotframework-schemathesis/commit/d1f33f3d8cc3ebbea25e883ce802da0cbda6a4e0))

- **deps**: Bump robotframework from 7.3.1 to 7.3.2
  ([`9450d6d`](https://github.com/aaltat/robotframework-schemathesis/commit/9450d6dd7886b22f98d007ff25cadb2f7b15a22f))

- **deps**: Bump schemathesis from 4.0.2 to 4.0.3
  ([`293ef21`](https://github.com/aaltat/robotframework-schemathesis/commit/293ef212be0fd6bd3e68d99027aa1cfd1ba03e08))

- **deps**: Bump schemathesis from 4.0.3 to 4.0.4
  ([`0287a5d`](https://github.com/aaltat/robotframework-schemathesis/commit/0287a5d1db1a7497f29de9dda252f8e68108b63a))

- **deps**: Bump schemathesis from 4.0.4 to 4.0.5
  ([`9355d98`](https://github.com/aaltat/robotframework-schemathesis/commit/9355d9809d8ccb8c1b2056645afb4f5d4ca9c58a))

- **deps**: Bump schemathesis from 4.0.5 to 4.0.6
  ([`fd71a30`](https://github.com/aaltat/robotframework-schemathesis/commit/fd71a306a08c84f9395ea9085ba79c82d4d32c16))

- **deps**: Bump schemathesis from 4.0.6 to 4.0.7
  ([`22c2b62`](https://github.com/aaltat/robotframework-schemathesis/commit/22c2b62b6de986bf137b5ee85e625791d9b8fa9c))

- **deps**: Bump schemathesis from 4.0.7 to 4.0.8
  ([`2f2d7b4`](https://github.com/aaltat/robotframework-schemathesis/commit/2f2d7b4fee568f06142bfe9bfffe29f9e843823f))


## v0.1.0 (2025-07-05)

- Initial Release
