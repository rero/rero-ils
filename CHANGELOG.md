# Changelog

<!-- version list -->

## v1.31.0 (2026-12-03)

### Bug Fixes

- **acq_receipt_lines**: Allow cents in the amount
  ([`877dc0a`](https://github.com/PascalRepond/rero-ils/commit/877dc0a8dfb63751d405f5d8083fd7b39af384f1))

- **docker**: Full stack links to the os service
  ([`4645364`](https://github.com/PascalRepond/rero-ils/commit/4645364db5fde5773128912081fdca31be5c111c))

- **entities**: Read all entity pids before sync
  ([`e00331a`](https://github.com/PascalRepond/rero-ils/commit/e00331a55d20c6e398105a7e71252978bdf0ded0))

- **entities**: Record each sync error pid once
  ([`c396778`](https://github.com/PascalRepond/rero-ils/commit/c3967780cc277368d133edf3a679f2e7d3d7df90))

- **fees**: Make amount received follow filters
  ([`dcac6aa`](https://github.com/PascalRepond/rero-ils/commit/dcac6aaaeee76e93e884c9d210e13cc59cabf283))

- **imports**: Repair HelveticAll search
  ([`098d9f1`](https://github.com/PascalRepond/rero-ils/commit/098d9f17739018f2c6b669e7b1e7b844f25c767e))

- **items**: Fall back on call number in sort
  ([`d7346ff`](https://github.com/PascalRepond/rero-ils/commit/d7346ff5ec438380ce7c27c8c53d99ec76a68077))

- **loans**: Anonymize notification operation logs
  ([`1715ee8`](https://github.com/PascalRepond/rero-ils/commit/1715ee8cd130b226c5542f2c607507777fbc6cb9))

- **migrations**: Stop indexing the detailed scores
  ([`f6b1c3e`](https://github.com/PascalRepond/rero-ils/commit/f6b1c3ee5dc0fe1e8235ebd883e03f744528b682))

- **tests**: Keep a run off the development stack
  ([`6222db0`](https://github.com/PascalRepond/rero-ils/commit/6222db03888887a60df6cb92e2f4ecfa47e4b4bd))

- **theme**: Align the styles with Optimus UI
  ([`f16c65e`](https://github.com/PascalRepond/rero-ils/commit/f16c65ecad8fcf19f6f8f0d64a2c4ef425e05584))

### Build System

- Bump rero-ils-ui to v22.0.0
  ([`a9ff442`](https://github.com/PascalRepond/rero-ils/commit/a9ff442776d172c16349febc59666e313308195a))

- Replace uWSGI by Granian
  ([`b5e9ebe`](https://github.com/PascalRepond/rero-ils/commit/b5e9ebe988e208b7b1a14a637097b1b8277ed91f))

- Update dependencies
  ([`d07cb1a`](https://github.com/PascalRepond/rero-ils/commit/d07cb1a96e6a67ea8793e717736974da1eb6cfdb))

- Update dependencies
  ([`fb9fef8`](https://github.com/PascalRepond/rero-ils/commit/fb9fef88086c9a7ef1e161c2d813b5b8677bb4d0))

- **docker**: Drop Dockerfile.base
  ([`e1c42cc`](https://github.com/PascalRepond/rero-ils/commit/e1c42cc84cd8e150fa55a5f05ccd2b3139a9c805))

- **docker**: Simplify the compose setup
  ([`1b9d68c`](https://github.com/PascalRepond/rero-ils/commit/1b9d68c2130483ea9554ba02ed769869c2d2eec6))

### Chores

- Bump lxml-html-clean
  ([`14dadcf`](https://github.com/PascalRepond/rero-ils/commit/14dadcfde28d727cb6215bc79c182d2e2e00172c))

- Merge translations
  ([`6efcac9`](https://github.com/PascalRepond/rero-ils/commit/6efcac926537382004af83f245e1c78257bab117))

- Migrate to OpenSearch 2
  ([`8eb6581`](https://github.com/PascalRepond/rero-ils/commit/8eb6581c66aded8b4bce1d65ddfe0517091a4030))

- OpenSearch 3
  ([`6f604cd`](https://github.com/PascalRepond/rero-ils/commit/6f604cd8c7aba3eed37b419c22fd4714e801e7c0))

- **docker**: Remove the unused full compose file
  ([`c2988ec`](https://github.com/PascalRepond/rero-ils/commit/c2988ec015bb9182bc17dbce447c85b1efeacec3))

### Continuous Integration

- Bump actions/create-github-app-token from 3.3.0 to 3.4.0
  ([`353f198`](https://github.com/PascalRepond/rero-ils/commit/353f1986140b8b293b9211dd6ebaa37636ba6b08))

- Bump astral-sh/setup-uv from 10.3.3 to 10.4.0
  ([`7cc15f4`](https://github.com/PascalRepond/rero-ils/commit/7cc15f490990b85be4affceab752cfbef6c34026))

- Prevent random order of translation extractor
  ([`4b67887`](https://github.com/PascalRepond/rero-ils/commit/4b67887725abe505a7c6320655c7ede5b5a3fd51))

- Split dev and deploy tests
  ([`95250ee`](https://github.com/PascalRepond/rero-ils/commit/95250ee0f13b947fe709f0d30ffe7839150ce73c))

- **translations**: Sync deps after merging staging
  ([`0eb026d`](https://github.com/PascalRepond/rero-ils/commit/0eb026d6b55be5bf5a672f703ebadd9fcaa005c8))

### Documentation

- Clean up stale and verbose comments
  ([`6f22857`](https://github.com/PascalRepond/rero-ils/commit/6f228576e1ce383bcb37ca2c2dcfbe71429dfb38))


## v1.30.1 (2026-10-30)

### Bug Fixes

- **entities**: Escape the term searched on MEF
  ([`59acda7`](https://github.com/rero/rero-ils/commit/59acda7e76474b1a1902d49fa935da6272bc3868))

- **entities**: No sync errors when MEF is offline
  ([`213790f`](https://github.com/rero/rero-ils/commit/213790fbe09598c17fc3f938de9b10e956cf3189))

- **entities**: Run one entity sync at a time
  ([`64ce029`](https://github.com/rero/rero-ils/commit/64ce029fc25a0fcb31cba44b09b6a9fcdbf88182))

- **harvester**: Commit before the Memovs crawl
  ([`5549d40`](https://github.com/rero/rero-ils/commit/5549d40809c0a17a664781e5f7c4d5b0c39101e8))

- **scripts**: Run the dev worker on macOS
  ([`c267655`](https://github.com/rero/rero-ils/commit/c267655a13e924e337b213ad8bc000fc058f374d))

- **theme**: Submit the public forms only once
  ([`f95db40`](https://github.com/rero/rero-ils/commit/f95db40c6e206b7c625754e9b66bfafb374b52cf))

- **users**: No crash on reset link without email
  ([`4e54d10`](https://github.com/rero/rero-ils/commit/4e54d108446dc217c99e133d373353f30eca788f))

### Build System

- Bump rero-ils-ui to v21.3.1
  ([`3c92ecf`](https://github.com/rero/rero-ils/commit/3c92ecf5ffb0a541cb66c80154eafd8d890d2e03))

- Update dependencies
  ([`2115956`](https://github.com/rero/rero-ils/commit/211595655bbb8a0d0d0823988150a1b6fa5bc9dc))

### Chores

- **deps**: Update vulnerable dependencies
  ([`e1a071d`](https://github.com/rero/rero-ils/commit/e1a071da58c34919eeee4fd8f8864365e5f8f6e6))

### Testing

- **e2e**: Let circulation settle before leaving
  ([`0b3e94d`](https://github.com/rero/rero-ils/commit/0b3e94d98cb395439b17f65d7296a9cfeb148f37))

- **e2e**: Wait for the professional UI to load
  ([`5e331fd`](https://github.com/rero/rero-ils/commit/5e331fda001c796a8baa5d8ae362c6714f3a8b26))


## v1.30.0 (2026-10-13)

### Bug Fixes

- Invalidate permissions cache
  ([`82496db`](https://github.com/rero/rero-ils/commit/82496dbbd955fa0524ea143b2f7ceb038107d99b))

- Return 400 instead of 500 on invalid requests
  ([`c24daf4`](https://github.com/rero/rero-ils/commit/c24daf40f3611dc4a7ba9194ca277654c561503c))

- **acquisition**: Prevent CSV order export crash with deleted link
  ([`1effe18`](https://github.com/rero/rero-ils/commit/1effe18e1389bdcb326d7eba6015658b6d547055))

- **acquisition**: Round monetary float arithmetic to 2 decimal places
  ([`fa7f942`](https://github.com/rero/rero-ils/commit/fa7f942286cb3dd63fbcaecd3f59d5fc554f2fe2))

- **certificates**: Generate instead of versioning
  ([`42eae05`](https://github.com/rero/rero-ils/commit/42eae055b37a067158bd97cf3efde4ce8c09fa9e))

- **circulation**: Log the real scan transaction location
  ([`82c0547`](https://github.com/rero/rero-ils/commit/82c0547de1849a90b227a29fe0668a17acf7aa27))

- **circulation**: Restrict requests view by org
  ([`1a61c4f`](https://github.com/rero/rero-ils/commit/1a61c4fab1d8cf32bbc9e686a2d96ed0f269631c))

- **circulation**: Wrong status on at_desk cancel
  ([`1f535ff`](https://github.com/rero/rero-ils/commit/1f535ffb3f69bfafde213608b2992f85865e0359))

- **docker**: Set the UTF-8 locale dropped by the Python image since 3.13
  ([`2ea47a6`](https://github.com/rero/rero-ils/commit/2ea47a654507490242005bcac757372f27214cce))

- **documents**: Combine multiple new_acq filters
  ([`c49e366`](https://github.com/rero/rero-ils/commit/c49e366f6d553124e3b92e9bd2b93a3e389b1a21))

- **documents**: Count documents instead of holdings in org facet
  ([`eff7279`](https://github.com/rero/rero-ils/commit/eff727981ec1f18b9cbdb54f66a42be37f58d79f))

- **documents**: Invalidate permissions cache
  ([`d636812`](https://github.com/rero/rero-ils/commit/d6368125e093a29ecc703c4a7d4df9d661d5711f))

- **editor**: Expand single-line fields
  ([`09288f8`](https://github.com/rero/rero-ils/commit/09288f88680b1b4d6dcc05e419f28826221c870b))

- **entities**: Link MEF by identifier, not type
  ([`13e85b3`](https://github.com/rero/rero-ils/commit/13e85b383a994848dc247988c5e6a469396079d0))

- **entities**: Log replace_identified_by failures
  ([`fdfcbe9`](https://github.com/rero/rero-ils/commit/fdfcbe93988f0455327ea1418d22c54184d77aaa))

- **entities**: Query each MEF type endpoint
  ([`3a1b3f3`](https://github.com/rero/rero-ils/commit/3a1b3f31093142ab687412e46ae815752aa98018))

- **files**: Allow the file metadata extraction
  ([`25d1f46`](https://github.com/rero/rero-ils/commit/25d1f4673c639c2dc16b5d0a21c39ba112389188))

- **harvester**: Read Memovs genreForm as a list
  ([`808824e`](https://github.com/rero/rero-ils/commit/808824e338e1cc5a38bf5639b18e8bc4ddb35ee4))

- **harvester**: Stop skipping Memovs records
  ([`ecd455d`](https://github.com/rero/rero-ils/commit/ecd455dc0710f80e17c8e2e3bc94afd6c3c14e4e))

- **header**: Keep mobile menu visible in header
  ([`9f76e0a`](https://github.com/rero/rero-ils/commit/9f76e0add0b4f142a6bbec84abec664a1e976385))

- **holdings**: Harden serial issue inheritance
  ([`c55fafb`](https://github.com/rero/rero-ils/commit/c55fafb5bb73bfefea0480c42076486b5d53ff6e))

- **ill**: Validate form before confirmation
  ([`229dd31`](https://github.com/rero/rero-ils/commit/229dd3170871c4599ef165be8d72df91cb9f1003))

- **ill-requests**: Add pickup location name in serializer
  ([`b0d317f`](https://github.com/rero/rero-ils/commit/b0d317ffe759a387dfb43a9b40f2d76c1d5e3d5e))

- **imports**: Initialize status fields, strengthen callable guard and rename shadowed builtins
  ([`1d0ca44`](https://github.com/rero/rero-ils/commit/1d0ca442ce1b1e85184c041ebe7cd0d41bf1cbbc))

- **indexer**: Ignore bulk index version conflicts
  ([`9cd8c23`](https://github.com/rero/rero-ils/commit/9cd8c233ef0074c5f209f0162cd8f89308da41fa))

- **items**: Display circulation information
  ([`3b9655d`](https://github.com/rero/rero-ils/commit/3b9655d4a06a005933836ba6d7a3a4f2df9d5be2))

- **items**: Remove role filter from serialiser
  ([`70db4de`](https://github.com/rero/rero-ils/commit/70db4de8643e65456749718c8fbab5a2054bac14))

- **patrons**: Drop empty entries in record links
  ([`5331692`](https://github.com/rero/rero-ils/commit/5331692b2db2b29b649241bf3b5424fa8083e499))

- **permissions**: Repair wiki edition permission
  ([`65ea9e9`](https://github.com/rero/rero-ils/commit/65ea9e957d16fb2d5f2eea58b67a79e9d6a2c31d))

- **requests**: Hide not received serial issues
  ([`292ec23`](https://github.com/rero/rero-ils/commit/292ec234999e9a9383aeb04aeb7cf2c2424f69a9))

- **scheduler**: Disable the harvest tasks
  ([`d14b318`](https://github.com/rero/rero-ils/commit/d14b31829db4ab839bef2699aa325f0117b17573))

- **scripts**: Kill every child on Ctrl-C
  ([`b7974ca`](https://github.com/rero/rero-ils/commit/b7974ca0778ecdf25c0e78bac25ef964b8908e86))

- **scripts**: Remove duplicated setup tail
  ([`754cbdd`](https://github.com/rero/rero-ils/commit/754cbdd645e1dd643a99c587f3d317c946fe3e32))

- **search**: Allow Lucene/MARC special chars in query strings
  ([`edbd95e`](https://github.com/rero/rero-ils/commit/edbd95eecbd31acd3dae69ece22c166d89228045))

- **sru**: Swap creator and contributor role lists
  ([`86a6ed9`](https://github.com/rero/rero-ils/commit/86a6ed96d56c80fa0136efa263a442fccfea4d1a))

- **tests**: Improve test suite quality
  ([`2effdad`](https://github.com/rero/rero-ils/commit/2effdad58a699b7eb12e2c842b3bbf9a52db1e3b))

- **theme**: Skip rero-ils-ui bundle on the login page
  ([`4e2bf27`](https://github.com/rero/rero-ils/commit/4e2bf27319e88d88bb2d3b1b4c8ac832372b9363))

- **users**: No reset password email on creation
  ([`b583dd9`](https://github.com/rero/rero-ils/commit/b583dd9237d44631b542e4d753bf6cd785217a5b))

### Build System

- Update dependencies
  ([`f27e76f`](https://github.com/rero/rero-ils/commit/f27e76f3ab03ec869debe135efe96243ac4ecd77))

- **deps**: Run python-semantic-release through uvx
  ([`47321cb`](https://github.com/rero/rero-ils/commit/47321cb2bb9137fc3b41859e4c8864d23bb2eab6))

- **scripts**: Use pnpm in russian_dolls
  ([`801cf42`](https://github.com/rero/rero-ils/commit/801cf4289f1843cb48fa1c8e351f6a6ea11a9b7a))

### Chores

- Additional v1.30.0 translations
  ([`c938176`](https://github.com/rero/rero-ils/commit/c938176b39b1f603ea9ef74563fca5ad3e85d360))

- Bump rero-ils-ui to 21.3.0
  ([`efdc7ce`](https://github.com/rero/rero-ils/commit/efdc7cec7dd952e47dc279225ac57ba016b30a89))

- Translate v1.30.0
  ([`545f459`](https://github.com/rero/rero-ils/commit/545f459fc7e93f843b9a48bcd7e8eef7d848b984))

- Update cryptography to v50
  ([`60aa5de`](https://github.com/rero/rero-ils/commit/60aa5dee5dd0f660f6d68d4706fe1928cea666e8))

- Update dependencies
  ([`c5c0b08`](https://github.com/rero/rero-ils/commit/c5c0b0814e82d1718071a2764388eb5bef7a3c37))

- Update dependencies
  ([`caae18f`](https://github.com/rero/rero-ils/commit/caae18f10f665c7e03a38d864b8b9dbee3a411ef))

- Update dependencies
  ([`9a7aac6`](https://github.com/rero/rero-ils/commit/9a7aac6ecddcff97d890196910076f277c1c002d))

- Update dependencies
  ([`e70108f`](https://github.com/rero/rero-ils/commit/e70108fd28d60ea0a8e7eebd3ffb17845359fd0c))

- Update dependencies
  ([`048f7d7`](https://github.com/rero/rero-ils/commit/048f7d7a619f21870478a99cd677410b235a622c))

- **docker**: Remove the unused postgres build
  ([`0ada5f5`](https://github.com/rero/rero-ils/commit/0ada5f5d37c4675b795f8b36128c9842797471bd))

- **jsonschemas**: Add step and type to integer fields widgets
  ([`2d290c4`](https://github.com/rero/rero-ils/commit/2d290c4c007b5487182b5356b76076cc9f353fdf))

- **languages**: Remove dutch as preferred language
  ([`0ed4201`](https://github.com/rero/rero-ils/commit/0ed420176f049410d23f4b985e0fc74215bb4d59))

### Code Style

- Add missing license headers
  ([`e2239e2`](https://github.com/rero/rero-ils/commit/e2239e2cec3157716f3f54967583fbac1a723ff0))

### Continuous Integration

- Add a license header check
  ([`90851d7`](https://github.com/rero/rero-ils/commit/90851d7b45d067d990c7656bb0040318c0491068))

- Add the continuous localization workflow
  ([`bb1a0c0`](https://github.com/rero/rero-ils/commit/bb1a0c0a558d1f6cb94d7d77c37663aa8ff6b05a))

- Bump actions to latest versions
  ([`0ac8e2a`](https://github.com/rero/rero-ils/commit/0ac8e2a1500a17ca0494ca56f154501d681f7f1b))

- Bump astral-sh/setup-uv from 9.0.0 to 10.0.1
  ([`504fa56`](https://github.com/rero/rero-ils/commit/504fa5630f6b2d52a16bb983705e36ed2c8dd5a4))

### Documentation

- Add a readable code review command
  ([`e3acd43`](https://github.com/rero/rero-ils/commit/e3acd43378cdb6f5cb7bb4601bf6e48b00452de0))

- Keep only non-derivable rules in CLAUDE.md
  ([`6a6006f`](https://github.com/rero/rero-ils/commit/6a6006f71f5bbf4abdbdc641a774a08b89ff3f05))

- Move commit rules into a Claude skill
  ([`7328605`](https://github.com/rero/rero-ils/commit/732860598d28f4e23b3e6ca3e1b8ac66abee6c24))

### Features

- Adapt the help pages to flask-wiki 4
  ([`752c631`](https://github.com/rero/rero-ils/commit/752c631acc14dc9509621d9de34759db31baa743))

- Add reset password link to welcome email
  ([`3eef713`](https://github.com/rero/rero-ils/commit/3eef7138e0f7e257b643d75dea4ef2149f606ed5))

- Migrate to Font Awesome Free v7
  ([`bf2ce86`](https://github.com/rero/rero-ils/commit/bf2ce86a23d4fb55ae12777faf680c3c85144731))

- **circulation**: Add requests exports
  ([`350810c`](https://github.com/rero/rero-ils/commit/350810cfe7405c3f6c0ada0d621768a9ac2922b6))

- **document**: Add exhibition_panel subtype
  ([`b6dd15b`](https://github.com/rero/rero-ils/commit/b6dd15b5b69226bbdeb9e5752054772fea85071b))

- **document**: Add toy subtype
  ([`931f1ac`](https://github.com/rero/rero-ils/commit/931f1ac92e388710249b39017d96a092e726b1ba))

- **documents**: Add bibliographic antecedent role
  ([`8b733f2`](https://github.com/rero/rero-ils/commit/8b733f2182f4cda657eeb88054ee3180b9321265))

- **documents**: Add everywhere search target
  ([`e90e602`](https://github.com/rero/rero-ils/commit/e90e602bf91d934240cee6f0159b9f999fe59496))

- **documents**: Extend the language script list
  ([`de4e805`](https://github.com/rero/rero-ils/commit/de4e8052947ecc367e43e7de329dfe21c1d58f25))

- **documents**: Link to pro view for librarians
  ([`1c5c508`](https://github.com/rero/rero-ils/commit/1c5c508d8f5d03f3fb251b295c093c49ee4ee6e2))

- **exports**: Add XLSX exports
  ([`03f2dd1`](https://github.com/rero/rero-ils/commit/03f2dd14418d2744242ea33745d3ff589ecca523))

- **fees**: Distinguish fee library contexts
  ([`e367805`](https://github.com/rero/rero-ils/commit/e367805015d69d3d8b096f6d289a4f3acaa531ea))

- **harvester**: Add Memovs audiovisual archives API
  ([`7f04833`](https://github.com/rero/rero-ils/commit/7f04833ec3226120d2118dca222325d14d0eb691))

- **items**: Export temporary location name
  ([`bcd584d`](https://github.com/rero/rero-ils/commit/bcd584d5b2d5f01f268f6326361a5029da4fe499))

- **loans**: Export item location pid of requests
  ([`fee14f8`](https://github.com/rero/rero-ils/commit/fee14f8e41475f90972bcc3dcd25673e79a154fe))

- **oauth**: Rework the authorisation page
  ([`98475bb`](https://github.com/rero/rero-ils/commit/98475bb575fef02ab7d871f72f81027562fc5cd5))

- **operation-logs**: Add date sort options
  ([`57b2f4d`](https://github.com/rero/rero-ils/commit/57b2f4d5d9e0c2c379bf1b3d439e7d3603197937))

- **patrons**: Add available languages to settings
  ([`32459b2`](https://github.com/rero/rero-ils/commit/32459b27e4bf3f7b0cb713add1655d593bb8cc71))

- **patrons**: Keep ill requests on deletion
  ([`689e60f`](https://github.com/rero/rero-ils/commit/689e60fc487f787ae81728b8c633ecca437e3b9f))

- **patrons**: Send welcome email
  ([`49c855c`](https://github.com/rero/rero-ils/commit/49c855c70a756d7cfb91fd6c8413731a64b82343))

- **stats**: Add publication year distribution
  ([`1ae4251`](https://github.com/rero/rero-ils/commit/1ae4251ed0b0b82610b5f2306ace88600a8dbdca))

### Performance Improvements

- **docker**: Speed up the dev and test stack
  ([`8ef67d4`](https://github.com/rero/rero-ils/commit/8ef67d4f88fc3c183ac5e78ec4167b20ac2ae6a1))

- **scripts**: Run the setup in nine processes
  ([`9fccd30`](https://github.com/rero/rero-ils/commit/9fccd30af441a875414f7799399214fe217ec7e0))

- **search**: Right-size the index shards
  ([`9747423`](https://github.com/rero/rero-ils/commit/9747423719712a2fc6a1f0cb8c5f3d52b7cd8bbc))

### Refactoring

- Remove legacy scripts and dead code
  ([`2599876`](https://github.com/rero/rero-ils/commit/25998760109616bf49b2e0e8769b49cfce5d96fd))

- Share the display language resolution
  ([`db8c299`](https://github.com/rero/rero-ils/commit/db8c299545cd1cb804604d815a8aaca677c28fe4))

- **api**: Serve hits.total as a plain integer
  ([`9f68446`](https://github.com/rero/rero-ils/commit/9f68446dd1271b530e9ad57b3a2bf4b61a944639))

- **records-rest**: Drop workarounds fixed upstream
  ([`445395f`](https://github.com/rero/rero-ils/commit/445395fd06d54a30d9d6e01e6d4270a1224bd12a))

- **users**: Remove dead code on user creation
  ([`0993d6b`](https://github.com/rero/rero-ils/commit/0993d6b59ab50f91ec4e3af7d644a1dbbb7f0afa))

### Testing

- Add new urllib3 exceptions
  ([`2567bc8`](https://github.com/rero/rero-ils/commit/2567bc88a1b99b4ee9842ecb26c611ec31d6fab1))

- Mock all MEF connections in tests
  ([`54d6d48`](https://github.com/rero/rero-ils/commit/54d6d48c0f4814f63372f2a82796a4232d467608))

- **documents**: Read hits.total as an integer
  ([`22d2039`](https://github.com/rero/rero-ils/commit/22d203973914c091093603993de25c96bff6637c))

- **e2e**: Add a console and network guard
  ([`92a3f56`](https://github.com/rero/rero-ils/commit/92a3f56d8bfaa32fac353c6f19253a00eee7defb))

- **e2e**: Replace Cypress with Playwright E2E tests
  ([`742f9dc`](https://github.com/rero/rero-ils/commit/742f9dc98914d916ef3d1429fd5975b9ad68c4d5))

- **e2e**: Upgrade the browsers, not the whole tree
  ([`273604b`](https://github.com/rero/rero-ils/commit/273604bb471812cd88c08b5179a65da7d7e6ed0f))

- **fees**: Read hits.total as a plain integer
  ([`f9759e4`](https://github.com/rero/rero-ils/commit/f9759e4fe36aa5288da9cd587a7c73958c605cf6))


## v1.29.0 (2026-07-14)

### Bug Fixes

- Error message when saving user
  ([`5bba404`](https://github.com/rero/rero-ils/commit/5bba404d39e3499a530989010de8ac1fa6115ed7))

- Normalize thumbnail size in courses
  ([`b91c89e`](https://github.com/rero/rero-ils/commit/b91c89e559875bbb7f39b65cd698fdedfd009e50))

- Remove unused static_folder from blueprints
  ([`9f222ef`](https://github.com/rero/rero-ils/commit/9f222efbca26184844a37a45f4204cfbb20344ba))

- **acquisition**: Allow cancelling the last non-received order line
  ([`05886c1`](https://github.com/rero/rero-ils/commit/05886c19dbb7962846d015505e06cf4cd45e16be))

- **acquisition**: Prevent stale browser caching of order data
  ([`c35a863`](https://github.com/rero/rero-ils/commit/c35a86321feba04c950023b929697b3d28fa40f1))

- **cli**: Make index date filters UTC-aware
  ([`b9d2d2a`](https://github.com/rero/rero-ils/commit/b9d2d2a693e0d137f13d1b90609c7ab8953872f8))

- **docker**: Raise Elasticsearch mem_limit to avoid OOM kills
  ([`7f00f7f`](https://github.com/rero/rero-ils/commit/7f00f7f275d2bfa001c2a10272b22419f9aafea4))

- **documents**: Allow delete for rolled-over orders
  ([`baa6df1`](https://github.com/rero/rero-ils/commit/baa6df1eefd92c621aa54df3b88084d7bd33b06c))

- **ext**: Return 409 on concurrent PUT instead of 500
  ([`f74f45c`](https://github.com/rero/rero-ils/commit/f74f45cf830f763601924041d568d87ea65deb6d))

- **files**: Read and write text as UTF-8 regardless of host locale
  ([`958113e`](https://github.com/rero/rero-ils/commit/958113ebc9c905d47bb610581d2a5ce74868651a))

- **homepage**: Allow class attributes in the HTML blocks
  ([`5723dbd`](https://github.com/rero/rero-ils/commit/5723dbdd9d17b75dc0567ae4a191117b4bfea2c0))

- **homepage**: Do not display "None" for orgs without a placeholder
  ([`bfb21ff`](https://github.com/rero/rero-ils/commit/bfb21ffa29511c4288cb057d0cd2992b14d811f2))

- **homepage**: Drive the frontpage cascade by organisation view
  ([`eb13def`](https://github.com/rero/rero-ils/commit/eb13def8f6571fbd0d3e5a674f12c9b32bf45f09))

- **homepage**: Remove links to deleted templates
  ([`27f8347`](https://github.com/rero/rero-ils/commit/27f8347eccbd4bf0d6920f3e8b117ca3c4ca98c3))

- **homepage-editor**: Add homepage mapping
  ([`1627da6`](https://github.com/rero/rero-ils/commit/1627da6ff88a4bbfa08478f0de892cd7d450df67))

- **local_fields**: Permission is dependent of the linked resource
  ([`388aae0`](https://github.com/rero/rero-ils/commit/388aae0c6b725aceb79b65bde7d1692ef7cb3328))

- **login**: Toggle password visibility
  ([`0d795a8`](https://github.com/rero/rero-ils/commit/0d795a83de66cfdcaac01ccf505db4a224b6cb58))

- **organisation**: Fix jsonschema and incorrect translation
  ([`3c7d1aa`](https://github.com/rero/rero-ils/commit/3c7d1aa1b27fcfe7964e63f4901584d44352e300))

- **patrons**: Avoid duplicate operation log on update
  ([`e491fbc`](https://github.com/rero/rero-ils/commit/e491fbca88091971ce342336b79dd8db925dfb5a))

- **stats**: Aggregate owning_location by PID with name fallback
  ([`55c4720`](https://github.com/rero/rero-ils/commit/55c47201f7d53d0cde19787d46783046dee029dc))

- **stats**: Document owning_lib distribution also counts files
  ([`3acf987`](https://github.com/rero/rero-ils/commit/3acf9876d88d3003a5acdc1cc05b2a31c1fb6409))

- **theme**: Repair broken CSS files and demo assets
  ([`9fab098`](https://github.com/rero/rero-ils/commit/9fab0989699113ec93d651da43323aec4361b3a6))

### Build System

- Bump rero-ils-ui to v21.1.0
  ([`8c913cd`](https://github.com/rero/rero-ils/commit/8c913cdc2e694db1cc2f23a8cbca536d23c4f6d6))

- Update dependencies
  ([`46e5ff3`](https://github.com/rero/rero-ils/commit/46e5ff37ca6be09f4f3ad7ef51a82500c926f3e3))

- Update dependencies
  ([`9666faf`](https://github.com/rero/rero-ils/commit/9666fafcbe5269a54fcd64ac87e5902a13a6f90b))

### Chores

- Translate v1.29.0
  ([`0a3eb48`](https://github.com/rero/rero-ils/commit/0a3eb489dece339c23d3c5a930b82e91bb8e3443))

- Update dependencies
  ([`cfb4c4f`](https://github.com/rero/rero-ils/commit/cfb4c4fe6f0ccc02b6d5f534c16b65a146db2a2a))

- Update dependencies
  ([`f18bd05`](https://github.com/rero/rero-ils/commit/f18bd0570738bca21b68d223ecdfc05ef4074cd9))

- Update digital services URL for Bulle homepage
  ([`9837188`](https://github.com/rero/rero-ils/commit/9837188b1b241ba922621908bf0546f75fc34857))

- Update Python to 3.14 and invenio deps
  ([`994996e`](https://github.com/rero/rero-ils/commit/994996ed05d486e863967c662e16bd9b536751b0))

- **filter**: Fix the translation when it's a list
  ([`c586a9b`](https://github.com/rero/rero-ils/commit/c586a9b619a1ffff3eaac7234d45c95c8bb05244))

### Code Style

- Replace verbose license headers with SPDX tags
  ([`b186c34`](https://github.com/rero/rero-ils/commit/b186c34916302331dccfa50989bc6a4e24a43169))

### Continuous Integration

- Add automatic release workflow
  ([`db24d20`](https://github.com/rero/rero-ils/commit/db24d20a65ee9f6e509427bb6629e989ac394fa3))

### Documentation

- Update CLAUDE.md with behavioural guidelines
  ([`b0ee2a3`](https://github.com/rero/rero-ils/commit/b0ee2a34e6f67c4a913d8a8b470131d57d76a531))

### Features

- **homepage-editor**: Editable homepage
  ([`57039d5`](https://github.com/rero/rero-ils/commit/57039d5ba039069c6c9afc6dc8b39ee25ee37ead))

- **organisations**: Make patron_cleanup optional in the editor
  ([`9f03a4c`](https://github.com/rero/rero-ils/commit/9f03a4cce9186060b2b81894ab21f11ced178781))

- **patrons**: Add task for automatic deletion of inactive patrons
  ([`2711e02`](https://github.com/rero/rero-ils/commit/2711e02898e07a93faa1689404fb5d4367a39bc6))

- **patrons**: Wire operation logs and add ILL requests to deletion checks
  ([`4ee1781`](https://github.com/rero/rero-ils/commit/4ee17817626de96fc4d8893a44cf67b6d24ae9c3))

- **sru**: Add result sets, record schema negotiation and CQL 1.2
  ([`23a4356`](https://github.com/rero/rero-ils/commit/23a43568173f5af0fac8d25f6bc22ab826840d2f))

- **stats**: Add item_type distribution for number of items
  ([`4c6c941`](https://github.com/rero/rero-ils/commit/4c6c9418f42284acdf9af920ca34a37dba7e1056))

### Refactoring

- **modules**: Remove Python type annotations
  ([`927447a`](https://github.com/rero/rero-ils/commit/927447a90e87dc6cadbf371c750b7e6bd54bd13d))

- **search**: Rename all ES identifiers to search equivalents
  ([`905157d`](https://github.com/rero/rero-ils/commit/905157d8d19334ffad6b8a46c322ecd1f72205d5))

- **theme**: Replace node_assets with angular_assets for Angular 21
  ([`d87f0b6`](https://github.com/rero/rero-ils/commit/d87f0b6569a916492883d3e444fd1b1df8b9fcb1))

### Testing

- Fix flaky operation log test
  ([`54b3c47`](https://github.com/rero/rero-ils/commit/54b3c47989ae3541122b4f45efc755605fbc4076))


## [v1.28.0](https://github.com/rero/rero-ils/tree/v1.28.0) (2026-04-23)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.27.1...v1.28.0)

**New features:**

- feat(thumbnails): add cover image support with rero-invenio-thumbnails [#4018](https://github.com/rero/rero-ils/pull/4018) (by @rerowep)
- feat(documents): add async cover image support with Redis queue [#4067](https://github.com/rero/rero-ils/pull/4067) (by @rerowep)
- Patrons list: add a "not expired" filter [#4043](https://github.com/rero/rero-ils/issues/4043) (by @PascalRepond)
- feat(locations): add a public note field [#4040](https://github.com/rero/rero-ils/pull/4040) (by @PascalRepond)
- feat(documents): allow deletion when acq order lines are terminal [#3818](https://github.com/rero/rero-ils/pull/3818) (by @rerowep)
- feat(theme): add local custom CSS and logos [#4021](https://github.com/rero/rero-ils/pull/4021) (by @rerowep)
- feat: auto-remove temporary item type on scan [#4008](https://github.com/rero/rero-ils/pull/4008) (by @PascalRepond)

**Enhancements:**

- Stat reports: add patron_local_codes distrib for circulation and patrons reports [#4050](https://github.com/rero/rero-ils/issues/4050)
- Inventory list: sorting by call_number should also use inherited call_numbers [#4009](https://github.com/rero/rero-ils/issues/4009)
- Anonymise loans 12 months after closure instead of 3/6 months [#4042](https://github.com/rero/rero-ils/issues/4042)
- Late issues: display a filter for "0 claims" [#4015](https://github.com/rero/rero-ils/issues/4015) (by @PascalRepond)
- Display item-issue sort date in brief and detailed views [#4032](https://github.com/rero/rero-ils/issues/4032) (by @PascalRepond)
- feat(sru): enhance CQL search capabilities and performance [#4027](https://github.com/rero/rero-ils/pull/4027) (by @rerowep)

**Fixes:**

- fix(sru): do not export masked and draft documents [#4086](https://github.com/rero/rero-ils/pull/4086) (by @PascalRepond)
- fix(broker): harden RabbitMQ and Redis connections [#4079](https://github.com/rero/rero-ils/pull/4079) (by @rerowep)
- fix(documents): reindex all items of a document [#4082](https://github.com/rero/rero-ils/pull/4082) (by @rerowep)
- Public patron profile: reload contributors when switching organisations [#4020](https://github.com/rero/rero-ils/issues/4020)
- Import from the web: Import (except GND) all subjects/genreForms in subjects_imported [#4010](https://github.com/rero/rero-ils/issues/4010) (by @rerowep)
- fix: route non-gnd 655 fields to genreForm_imported [#4069](https://github.com/rero/rero-ils/pull/4069) (by @PascalRepond)
- fix(circulation): prevent test failures after 23:00 UTC [#4038](https://github.com/rero/rero-ils/pull/4038) (by @rerowep)
- fix(location): remove minItems on public note [#4052](https://github.com/rero/rero-ils/pull/4052) (by @PascalRepond)
- fix(documents): fix subject imports routing condition [#4035](https://github.com/rero/rero-ils/pull/4035) (by @rerowep)
- refactor(items): split issue sort_date display from ES sort key [#4034](https://github.com/rero/rero-ils/pull/4034) (by @PascalRepond)
- fix(editor): display document notes as text areas [#4033](https://github.com/rero/rero-ils/pull/4033) (by @PascalRepond)

**Other changes:**

- docs: update "remove temp item type" hint [#4073](https://github.com/rero/rero-ils/pull/4073) (by @PascalRepond)
- docs(user): fix loan history description to reflect the new policy [#4076](https://github.com/rero/rero-ils/pull/4076) (by @PascalRepond)
- docs: add CLAUDE.md instructions [#4048](https://github.com/rero/rero-ils/pull/4048) (by @PascalRepond)
- docs: consolidate config and relocate wiki content [#4039](https://github.com/rero/rero-ils/pull/4039) (by @PascalRepond)
- chore(deps): Bump werkzeug from 3.1.5 to 3.1.6 [#4037](https://github.com/rero/rero-ils/pull/4037) (by @dependabot[bot])
- chore: remove unused Invenio default files and Sphinx infrastructure [#4036](https://github.com/rero/rero-ils/pull/4036) (by @PascalRepond)
- chore: fix vulnerability alerts [#4072](https://github.com/rero/rero-ils/pull/4072) (by @PascalRepond)

## [v1.27.1](https://github.com/rero/rero-ils/tree/v1.27.1) (2026-02-09)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.27.0...v1.27.1)

**Fixes:**

- chore: update rero-ils-ui to fix error in acquisition editors (by @PascalRepond)
- chore(deps): pin setuptools<82 and fix ruff errors [#4028](https://github.com/rero/rero-ils/issues/4028) (by @rerowep)

## [v1.27.0](https://github.com/rero/rero-ils/tree/v1.27.0) (2026-01-20)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.26.0...v1.27.0)

**New features:**

- feat(import): add Cambridge [#4002](https://github.com/rero/rero-ils/pull/4002) (by @rerowep)
- Circulation: create a `scan_item` operation_log [#3634](https://github.com/rero/rero-ils/issues/3634) (by @rerowep)

**Enhancements:**

- Files: display a link to the collections (search) in the document detailed view [#3994](https://github.com/rero/rero-ils/issues/3994) (by @jma)
- Request button (public UI): show info if the request limit is reached [#3985](https://github.com/rero/rero-ils/issues/3985)
- Enhance holdings-items display for perfs and extendability [#3910](https://github.com/rero/rero-ils/issues/3910) (by @Garfield-fr)
- refact(permissions): add codes to can request api [#3992](https://github.com/rero/rero-ils/pull/3992) (by @jma)

**Fixes:**

- Rollover: order line creation can fail because of validation [#3996](https://github.com/rero/rero-ils/issues/3996) (by @rerowep)
- Library facet not filtered dynamically [#3995](https://github.com/rero/rero-ils/issues/3995) (by @rerowep)
- Local fields can be added to items or holdings belonging to other libraries [#1706](https://github.com/rero/rero-ils/issues/1706)
- SIP2: fix messages translations [#3423](https://github.com/rero/rero-ils/issues/3423) (by @jma)
- Holdings predictions: irregular frequency error for preview [#3850](https://github.com/rero/rero-ils/issues/3850) (by @PascalRepond)
- RIS export: wrong file structure when a document has multiple types [#3978](https://github.com/rero/rero-ils/issues/3978) (by @PascalRepond)
- fix(item_types): prevent deletion when linked to serial/electronic holdings [#4007](https://github.com/rero/rero-ils/pull/4007) (by @PascalRepond)
- fix(scheduler): corrects enabling disabling of scheduled tasks [#3988](https://github.com/rero/rero-ils/pull/3988) (by @rerowep)
- chore: update frontpage link to National Library (global and vs) [#3987](https://github.com/rero/rero-ils/pull/3987) (by @PascalRepond)
- fix(mappings): ensure schema completeness across all modules [#4017](https://github.com/rero/rero-ils/pull/4017) (by @rerowep)

**Other changes:**

- chore(deps): Bump pip from 25.3 to 26.0 [#4023](https://github.com/rero/rero-ils/pull/4023) (by @PascalRepond)
- fix(fixtures): update entities and documents [#4001](https://github.com/rero/rero-ils/pull/4001) (by @rerowep)
- chore: update dependencies [#4000](https://github.com/rero/rero-ils/pull/4000) (by @rerowep)
- chore: update dependencies [#3990](https://github.com/rero/rero-ils/pull/3990) (by @PascalRepond)

## [v1.26.0](https://github.com/rero/rero-ils/tree/v1.26.0) (2025-10-22)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.25.2...v1.26.0)

**New features:**

- feat: import DNB subjects as MEF links [#3896](https://github.com/rero/rero-ils/pull/3896) (by @rerowep)
- feat(import): add HelveticAll [#3913](https://github.com/rero/rero-ils/pull/3913) (by @PascalRepond)
- feat(collections): enhance detailed view [#3912](https://github.com/rero/rero-ils/pull/3912) (by @PascalRepond)
- Remove an item from linked collections automatically on delete [#3911](https://github.com/rero/rero-ils/issues/3911) (by @rerowep)
- Display own barcode from the public app [#3838](https://github.com/rero/rero-ils/issues/3838) (by @Garfield-fr)
- Limit the number of requests same as the number of checkouts limit [#2574](https://github.com/rero/rero-ils/issues/2574) (by @PascalRepond)
- Display descriptive page titles in the pro UI [#3747](https://github.com/rero/rero-ils/issues/3747) (by @Garfield-fr)

**Enhancements:**

- fix(collections): restrict adding items of selected libraries [#3968](https://github.com/rero/rero-ils/pull/3968) (by @PascalRepond)
- Not all locations displayed in the library facet [#2658](https://github.com/rero/rero-ils/issues/2658) (by @jma, @rerowep)
- operation_logs: index notif reminder_counter [#3971](https://github.com/rero/rero-ils/issues/3971) (by @PascalRepond)
- Uniformize configuration prefix [#3478](https://github.com/rero/rero-ils/issues/3478) (by @PascalRepond)
- Add "request_start_date" and "request_expired_date" into operation logs [#3351](https://github.com/rero/rero-ils/issues/3351) (by @PascalRepond)

**Fixes:**

- fix(patron_type): add missing request limits to ES mapping [#3980](https://github.com/rero/rero-ils/pull/3980) (by @PascalRepond)
- docs: remove confusing indication in library emails [#3950](https://github.com/rero/rero-ils/pull/3950) (by @PascalRepond)
- fix(import): update UGent import url [#3945](https://github.com/rero/rero-ils/pull/3945) (by @PascalRepond)
- bug: plaintext email contains html tags [#3969](https://github.com/rero/rero-ils/issues/3969) (by @PascalRepond)
- It is possible to display and edit exhibitions/courses from other libraries and organisations [#2717](https://github.com/rero/rero-ils/issues/2717)
- Formatted string not translated in the interface [#3920](https://github.com/rero/rero-ils/issues/3920) (by @PascalRepond)
- Circulation: Expected fees transaction history sometimes not loading [#3957](https://github.com/rero/rero-ils/issues/3957)
- Circulation history: "Show more" button disappears [#3655](https://github.com/rero/rero-ils/issues/3655) (by @Garfield-fr)
- Quick receive: cannot edit or delete without reloading page [#3625](https://github.com/rero/rero-ils/issues/3625) (by @Garfield-fr)
- Serial holdings: cancelling an item delete hides the item [#3853](https://github.com/rero/rero-ils/issues/3853) (by @Garfield-fr)
- File upload error [#3936](https://github.com/rero/rero-ils/issues/3936) (by @rerowep)
- String not translated in autocomplete component [#3943](https://github.com/rero/rero-ils/issues/3943) (by @Garfield-fr)
- Request expire date filter incorrect [#3937](https://github.com/rero/rero-ils/issues/3937)
- Submit editor on "Enter" [#3939](https://github.com/rero/rero-ils/issues/3939)
- Pro UI: using quotation marks crashes the search bar [#3935](https://github.com/rero/rero-ils/issues/3935) (by @Garfield-fr)
- Document import: re-implement number of displayed results [#3929](https://github.com/rero/rero-ils/issues/3929) (by @Garfield-fr)
- Remove patron role [#931](https://github.com/rero/rero-ils/issues/931) (by @PascalRepond)
- Patron: country saved on wrong field if addresses are missing [#3504](https://github.com/rero/rero-ils/issues/3504)
- The circulation policy reminder is sometimes not correct [#3930](https://github.com/rero/rero-ils/issues/3930) (by @PascalRepond)
- Patron editor: "cannot manage role" error is not clear [#3733](https://github.com/rero/rero-ils/issues/3733) (by @Garfield-fr, @jma)
- fix(permissions): restrict the overdue APIs [#3951](https://github.com/rero/rero-ils/pull/3951) (by @jma)
- chore(fixtures): add predicted fees to fixtures [#3938](https://github.com/rero/rero-ils/pull/3938) (by @PascalRepond)
- fix(files): update nginx config on docker [#3933](https://github.com/rero/rero-ils/pull/3933) (by @PascalRepond)
- fix(documents): set the provision activity date [#3894](https://github.com/rero/rero-ils/pull/3894) (by @rerowep)
- fix(patron editor): make the `country` field bigger [#3927](https://github.com/rero/rero-ils/pull/3927) (by @PascalRepond)
- fix: remove multiple headers [#3923](https://github.com/rero/rero-ils/pull/3923) (by @PascalRepond)

**Other changes:**

- fix: remove webpack project [#3955](https://github.com/rero/rero-ils/pull/3955) (by @rerowep)
- fix(holding): ES timeout in process_late_issues [#3956](https://github.com/rero/rero-ils/pull/3956) (by @rerowep)
- chore(actions): auto-assign PR author [#3967](https://github.com/rero/rero-ils/pull/3967) (by @PascalRepond)
- fix(items): restore collections in item `get_links_to_me` [#3960](https://github.com/rero/rero-ils/pull/3960) (by @PascalRepond)
- scheduler: disable tasks for development [#3958](https://github.com/rero/rero-ils/pull/3958) (by @rerowep)
- fix(poe): correct server command for parameters [#3944](https://github.com/rero/rero-ils/pull/3944) (by @rerowep)
- chore(fixtures): remove auto_renewal in some circulation_policies [#3953](https://github.com/rero/rero-ils/pull/3953) (by @PascalRepond)
- fix(holding): remove duplicate code [#3946](https://github.com/rero/rero-ils/pull/3946) (by @rerowep)
- chore: update dependencies [#3942](https://github.com/rero/rero-ils/pull/3942) (by @PascalRepond)
- chore(dev): add ruff linter and formatter [#3884](https://github.com/rero/rero-ils/pull/3884) (by @PascalRepond)
- chore: replace poetry by uv  [#3883](https://github.com/rero/rero-ils/pull/3883) (by @jma)
- invenio: new version [#3897](https://github.com/rero/rero-ils/pull/3897) (by @rerowep)

## [v1.25.2](https://github.com/rero/rero-ils/tree/v1.25.2) (2025-07-22)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.25.1...v1.25.2)

**Fixes:**

- Regression: Missing notification info in circulation history [\#3888](https://github.com/rero/rero-ils/issues/3888) (by @Garfield-fr)
- Regression: wrong request disappears from the UI when deleted [\#3907](https://github.com/rero/rero-ils/issues/3907) (by @jma)
- Regression: Logout button in pro interface opens a new tab [\#3904](https://github.com/rero/rero-ils/issues/3904) (by @jma)
- Regression: editor validation messages not displayed [\#3900](https://github.com/rero/rero-ils/issues/3900) (by @Garfield-fr)
- Regression: "checkout denied" message displayed multiple times in circulation [\#3902](https://github.com/rero/rero-ils/issues/3902) (by @Garfield-fr)
- Regression: impossible to add a custom recipient when sending order/claim [\#3898](https://github.com/rero/rero-ils/issues/3898) (by @Garfield-fr)
- Error when deleting a holdings that still has items with fees [\#3651](https://github.com/rero/rero-ils/issues/3651)
- LOC import: Error 404 [\#3908](https://github.com/rero/rero-ils/issues/3908) (by @rerowep)
- Inventory list: wrong values for circulation operations in CSV export [\#3905](https://github.com/rero/rero-ils/issues/3905) (by @PascalRepond)
- Regression: professional document search should be filtered by organisation by default [\#3887](https://github.com/rero/rero-ils/issues/3887)
- Loans brief view: request_expire_date inconsistent [\#3886](https://github.com/rero/rero-ils/issues/3886) (by @PascalRepond)
- Item detailed view: request list displays wrong pickup location [\#3889](https://github.com/rero/rero-ils/issues/3889) (by @Garfield-fr)
- Vendors: display notes [\#3821](https://github.com/rero/rero-ils/issues/3821) (by @PascalRepond)
- Error when trying to add a local entity from "genreForm" field [\#3842](https://github.com/rero/rero-ils/issues/3842)
- Numpad "Enter" doesn't work in the main search bar [\#3890](https://github.com/rero/rero-ils/issues/3890) (by @PascalRepond)
- Select component placeholder not translated [\#3885](https://github.com/rero/rero-ils/issues/3885) (by @PascalRepond)
- fix(circulation): extend with no open date [\#3903](https://github.com/rero/rero-ils/pull/3903) (by @PascalRepond)
- ill requests: Fix populate document [\#3893](https://github.com/rero/rero-ils/pull/3893) (by @rerowep)
- import: fix LOC [\#3915](https://github.com/rero/rero-ils/pull/3915) (by @PascalRepond)
- fix: css z-index sticky [\#3878](https://github.com/rero/rero-ils/pull/3878) (by @Garfield-fr)
- fix(editor): canton field sizing [\#3899](https://github.com/rero/rero-ils/pull/3899) (by @PascalRepond)
- fix(circ_policy): fix patron_setting not translated [\#3876](https://github.com/rero/rero-ils/pull/3876) (by @PascalRepond)
- fix(tests): remove translation function in cipo tests [\#3917](https://github.com/rero/rero-ils/pull/3917) (by @PascalRepond)

## [v1.25.1](https://github.com/rero/rero-ils/tree/v1.25.1) (2025-07-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.25.0...v1.25.1)

**Fix:**

- fix(editor): impossible to save a textual genre_form entity [\#3881](https://github.com/rero/rero-ils/pull/3881) (by @PascalRepond)

## [v1.25.0](https://github.com/rero/rero-ils/tree/v1.25.0) (2025-06-27)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.24.1...v1.25.0)

**New feature:**

- Adapt backend for the new UI version (PrimeNG/Angular19) [\#3805](https://github.com/rero/rero-ils/pull/3805) (by @Garfield-fr & @jma)

**Enhancements:**

- Entities: Enhance autocomplete [\#3854](https://github.com/rero/rero-ils/issues/3854) (by @jma)
- Acquisitions: add ability to clear `parent_account` field [\#2875](https://github.com/rero/rero-ils/issues/2875) (by @jma)
- Acquisition accounts: allow extend/collapse of hierarchy [\#3771](https://github.com/rero/rero-ils/issues/3771) (by @jma)
- Circulation UI alerts auto-dismiss [\#3758](https://github.com/rero/rero-ils/issues/3758) (by @Garfield-fr)
- Add a new frontpage user message fonctionality [\#3697](https://github.com/rero/rero-ils/issues/3697) (by @rerowep)
- Add a `raw` subfield for call_numbers in document index [\#3833](https://github.com/rero/rero-ils/issues/3833) (by @PascalRepond)
- Disable the javascript requirement for login view [\#3826](https://github.com/rero/rero-ils/issues/3826) (by @jma)
- Public interface: always show search bar in the header [\#3811](https://github.com/rero/rero-ils/issues/3811) (by @rerowep)
- chore(jsonschemas): enhance main descriptions and remove useless $schemas descriptions [\#3840](https://github.com/rero/rero-ils/pull/3840) (by @PascalRepond)
- messages: Add message cli [\#3810](https://github.com/rero/rero-ils/pull/3810) (by @rerowep)
- files: change template and max_files_count [\#3808](https://github.com/rero/rero-ils/pull/3808) (by @rerowep)
- acquisition: add logging file to rollover cli [\#3801](https://github.com/rero/rero-ils/pull/3801) (by @rerowep)

**Fixes:**

- api harvester: fix timestamp [\#3862](https://github.com/rero/rero-ils/pull/3862) (by @rerowep)
- fix(csv serializers): enhance excel compatibility [\#3863](https://github.com/rero/rero-ils/issues/3863) (by @PascalRepond)
- fix(intended_audience): correct content of the dropdown [\#3869](https://github.com/rero/rero-ils/issues/3869) (by @PascalRepond)
- fix(babeltheque): prevent "more info" to display before the ng app [\#3871](https://github.com/rero/rero-ils/issues/3871) (by @PascalRepond)
- fix(acq_orders): order date facet content [\#3860](https://github.com/rero/rero-ils/issues/3860) (by @PascalRepond)
- fix(editor): autocomplete fields scrollheight [\#3861](https://github.com/rero/rero-ils/issues/3861) (by @PascalRepond)
- fix: null document pid in the patron transaction events index [\#3852](https://github.com/rero/rero-ils/issues/3852) (by @jma)
- Acquisitions: adding a receipt line right after order leads to an error 403 [\#3414](https://github.com/rero/rero-ils/issues/3414) (by @jma)
- late issues view: error 403 in console [\#3307](https://github.com/rero/rero-ils/issues/3307) (by @Garfield-fr)
- The shortcuts using a combination with shift are not working with QWERTY or QWERTZ keyboards. [\#1445](https://github.com/rero/rero-ils/issues/1445) (by @jma)
- The shortcuts using a combination with shift are not working with QWERTY or QWERTZ keyboards. [\#1445](https://github.com/rero/rero-ils/issues/1445) (by @jma)
- Local entities : genre/form field [\#3825](https://github.com/rero/rero-ils/issues/3825) (by @Garfield-fr)
- Acquisitions: wrong indentation when changing parent account to other level [\#2874](https://github.com/rero/rero-ils/issues/2874) (by @jma)
- Acquisitions: parent account dropdown should exclude current account and its children (error 500) [\#2873](https://github.com/rero/rero-ils/issues/2873) (by @jma)
- JSONschema editors: form `addons` are not translated [\#3547](https://github.com/rero/rero-ils/issues/3547) (by @PascalRepond)
- mappings: document_type in item is not updated on document change [\#3140](https://github.com/rero/rero-ils/issues/3140) (by @rerowep)
- URL size limited by uwsgi in certain deployments [\#3806](https://github.com/rero/rero-ils/issues/3806) (by @rerowep)
- Ebooks that do not exist in the provider are not correctly deleted/updated in ILS [\#3718](https://github.com/rero/rero-ils/issues/3718) (by @rerowep)
- Operation logs: anonymize notification recipient [\#3807](https://github.com/rero/rero-ils/issues/3807) (by @PascalRepond)
- Missing permissions on certain API endpoints [\#3740](https://github.com/rero/rero-ils/issues/3740) (by @rerowep)
- fix(entities): wrong date in public view [\#3843](https://github.com/rero/rero-ils/pull/3843) (by @PascalRepond)
- remote entities: fix sync [\#3823](https://github.com/rero/rero-ils/pull/3823) (by @rerowep)
- fix(stats): make active patrons period 12 months [\#3819](https://github.com/rero/rero-ils/pull/3819) (by @PascalRepond)
- fix(tests): fix test problems [\#3820](https://github.com/rero/rero-ils/pull/3820) (by @PascalRepond)
- monitoring: better timestamps [\#3799](https://github.com/rero/rero-ils/pull/3799) (by @rerowep)

**Other changes:**

- chore(tests): add exceptions [\#3864](https://github.com/rero/rero-ils/pull/3864) (by @PascalRepond)
- feat(permissions): change update receipts permissions [\#3870](https://github.com/rero/rero-ils/pull/3870) (by @jma)
- chore(permissions): add details for acquisition permissions [\#3872](https://github.com/rero/rero-ils/pull/3872) (by @jma)
- chore(user): update config for the datepicker [\#3874](https://github.com/rero/rero-ils/pull/3874) (by @Garfiled-fr)
- migration: create the database migration alembic file [\#3858](https://github.com/rero/rero-ils/pull/3858) (by @rerowep)
- migration: fixes and better code [\#3832](https://github.com/rero/rero-ils/pull/3832) (by @rerowep)
- fix(translations): use poetry commands [\#3844](https://github.com/rero/rero-ils/pull/3844) (by @PascalRepond)
- chore: update dependencies [\#3824](https://github.com/rero/rero-ils/pull/3824) (by @rerowep)
- cached: fix cached functions [\#3817](https://github.com/rero/rero-ils/pull/3817) (by @rerowep)
- chore: update dependencies [\#3815](https://github.com/rero/rero-ils/pull/3815) (by @rerowep)
- chore(fixtures): add missing serial acq settings [\#3803](https://github.com/rero/rero-ils/pull/3803) (by @PascalRepond)
- chore: delete Twitter link in test frontpage [\#3800](https://github.com/rero/rero-ils/pull/3800) (by @PascalRepond)

## [v1.24.1](https://github.com/rero/rero-ils/tree/v1.24.1) (2024-12-05)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.24.0...v1.24.1)

**Enhancements:**

- OAuth: return patron_pid in the scopes [\#3778](https://github.com/rero/rero-ils/issues/3778) (by @rerowep)
- Topics and places profesionnal detailed view: display authorized access point [\#3770](https://github.com/rero/rero-ils/issues/3770) (by @rerowep)
- Clarify login view [\#3789](https://github.com/rero/rero-ils/issues/3789) (by @PascalRepond)
- Periodically delete orphan harvested documents [\#3776](https://github.com/rero/rero-ils/issues/3776) (by @PascalRepond)
- Add user info to sentry errors [\#2734](https://github.com/rero/rero-ils/issues/2734) (by @rerowep)

**Fixes:**

- Pro entity detailed view: RERO data missing [\#3763](https://github.com/rero/rero-ils/issues/3763) (by @Garfield-fr, @rerowep)
- Acquisition receipt: Document without an identifier is not displayed correctly unless selected [\#3732](https://github.com/rero/rero-ils/issues/3732) (by @rerowep)
- Error when displaying a loan if the item has been deleted [\#3710](https://github.com/rero/rero-ils/issues/3710) (by @rerowep)
- Server error with incorrect viewcode [\#3711](https://github.com/rero/rero-ils/issues/3711) (by @rerowep)
- fix(inventory list): serialization error message [\#3783](https://github.com/rero/rero-ils/pull/3783) (by @PascalRepond)
- fix ebooks dojson language [\#3779](https://github.com/rero/rero-ils/pull/3779) (by @rerowep)

**Other changes:**

- chore: update dependencies [\#3792](https://github.com/rero/rero-ils/pull/3792) (by @rerowep)
- chore: update dependencies [\#3788](https://github.com/rero/rero-ils/pull/3788) (by @rerowep)
- chore: update dependencies [\#3782](https://github.com/rero/rero-ils/pull/3782) (by @PascalRepond)
- general: fix cached timeout [\#3775](https://github.com/rero/rero-ils/pull/3775) (by @rerowep)

## [v1.24.0](https://github.com/rero/rero-ils/tree/v1.24.0) (2024-11-07)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.23.1...v1.24.0)

**New features:**

- Add data migration tools [\#3766](https://github.com/rero/rero-ils/pull/3766) (by @jma)
- config: add GND to concepts and places [\#3736](https://github.com/rero/rero-ils/pull/3736) (by @rerowep)

**Enhancements:**

- Periodically clean up `_draft` documents [\#3761](https://github.com/rero/rero-ils/issues/3761) (by @rerowep)
- Allow more than two barcodes per patron [\#3745](https://github.com/rero/rero-ils/issues/3745) (by @PascalRepond)
- Circulation interface: display item's enumerationAndChronology [\#3744](https://github.com/rero/rero-ils/issues/3744) (by @PascalRepond)

**Fixes:**

- No thumbnail loaded for documents with any "electronicLocator" [\#3755](https://github.com/rero/rero-ils/issues/3755) (by @Garfield-fr)
- Harvested physical books are not displayed correctly in public UI [\#3738](https://github.com/rero/rero-ils/issues/3738) (by @rerowep)
- SIP2 returns None for a user/patron with any missing address field [\#3727](https://github.com/rero/rero-ils/issues/3727) (by @rerowep)

**Other changes:**

- fix(deps): fix safety [\#3762](https://github.com/rero/rero-ils/pull/3762) (by @jma)
- chore(prod): adapt VS frontpage [\#3757](https://github.com/rero/rero-ils/pull/3757) (by @PascalRepond)
- dependencies: fix vulnerabilites [\#3750](https://github.com/rero/rero-ils/pull/3750) (by @rerowep)
- fix(deps): fix safety [\#3756](https://github.com/rero/rero-ils/pull/3756) (by @PascalRepond)
- import: fix SLSP [\#3751](https://github.com/rero/rero-ils/pull/3751) (by @rerowep)
- test: fix coverage [\#3743](https://github.com/rero/rero-ils/pull/3743) (by @rerowep)
- tests: uses black [\#3674](https://github.com/rero/rero-ils/pull/3674) (by @rerowep)

## [v1.23.1](https://github.com/rero/rero-ils/tree/v1.23.0) (2024-08-26)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.23.0...v1.23.1)

**Enhancements:**

- Blank page on older OS/browser [\#3735](https://github.com/rero/rero-ils/issues/3735) (by @jma)
- Delete useless error log in entities dojson

## [v1.23.0](https://github.com/rero/rero-ils/tree/v1.23.0) (2024-08-12)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.22.1...v1.23.0)

**New features:**

- feat(circulation): automatic loan renewal [\#3691](https://github.com/rero/rero-ils/pull/3691) (by @PascalRepond)

**Enhancements:**

- Ebooks: Import `document_type` from Cantook/eBibliomedia [\#3692](https://github.com/rero/rero-ils/issues/3692) (by @rerowep)
- fix(circulation policies): improve data consistency [\#3729](https://github.com/rero/rero-ils/pull/3729) (by @PascalRepond)

**Fixes:**

- fix(editor): seriesStatement becoming invalid if deleted and re-added [\#3731](https://github.com/rero/rero-ils/issues/3731) (by @jma & @PascalRepond)
- loan tasks: ignore auto extend non extendable item [\#3728](https://github.com/rero/rero-ils/issues/3728) (by @jma & @PascalRepond)
- fix: favicon [\#3724](https://github.com/rero/rero-ils/issues/3724) (by @Garfield-fr)
- fix: font-src console error [\#3723](https://github.com/rero/rero-ils/pull/3723) (by @PascalRepond)
- Order line editor: cannot add a note [\#3709](https://github.com/rero/rero-ils/issues/3709) (by @jma & @PascalRepond)
- Error with role subfield when adding a contribution [\#3705](https://github.com/rero/rero-ils/issues/3705) (by @jma)
- Document editor: impossible to select one role if the field was unselected [\#3712](https://github.com/rero/rero-ils/issues/3712) (by @jma)
- SIP2: fix messages translations [\#3423](https://github.com/rero/rero-ils/issues/3423) (by @lauren-d)
- Entities are not correctly reindexed following document [\#3672](https://github.com/rero/rero-ils/issues/3672) (by @rerowep)
- Patron transaction events with a `owning_location` that has been deleted create errors in the fees views [\#3702](https://github.com/rero/rero-ils/issues/3702) (by @rerowep)
- sip2: fix patron language [\#3707](https://github.com/rero/rero-ils/pull/3707) (by @jma)
- SRU: fix fiction in 008 [\#3700](https://github.com/rero/rero-ils/pull/3700) (by @rerowep)

**Other changes:**

- chore(deprecation): update compose commands to v2 [\#3730](https://github.com/rero/rero-ils/pull/3730) (by @PascalRepond)
- chore: fix safety tests [\#3726](https://github.com/rero/rero-ils/pull/3726) (by @PascalRepond)
- ebooks: fix harvest max results [\#3719](https://github.com/rero/rero-ils/pull/3719) (by @rerowep)
- fix(tests): pin setuptools version [\#3720](https://github.com/rero/rero-ils/pull/3720) (by @PascalRepond)
- dependencies: fix vulnerabilities [\#3715](https://github.com/rero/rero-ils/pull/3715) and [\#3673](https://github.com/rero/rero-ils/pull/3673) (by @rerowep)

## [v1.22.1](https://github.com/rero/rero-ils/tree/v1.22.1) (2024-06-06)

**Fixes:**

- fix(editor): resolve contribution and subject required subfields [\#3696](https://github.com/rero/rero-ils/pull/3696) (by @Garfield-fr)

## [v1.22.0](https://github.com/rero/rero-ils/tree/v1.22.0) (2024-05-16)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.21.0...v1.22.0)

**New features:**

- Flash message at the check-in if the item in an active exhibition/course or in a temporary location [\#1321](https://github.com/rero/rero-ils/issues/1321) (by @Garfield-fr)
- Add in the item view a way to see the linked fees [\#3578](https://github.com/rero/rero-ils/issues/3578) (by @Garfield-fr)
- Documents: add a field to flag fiction documents [\#3356](https://github.com/rero/rero-ils/issues/3356) (by @rerowep)
- feat: babeltheque [\#3632](https://github.com/rero/rero-ils/pull/3632) (by @Garfield-fr)
- documents: add file support [\#3639](https://github.com/rero/rero-ils/pull/3639) (by @jma)

**Enhancements:**

- Delete legacy fields on items [\#3667](https://github.com/rero/rero-ils/issues/3667) (by @PascalRepond)
- Monitoring: standard usage warnings should be ignored in Sentry [\#3600](https://github.com/rero/rero-ils/issues/3600) (by @rerowep)
- Add an alert for pending request on request cancel [\#3571](https://github.com/rero/rero-ils/issues/3571) (by @Garfield-fr)
- Templates: `all_permissions` cannot delete private templates [\#3449](https://github.com/rero/rero-ils/issues/3449) (by @PascalRepond)
- Notifications: add circulation category to librarian notifications [\#3377](https://github.com/rero/rero-ils/issues/3377) (by @rerowep)
- items mapping: improve call_number search functionnality [\#3620](https://github.com/rero/rero-ils/issues/3620) (by @rerowep)
- Pro resources detailed views: enhancements [\#3618](https://github.com/rero/rero-ils/issues/3618) (by @Garfield-fr)
- Receipt line creation: UX improvements [\#3609](https://github.com/rero/rero-ils/issues/3609) (by @Garfield-fr)
- Search and import: loading bar is hidden [\#3565](https://github.com/rero/rero-ils/issues/3565) (by @Garfield-fr)
- documents: add 005 to marc21 dojson [\#3654](https://github.com/rero/rero-ils/pull/3654) (by @rerowep)
- patron_transaction_events: add item informations [\#3645](https://github.com/rero/rero-ils/pull/3645) (by @rerowep)
- schema: update some schemas for ngx-formly v6 [\#3595](https://github.com/rero/rero-ils/pull/3595) (by @Garfield-fr)

**Fixes:**

- fix(items): restore legacy checkout count [\#3689](https://github.com/rero/rero-ils/issues/3689) (by @PascalRepond)
- fix(babelio): fix tab name [\#3687](https://github.com/rero/rero-ils/issues/3687) (by @PascalRepond)
- fix(holdings): items inherit call numbers [\#3685](https://github.com/rero/rero-ils/issues/3685) (by @PascalRepond, @jma)
- fix(document): ebook display [\#3683](https://github.com/rero/rero-ils/pull/3683) (by @Garfield-fr)
- fix(ill): only show 6m+ ill if pending [\#3686](https://github.com/rero/rero-ils/issues/3686) (by @PascalRepond)
- Getting some jsonschema specific URL returns an error [\#2731](https://github.com/rero/rero-ils/issues/2731) (by @rerowep)
- Fiction field: change type [\#3677](https://github.com/rero/rero-ils/issues/3677) (by @rerowep)
- Editor: adding an element to a type array [\#3661](https://github.com/rero/rero-ils/issues/3661) (by @Garfield-fr)
- cataloging editor : contributor and subject fields : data deleted and duplicated [\#2625](https://github.com/rero/rero-ils/issues/2625)
- Search: exclusion operator doesn't work as expected for most fields [\#2971](https://github.com/rero/rero-ils/issues/2971) (by @jma)
- Item circulation history: wrong operation counts [\#3656](https://github.com/rero/rero-ils/issues/3656) (by @Garfield-fr, @PascalRepond)
- Improve the import when there are many identifiers [\#3118](https://github.com/rero/rero-ils/issues/3118) (by @Garfield-fr)
- documents: list export doesn't work with expert search enabled [\#3265](https://github.com/rero/rero-ils/issues/3265) (by @Garfield-fr)
- SIP2: fix messages translations [\#3423](https://github.com/rero/rero-ils/issues/3423) (by @lauren-d)
- Hide ILL requests older than 6 months in the patron views [\#3527](https://github.com/rero/rero-ils/issues/3527) (by @Garfield-fr)
- Import workflow for SLSP leads to a wrong document [\#2992](https://github.com/rero/rero-ils/issues/2992) (by @rerowep)
- Permalinks to pro searches add unwanted filter [\#3617](https://github.com/rero/rero-ils/issues/3617) (by @Garfield-fr)
- Document availabilty doesn't consider viewcode in public view [\#3619](https://github.com/rero/rero-ils/issues/3619)
- Deleting the last issue on a serial holding makes the "show more" link appear twice [\#2254](https://github.com/rero/rero-ils/issues/2254)
- The related documents field disappears when it goes from "link" to "label" [\#3071](https://github.com/rero/rero-ils/issues/3071) (by @Garfield-fr)
- Pro requests list: display temporary location [\#3611](https://github.com/rero/rero-ils/issues/3611) (by @Garfield-fr)
- Reasons not to delete items: "undefined collections" [\#3614](https://github.com/rero/rero-ils/issues/3614) (by @Garfield-fr)
- Checkin note should be displayed when an item is scanned in its owning library [\#3610](https://github.com/rero/rero-ils/issues/3610) (by @Garfield-fr)
- OAuth: user without patron returns error [\#3607](https://github.com/rero/rero-ils/issues/3607) (by @rerowep)
- Checkin transit item sometimes doesn't show patron info [\#3612](https://github.com/rero/rero-ils/issues/3612) (by @jma, @PascalRepond)
- fix(document): improve jsonschema oneOf [\#3665](https://github.com/rero/rero-ils/pull/3665) (by @Garfield-fr)
- loan: better anonymize function [\#3675](https://github.com/rero/rero-ils/pull/3675) (by @rerowep)
- test(stats): fix stats endpoint [\#3676](https://github.com/rero/rero-ils/pull/3676) (by @Garfield-fr)
- remote_entities: fix sync [\#3648](https://github.com/rero/rero-ils/pull/3648) (by @rerowep)
- import: fix work access point [\#3650](https://github.com/rero/rero-ils/pull/3650) (by @rerowep)
- facet: fix year [\#3605](https://github.com/rero/rero-ils/pull/3605) (by @rerowep)
- users: fix get REST API for a user without profile [\#3622](https://github.com/rero/rero-ils/pull/3622) (by @jma)
- fix(item): required and hide on expression [\#3627](https://github.com/rero/rero-ils/pull/3627) (by @Garfield-fr)
- patron: fix API /info [\#3615](https://github.com/rero/rero-ils/pull/3615) (by @rerowep)

**Other changes:**

- chore: remove version on docker files [\#3694](https://github.com/rero/rero-ils/issues/3694) (by @Garfield-fr)
- dependencies: fix safety check [\#3695](https://github.com/rero/rero-ils/issues/3695) (by @Garfield-fr)
- fix(tests): pin flask-mail due to breaking changes [\#3690](https://github.com/rero/rero-ils/issues/3690) (by @PascalRepond)
- dependencies: fix babel [\#3670](https://github.com/rero/rero-ils/pull/3670) (by @rerowep)
- chore: add google analytics configuration [\#3669](https://github.com/rero/rero-ils/pull/3669) (by @Garfield-fr)
- dependencies: fix vulnerabilites [\#3666](https://github.com/rero/rero-ils/pull/3666) (by @rerowep)
- dependencies: sentry-sdk error [\#3658](https://github.com/rero/rero-ils/pull/3658) (by @jma)
- remote_entities: remove bf:Agent [\#3604](https://github.com/rero/rero-ils/pull/3604) (by @rerowep)
- chore: update dependencies [\#3635](https://github.com/rero/rero-ils/pull/3635) (by @Garfield-fr)

## [v1.21.0](https://github.com/rero/rero-ils/tree/v1.21.0) (2024-02-19)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.20.0...v1.21.0)

**New features:**

- document: advanced search config and endpoint [\#3496](https://github.com/rero/rero-ils/pull/3496) (by @Garfield-fr)
- Add a `new_acquisition` facet in the document search [\#3525](https://github.com/rero/rero-ils/issues/3525) (by @Garfield-fr)
- Show item information on check-in with no active loan [\#3512](https://github.com/rero/rero-ils/issues/3512) (by @Garfield-fr)
- Patron search: add an new facet status 'active/expired'. [\#2715](https://github.com/rero/rero-ils/issues/2715) (by @Garfield-fr)
- Circulation-loans: add a sort by location and a toggle 'collapse details' [\#2616](https://github.com/rero/rero-ils/issues/2616) (by @Garfield-fr)

**Enhancements:**

- PartOf: some numbering fields should be strings instead of integers [\#3570](https://github.com/rero/rero-ils/issues/3570) (by @PascalRepond)
- Document import: infinite loading when a remote repository is down [\#3564](https://github.com/rero/rero-ils/issues/3564) (by @rerowep & @Garfield-fr)
- Upgrade to Flask>2.0.0 [\#3441](https://github.com/rero/rero-ils/issues/3441) (by @jma)
- Improve entities navigation and links [\#3513](https://github.com/rero/rero-ils/issues/3513) (by @Garfield-fr)
- entities: improve search link generation [\#3537](https://github.com/rero/rero-ils/pull/3537) (by @Garfield-fr)
- Hide ILL requests older than 6 months in the patron views [\#3527](https://github.com/rero/rero-ils/issues/3527) (by @Garfield-fr)
- acquisition: improve sorting for vendors and orders [\#3490](https://github.com/rero/rero-ils/pull/3490) (by @lauren-d)
- user: create token cli [\#3575](https://github.com/rero/rero-ils/pull/3575) (by @rerowep)

**Fixes:**

- ill requests: fix facet filter not working [\#3602](https://github.com/rero/rero-ils/issues/3602) (by @PascalRepond)
- user: make the username editable from the UI [\#3598](https://github.com/rero/rero-ils/issues/3598) (by @jma)
- Operation log `cancel_request` is not created if the request has already been validated [\#3569](https://github.com/rero/rero-ils/issues/3569) (by @PascalRepond)
- Circulation: item in transit can wrongfully become at_desk [\#3403](https://github.com/rero/rero-ils/issues/3403) (by @PascalRepond)
- Bibliographic record : display of the host document's numbering [\#1818](https://github.com/rero/rero-ils/issues/1818) (by @PascalRepond)
- Item in transit sometimes marked as available [\#2827](https://github.com/rero/rero-ils/issues/2827) (by @PascalRepond)
- Patron view: total number of requests is incorrect [\#3568](https://github.com/rero/rero-ils/issues/3568) (by @PascalRepond)
- JSONschema editors: form `addons` are not translated [\#3547](https://github.com/rero/rero-ils/issues/3547) (by @Garfield-fr)
- It is possible to create a double barcode item [\#3540](https://github.com/rero/rero-ils/issues/3540) (by @Garfield-fr)
- Change password view: problem with certain characters [\#3405](https://github.com/rero/rero-ils/issues/3405) (by @jma)
- Pro patron history: checkout and renewal info missing [\#3529](https://github.com/rero/rero-ils/issues/3529) (by @Garfield-fr)
- Acquisition default date is not saved on item creation [\#3530](https://github.com/rero/rero-ils/issues/3530) (by @Garfield-fr)
- import: fix DNB subject [\#3584](https://github.com/rero/rero-ils/pull/3584) (by @rerowep)
- chore(translations): fix jinja2 extraction [\#3583](https://github.com/rero/rero-ils/pull/3583) (by @PascalRepond)
- import: fix SUDOC authors facette [\#3559](https://github.com/rero/rero-ils/pull/3559) (by @rerowep)
- ill requests: adapt facet label [\#3567](https://github.com/rero/rero-ils/pull/3567) (by @PascalRepond)
- scheduler: better timestamp [\#3562](https://github.com/rero/rero-ils/pull/3562) (by @rerowep)
- librarian stats: fix incorrect new active patrons [\#3561](https://github.com/rero/rero-ils/pull/3561) (by @PascalRepond)
- remote_entity: fix replace_identified_by task [\#3556](https://github.com/rero/rero-ils/pull/3556) (by @rerowep)
- remote entities: fix replace-identified-by task [\#3555](https://github.com/rero/rero-ils/pull/3555) (by @rerowep)
- items: fix orphean pid for invalidate records [\#3557](https://github.com/rero/rero-ils/pull/3557) (by @jma)
- stats: fix number of requests report [\#3558](https://github.com/rero/rero-ils/pull/3558) (by @jma)
- item: add library name on the circulation dump [\#3549](https://github.com/rero/rero-ils/pull/3549) (by @Garfield-fr)

**Other changes:**

- chore(dependencies): fix safety conflict [\#3581](https://github.com/rero/rero-ils/pull/3581) (by @PascalRepond)
- homepages: update rero+ clients homepages [\#3563](https://github.com/rero/rero-ils/pull/3563) (by @PascalRepond)

## [v1.20.0](https://github.com/rero/rero-ils/tree/v1.20.0) (2023-11-21)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.19.0...v1.20.0)

**New features:**

- Statistics configurations module [\#3532](https://github.com/rero/rero-ils/pull/3532) (by @jma)
- Import: add Renouvaud SRU import [\#3518](https://github.com/rero/rero-ils/issues/3518) (by @rerowep)

**Enhancements:**

- ill requests: improve status display [\#3503](https://github.com/rero/rero-ils/pull/3503) (by @PascalRepond)

**Fixes:**

- entity: Add verbose to sync-errors cli [\#3536](https://github.com/rero/rero-ils/pull/3536) (by @rerowep)
- Serials: items that are not received should not have a received_date [\#3457](https://github.com/rero/rero-ils/issues/3457) (by @rerowep)
- import: SLSP [\#3517](https://github.com/rero/rero-ils/pull/3517) (by @rerowep)
- user: fix size of country field on form [\#3484](https://github.com/rero/rero-ils/pull/3484) (by @Garfield-fr)
- notifications: set a maximum delay [\#3510](https://github.com/rero/rero-ils/pull/3510) (by @PascalRepond)
- import: fix BNF qualifier [\#3514](https://github.com/rero/rero-ils/pull/3514) (by @rerowep)
- remote_entities: fix ReplaceIdentifiedBy [\#3511](https://github.com/rero/rero-ils/pull/3511) (by @rerowep)
- General note label displayed even if the field doesn't exist [\#3523](https://github.com/rero/rero-ils/issues/3523) (by @Garfield-fr)
- notifications: process date has no timezone [\#3296](https://github.com/rero/rero-ils/issues/3296) (by @rerowep)
- Check-in view: patron information is not displayed anymore [\#3509](https://github.com/rero/rero-ils/issues/3509) (by @PascalRepond)
- Login location not displayed if only one affiliation [\#3477](https://github.com/rero/rero-ils/issues/3477) (by @Garfield-fr)
- dependencies: fix vulnerabilites [\#3515](https://github.com/rero/rero-ils/pull/3515) (by @rerowep)
- dependencies: fix security issues [\#3506](https://github.com/rero/rero-ils/pull/3506) (by @jma)
- dependencies: unlock redisbeat version [\#3500](https://github.com/rero/rero-ils/pull/3500) (by @PascalRepond)
- translations: fix untranslated strings [\#3502](https://github.com/rero/rero-ils/pull/3502) (by @PascalRepond)

## [v1.19.0](https://github.com/rero/rero-ils/tree/v1.19.0) (2023-10-10)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.18.0...v1.19.0)

**New features:**

- Add local entities management [\#3458](https://github.com/rero/rero-ils/pull/3458) (by @zannkukai)
- entities: add place [\#3456](https://github.com/rero/rero-ils/pull/3456) (by @rerowep)
- entities: add temporal [\#3455](https://github.com/rero/rero-ils/pull/3455) (by @rerowep)
- entity: add display for new types [\#3483](https://github.com/rero/rero-ils/pull/3483) (by @Garfield-fr)
- Circulation UI: display pickup location for at_desk check-in [\#3433](https://github.com/rero/rero-ils/issues/3433) (by @Garfield-fr)

**Enhancements:**

- entity: better replace_identified_by [\#3497](https://github.com/rero/rero-ils/issues/3497) (by @rerowep)
- entity: use in memory for sync task [\#3494](https://github.com/rero/rero-ils/pull/3494) (by @rerowep)
- cli: create_documents_with_items_lofis [\#3486](https://github.com/rero/rero-ils/issues/3486) (by @rerowep)
- Fix item sorting for standard holdings [\#2243](https://github.com/rero/rero-ils/issues/2243) (by @Garfield-fr)
- pro document detailed view: optimize item loading [\#3400](https://github.com/rero/rero-ils/issues/3400) (by @Garfield-fr)
- Improve global performance [\#3447](https://github.com/rero/rero-ils/pull/3447) (by @jma)
- circulation: optimize operations performance [\#3415](https://github.com/rero/rero-ils/issues/3415) (by @jma)
- ILL requests: order pickup locations by name in public form [\#3432](https://github.com/rero/rero-ils/issues/3432) (by @PascalRepond)
- Transaction history: change unclear "location" label [\#3440](https://github.com/rero/rero-ils/issues/3440) (by @PascalRepond)
- ILL requests: improve display in pro circulation UI [\#3419](https://github.com/rero/rero-ils/issues/3419) (by @zannkukai)
- admin interface: The status of the item is not updated after a request [\#2314](https://github.com/rero/rero-ils/issues/2314) (by @Garfield-fr)
- Order lines in the notifications are not in the same sequence than in the order detailed view [\#2653](https://github.com/rero/rero-ils/issues/2653) (by @Garfield-fr)
- document: improved display of genre form field [\#3444](https://github.com/rero/rero-ils/pull/3444) (by @Garfield-fr)
- acquisition: exclude harvested documents [\#3471](https://github.com/rero/rero-ils/pull/3471) (by @Garfield-fr)
- entity: better replace identifiedBy [\#3454](https://github.com/rero/rero-ils/pull/3454) (by @rerowep)
- stats: add tests [\#3462](https://github.com/rero/rero-ils/pull/3462) (by @jma)

**Fixes:**

- pricing stats: fix number of ill requests [\#3499](https://github.com/rero/rero-ils/pull/3499) (by @PascalRepond)
- notifications: fix availability delay [\#3491](https://github.com/rero/rero-ils/pull/3491) (by @PascalRepond)
- import: better contribution for SUDOC [\#3495](https://github.com/rero/rero-ils/pull/3495) (by @rerowep)
- Document import: subject `creator` is unexpected [\#3468](https://github.com/rero/rero-ils/issues/3468) (by @rerowep)
- Loans are displayed twice in the loan history [\#3469](https://github.com/rero/rero-ils/issues/3469) (by @Garfield-fr)
- IdRef links not created when import from Sudoc [\#3473](https://github.com/rero/rero-ils/issues/3473) (by @rerowep)
- Error sending an order when the language template is not configured [\#2714](https://github.com/rero/rero-ils/issues/2714) (by @Garfield-fr)
- Public view: The layout should change after expanding the result to global view [\#3136](https://github.com/rero/rero-ils/issues/3136) (by @Garfield-fr)
- Keyboard shortcut for `help` is hardlinked to the test instance [\#2825](https://github.com/rero/rero-ils/issues/2825) (by @Garfield-fr)
- stats: some circulation stats are incorrect because they also count notifications [\#3435](https://github.com/rero/rero-ils/issues/3435) (by @jma)
- UI: certain texts get unselected on keystroke [\#3276](https://github.com/rero/rero-ils/issues/3276) (by @Garfield-fr)
- Manual fees UI: problems with manual fees of type `overdue` [\#3438](https://github.com/rero/rero-ils/issues/3438)
- Request: Location with pickup location option disabled, still displayed as a pickup location [\#3404](https://github.com/rero/rero-ils/issues/3404) (by @zannkukai)
- Serial issue with status `expected` should not appear as available [\#3370](https://github.com/rero/rero-ils/issues/3370) (by @zannkukai)
- Checkin view: location and call number not displayed [transit item] [\#3319](https://github.com/rero/rero-ils/issues/3319) (by @zannkukai)
- loan: fix for the patron barcode [\#3476](https://github.com/rero/rero-ils/pull/3476) (by @Garfield-fr)
- stats: add missing import for StatsSearch [\#3472](https://github.com/rero/rero-ils/pull/3472) (by @Garfield-fr)
- entities: fix for not-hashable value [\#3434](https://github.com/rero/rero-ils/pull/3434) (by @Garfield-fr)
- tests: fix failing tests [\#3481](https://github.com/rero/rero-ils/pull/3481) (by @PascalRepond)
- fix MARC equivalency for work_access_point [\#3466](https://github.com/rero/rero-ils/pull/3466) (by @PascalRepond)
- dependencies: fix security issues [\#3474](https://github.com/rero/rero-ils/pull/3474) (by @jma)
- tests: fix patron expiration date [\#3470](https://github.com/rero/rero-ils/pull/3470) (by @jma)
- import: fix SLSP scale and cartographic [\#3446](https://github.com/rero/rero-ils/pull/3446) (by @rerowep)
- dependencies: fix security issues [\#3452](https://github.com/rero/rero-ils/pull/3452) (by @PascalRepond)
- editor: correct label for Media Type [\#3429](https://github.com/rero/rero-ils/pull/3429) (by @PascalRepond)
- tests: fix imports [\#3437](https://github.com/rero/rero-ils/pull/3437) (by @jma)
- operation logs: anonymization respects jsonschema [\#3416](https://github.com/rero/rero-ils/pull/3416) (by @PascalRepond)
- ILL request: update patron circulation statistics [\#3421](https://github.com/rero/rero-ils/pull/3421) (by @zannkukai)
- Update README.md: Louvain (≠ Leuven) [\#3418](https://github.com/rero/rero-ils/pull/3418) (by @sbibauw)
- SRU: correct unnecessary log for bf:Temporal transformation [\#3425](https://github.com/rero/rero-ils/pull/3425) (by @rerowep)
- dependencies: fix security issues [\#3422](https://github.com/rero/rero-ils/pull/3422) (by @rerowep)

**Other changes:**

- chore: update github templates [\#3492](https://github.com/rero/rero-ils/pull/3492) (by @PascalRepond)

## [v1.18.0](https://github.com/rero/rero-ils/tree/v1.18.0) (2023-07-13)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.17.1...v1.18.0)

**New features:**

- Add claim mechanism for periodical issues [\#3376](https://github.com/rero/rero-ils/pull/3376) (by @zannkukai)
- Update loans `end_date` when a closed date/period is added into library exceptions [\#2663](https://github.com/rero/rero-ils/issues/2663) (by @zannkukai)
- Add import from SUDOC by SRU [\#3363](https://github.com/rero/rero-ils/issues/3363) (by @rerowep)
- Add a way to set a default active library [\#3362](https://github.com/rero/rero-ils/issues/3362) (by @Garfield-fr)
- Confirmation message when leaving a form without saving [\#2104](https://github.com/rero/rero-ils/issues/2104) (by @Garfield-fr)

**Enhancements:**

- Send `recall` notifications at checkout when items have a request for other persons [\#2673](https://github.com/rero/rero-ils/issues/2673) (by @zannkukai)
- patron profile: show overdue preview fees [\#3343](https://github.com/rero/rero-ils/issues/3343) (by @Garfield-fr)
- Display ILL request also in the professional patron account [\#2165](https://github.com/rero/rero-ils/issues/2165) (by @Garfield-fr)
- Item editor: default date when activating `new_acquisition` is today [\#2777](https://github.com/rero/rero-ils/issues/2777) (by @Garfield-fr)
- Correct replace identifiedBy [\#3364](https://github.com/rero/rero-ils/issues/3364) (by @rerowep)
- sru: subjects and genreForm [\#3365](https://github.com/rero/rero-ils/pull/3365) (by @rerowep)
- fees: add invoice payment method [\#3373](https://github.com/rero/rero-ils/pull/3373) (by @PascalRepond)

**Fixes:**

- claims: manage missing data for claim notification [\#3399](https://github.com/rero/rero-ils/issues/3399) (by @zannkukai)
- stats: fix validated requests count [\#3402](https://github.com/rero/rero-ils/pull/3402) (by @PascalRepond)
- ILL requests: some fields shouldn't be required, others should be [\#2027](https://github.com/rero/rero-ils/issues/2027) (by @PascalRepond)
- Barcode fields should be unique [\#3386](https://github.com/rero/rero-ils/issues/3386) (by @PascalRepond)
- Permissions linked to the serial holdings detail view [\#1705](https://github.com/rero/rero-ils/issues/1705)
- stats for pricing: should not take into account ill requests with status `denied` [\#3359](https://github.com/rero/rero-ils/issues/3359) (by @PascalRepond)
- Contributors not displaying in patron profile (public view) [\#3380](https://github.com/rero/rero-ils/issues/3380) (by @Garfield-fr)
- Circulation info should take into account temporary item type in public view [\#2965](https://github.com/rero/rero-ils/issues/2965) (by @Garfield-fr)
- users: library used for the operation logs is wrong [\#3310](https://github.com/rero/rero-ils/issues/3310) (by @Garfield-fr)
- Error if an item from a library without opening hours is checked out [\#2419](https://github.com/rero/rero-ils/issues/2419) (by @PascalRepond)
- With the English interface, sometimes dates are displayed in the US format [\#1469](https://github.com/rero/rero-ils/issues/1469)
- circulation: fix has_is_open library method [\#3396](https://github.com/rero/rero-ils/pull/3396) (by @PascalRepond)
- loan: fix LoansIndexer [\#3395](https://github.com/rero/rero-ils/pull/3395) (by @rerowep)
- user: fix for invalid date of birth [\#3369](https://github.com/rero/rero-ils/pull/3369) (by @Garfield-fr)

**Other changes:**

- scheduler: change timings [\#3391](https://github.com/rero/rero-ils/pull/3391) (by @rerowep)
- alembic: fix log output format [\#3387](https://github.com/rero/rero-ils/pull/3387) (by @lauren-d)
- tests: fix vulnerabilities and pycodestyle [\#3390](https://github.com/rero/rero-ils/pull/3390) (by @PascalRepond)
- rero+: update vs frontpage [\#3412](https://github.com/rero/rero-ils/pull/3412) (by @PascalRepond)
- alembic: fix errors for the next release [\#3410](https://github.com/rero/rero-ils/pull/3410) (by @jma)
- entities: fix replace identified by [\#3413](https://github.com/rero/rero-ils/pull/3413) (by @rerowep)

## [v1.17.1](https://github.com/rero/rero-ils/tree/v1.17.1) (2023-06-06)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.17.0...v1.17.1)

**Fixes:**

- facet: fix subjects fiction [\#3353](https://github.com/rero/rero-ils/pull/3353) (by @rerowep)
- records: fix related resources indexes deletion problem [\#3355](https://github.com/rero/rero-ils/pull/3355) (by @zannkukai)
- fix bf:Organisation labels [\#3354](https://github.com/rero/rero-ils/pull/3354) (by @PascalRepond)

## [v1.17.0](https://github.com/rero/rero-ils/tree/v1.17.0) (2023-05-16)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.16.0...v1.17.0)

**New features:**

- document: allow MEF linked subject [\#3303](https://github.com/rero/rero-ils/pull/3303) (by @zannkukai)
- document: linked concept for genreForm field [\#3315](https://github.com/rero/rero-ils/pull/3315) (by @zannkukai)
- entity: renames `bf:Concept` to `bf:Topic` [\#3304](https://github.com/rero/rero-ils/pull/3304) (by @jma)
- entity: configure the editor [\#3300](https://github.com/rero/rero-ils/pull/3300) (by @jma)
- contribution: rename `Contribution` to `Entity` [\#3261](https://github.com/rero/rero-ils/pull/3261) (by @zannkukai)
- documents: change contribution structure [\#3255](https://github.com/rero/rero-ils/pull/3255) (by @jma)

**Enhancements:**

- entities: sync for contributions and concepts [\#3342](https://github.com/rero/rero-ils/pull/3342) (by @rerowep)
- entities: refactoring of MEF proxy [\#3292](https://github.com/rero/rero-ils/pull/3292) (by @zannkukai)
- documents: refactoring work_access_point field [\#3305](https://github.com/rero/rero-ils/pull/3305) (by @zannkukai)
- documents: delete `$ref` possibility on `provisionActivity.places` [\#3283](https://github.com/rero/rero-ils/pull/3283) (by @zannkukai)
- documents: simplify subjects structure [\#3278](https://github.com/rero/rero-ils/pull/3278) (by @jma)
- entity: remove `type` key from linked entity json schema [\#3275](https://github.com/rero/rero-ils/pull/3275) (by @zannkukai)
- documents: use dumpers [\#3253](https://github.com/rero/rero-ils/pull/3253) (by @jma)
- documents: uses extensions [\#3242](https://github.com/rero/rero-ils/pull/3242) (by @jma)

**Fixes:**

- acquisition: fix account changes for order line [\#3347](https://github.com/rero/rero-ils/pull/3347) (by @zannkukai)
- dependencies: fix security issues [\#3349](https://github.com/rero/rero-ils/pull/3349) (by @jma)
- document: allow MEF linked subject [\#3344](https://github.com/rero/rero-ils/pull/3344) (by @jma)
- entites schemas: adapt field titles and defaults [\#3338](https://github.com/rero/rero-ils/pull/3338) (by @PascalRepond)
- fix: test scripts for poetry 1.5.0 [\#3339](https://github.com/rero/rero-ils/pull/3339) (by @PascalRepond)
- ui: fix subjects in public document detailed views [\#3344](https://github.com/rero/rero-ils/pull/3344) (by @jma)
- editor: `bf:Organisation` was expected [\#3231](https://github.com/rero/rero-ils/issues/3231)
- Autocomplete doesn't work above 10 characters per word [\#2619](https://github.com/rero/rero-ils/issues/2619)

## [v1.16.0](https://github.com/rero/rero-ils/tree/v1.16.0) (2023-05-10)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.15.0...v1.16.0)

**New features:**

- Inventory list: add descending sort by callNumber [\#2991](https://github.com/rero/rero-ils/issues/2991) (by @Garfield-fr)
- Circulation professional interface: it should be possible to cancel a request from the patron account [\#2998](https://github.com/rero/rero-ils/issues/2998) (by @Garfield-fr)
- ILL pickup location should be configurable in the location [\#3124](https://github.com/rero/rero-ils/issues/3124) (by @Garfield-fr)
- Global ILL requests: check if an item exists in organisation before submitting [\#3138](https://github.com/rero/rero-ils/issues/3138) (by @Garfield-fr)
- Add a way to display the password as the user types it (login form) [\#2033](https://github.com/rero/rero-ils/issues/2033)

**Enhancements:**

- document: country codes to replace and remove from country codes list [\#2881](https://github.com/rero/rero-ils/issues/2881) (by @PascalRepond)
- Import from the Web : country codes mapping [\#2883](https://github.com/rero/rero-ils/issues/2883) (by @PascalRepond)
- Item operation history: add total number of checkouts [\#2996](https://github.com/rero/rero-ils/issues/2996) (by @Garfield-fr)
- Operation history of a document should show the user's library [\#2059](https://github.com/rero/rero-ils/issues/2059) (by @Garfield-fr)
- Do not anonymise operation logs linked to an item with fees [\#3121](https://github.com/rero/rero-ils/issues/3121) (by @zannkukai)
- notifications: store recipients for circulation notifications [\#3288](https://github.com/rero/rero-ils/issues/3288) (by @zannkukai)
- institutions list should respect alphabetical order [\#2397](https://github.com/rero/rero-ils/issues/2397) (by @Garfield-fr)
- Patron account expired: improve message [\#2920](https://github.com/rero/rero-ils/issues/2920) (by @Garfield-fr)
- Item operation history: add the notifications sent [\#2639](https://github.com/rero/rero-ils/issues/2639) (by @Garfield-fr, @zannkukai)
- It should be possible to load documents as harvested, even if they are not electronic [\#3147](https://github.com/rero/rero-ils/issues/3147) (by @Garfield-fr)

**Fixes:**

- permissions: a librarian should be able to change location to another library [\#3294](https://github.com/rero/rero-ils/issues/3294) (by @zannkukai)
- ILL requests: 'copy' field is not correctly saved [\#1671](https://github.com/rero/rero-ils/issues/1671)
- serials: sorting date is only used in the holding edit view [\#3295](https://github.com/rero/rero-ils/issues/3295) (by @zannkukai)
- Some fees calculate the payment form sum incorrectly [\#2961](https://github.com/rero/rero-ils/issues/2961) (by @zannkukai)
- Fix date checkout: sunday displayed as an opened day [\#2370](https://github.com/rero/rero-ils/issues/2370) (by @Garfield-fr)
- statistics permissions: a user should only see the stats for his libraries [\#3297](https://github.com/rero/rero-ils/issues/3297) (by @Garfield-fr)
- public view: the console displays an error message in the detailed view [\#2008](https://github.com/rero/rero-ils/issues/2008) (by @Garfield-fr)
- circulation: cross component is not loaded after editing a patron [\#3156](https://github.com/rero/rero-ils/issues/3156) (by @zannkukai)
- Prevent orphan local fields [\#3207](https://github.com/rero/rero-ils/issues/3207) (by @zannkukai)
- Pro UI: by default, document search bar should be filtered by organisation [\#2891](https://github.com/rero/rero-ils/issues/2891) (by @zannkukai)
- contribution: fix sync [\#3323](https://github.com/rero/rero-ils/pull/3323) (by @rerowep)
- import: fix contribution $ref creation [\#3313](https://github.com/rero/rero-ils/pull/3313) (by @rerowep)
- dojson: fix LOC partOf numbering [\#3282](https://github.com/rero/rero-ils/pull/3282) (by @rerowep)
- notifications: correct process counts [\#3317](https://github.com/rero/rero-ils/pull/3317) (by @rerowep)
- contribution: fix get online [\#3312](https://github.com/rero/rero-ils/pull/3312) (by @rerowep)
- translations: add phone types [\#3277](https://github.com/rero/rero-ils/pull/3277) (by @Garfield-fr)
- items: return raw due date [\#3289](https://github.com/rero/rero-ils/pull/3289) (by @jma)

**Other changes:**

- locations: add RERO serializers [\#3325](https://github.com/rero/rero-ils/pull/3325) (by @zannkukai)
- dependencies: fix security issues [\#3287](https://github.com/rero/rero-ils/pull/3287) (by @rerowep)
- setup: fix errors [\#3316](https://github.com/rero/rero-ils/pull/3316) (by @rerowep)
- dependencies: fix [\#3299](https://github.com/rero/rero-ils/pull/3299) (by @Garfield-fr)

## [v1.15.0](https://github.com/rero/rero-ils/tree/v1.15.0) (2023-03-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.14.1...v1.15.0)

**New features:**

- Permissions: add multiple roles [\#2779](https://github.com/rero/rero-ils/issues/2779) (by @zannkukai)
- Synchro MEF / RERO-ILS [\#2849](https://github.com/rero/rero-ils/issues/2849) (by @jma, @rerowep)
- Add additional fees manualy [\#3143](https://github.com/rero/rero-ils/issues/3143) (by @Garfield-fr)
- Specify for serial issues a delivery date different from the expected date [\#2921](https://github.com/rero/rero-ils/issues/2921) (by @zannkukai)
- Search items by current number of pending requests [\#2708](https://github.com/rero/rero-ils/issues/2708) (by @Garfield-fr, @rerowep)
- users: add an option "no_information" for gender [\#3199](https://github.com/rero/rero-ils/pull/3199) (by @PascalRepond)

**Enhancements:**

- Circulation policy (can request) should take into account the temporary location [\#2885](https://github.com/rero/rero-ils/issues/2885) (by @zannkukai)
- Enhance login security [\#3168](https://github.com/rero/rero-ils/issues/3168) (by @Garfield-fr, @PascalRepond)
- Allow to edit expected date for received issues [\#2239](https://github.com/rero/rero-ils/issues/2239) (by @PascalRepond)
- The cancelled request is displayed in the history tab of the professional patron account [\#1516](https://github.com/rero/rero-ils/issues/1516)
- security: enhance login [\#3223](https://github.com/rero/rero-ils/pull/3223) (by @Garfield-fr)

**Fixes:**

- circulation: fix `can_be_requested` circulation method [\#3285](https://github.com/rero/rero-ils/pull/3285) (by @zannkukai, @jma)
- Strings `i18nPlural` seem to not be translated correctly [\#3112](https://github.com/rero/rero-ils/issues/3112) (by @Garfield-fr)
- Author-Titles entries should be removed from the MEF link to person (GnD) [\#2803](https://github.com/rero/rero-ils/issues/2803) (by @rerowep)
- validator: fix translations on password validator [\#3284](https://github.com/rero/rero-ils/pull/3284) (by @Garfield-fr)
- translations: fix unicode characters in jsonschema [\#3279](https://github.com/rero/rero-ils/pull/3279) (by @PascalRepond)
- permissions: fix patron read permission [\#3281](https://github.com/rero/rero-ils/pull/3281) (by @jma)
- Inventory list : sort by call number leads to an Error 500 [\#3212](https://github.com/rero/rero-ils/issues/3212) (by @zannkukai)
- "Acquisition_order" notification setting, in the library editor, cannot be saved [\#2974](https://github.com/rero/rero-ils/issues/2974)
- Suppress the 'acquisition_order' field in the library notification setting [\#3241](https://github.com/rero/rero-ils/issues/3241) (by @zannkukai)
- Fees not calculated correctly when past holidays and exceptions are deleted [\#3159](https://github.com/rero/rero-ils/issues/3159) (by @zannkukai)
- Local fields should be displayed in their numeric sequence [\#2994](https://github.com/rero/rero-ils/issues/2994) (by @zannkukai)
- Some IdRef authorities appear in more than one MEF cluster [\#2144](https://github.com/rero/rero-ils/issues/2144)
- Cannot remove gender value in the user data editor [\#2189](https://github.com/rero/rero-ils/issues/2189)
- documents: invalid identifiers should be indexed [\#3220](https://github.com/rero/rero-ils/issues/3220) (by @zannkukai)
- inventory list: fields from provisionActivity are not exported to csv [\#3227](https://github.com/rero/rero-ils/issues/3227) (by @zannkukai)
- Syntax error in stale.yml GitHub Workflow [\#3217](https://github.com/rero/rero-ils/issues/3217)
- indexing: fix wildcard queries [\#3269](https://github.com/rero/rero-ils/pull/3269) (by @jma)
- import: fix get_contribution_link [\#3257](https://github.com/rero/rero-ils/pull/3257) (by @rerowep)
- documents: fix role in contribution [\#3244](https://github.com/rero/rero-ils/pull/3244) (by @rerowep)
- documents: fix contribution duplicates [\#3221](https://github.com/rero/rero-ils/pull/3221) (by @jma)

**Other changes:**

- alembic: scripts for data migration [\#3251](https://github.com/rero/rero-ils/issues/3251) (by @zannkukai)
- tests: Prevent MEF access [\#3263](https://github.com/rero/rero-ils/pull/3263) (by @rerowep)
- monitoring: ES indices [\#3258](https://github.com/rero/rero-ils/pull/3258) (by @rerowep)
- test: better MEF tests [\#3256](https://github.com/rero/rero-ils/pull/3256) (by @rerowep)
- utils: timestamps [\#3248](https://github.com/rero/rero-ils/pull/3248) (by @rerowep)
- agents: add MEF synchronization [\#3237](https://github.com/rero/rero-ils/pull/3237) (by @jma)
- imports: LOC [\#3219](https://github.com/rero/rero-ils/pull/3219) (by @rerowep)
- circulation: better logs for no circulation action [\#3230](https://github.com/rero/rero-ils/pull/3230) (by @rerowep)
- debug: Add some configuration to debug [\#3229](https://github.com/rero/rero-ils/pull/3229) (by @jma)
- tests: fix dependency error [\#3228](https://github.com/rero/rero-ils/pull/3228) (by @jma)
- contributions: remove legacy code [\#3205](https://github.com/rero/rero-ils/pull/3205) (by @jma)

## [v1.14.1](https://github.com/rero/rero-ils/tree/v1.14.1) (2023-01-16)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.14.0...v1.14.1)

**Fixes:**

- Order template: add the subfield 'qualification' next the ISBN [\#2880](https://github.com/rero/rero-ils/issues/2880) (by @zannkukai)
- documents: inject MEF pid in for subjects [\#3208](https://github.com/rero/rero-ils/pull/3208) (by @jma)
- fix: reinforce search/export of patron transaction [\#3206](https://github.com/rero/rero-ils/pull/3206) (by @zannkukai, @jma)

## [v1.14.0](https://github.com/rero/rero-ils/tree/v1.14.0) (2022-12-22)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.13.1...v1.14.0)

**New features:**

- Acquisition : rollover process [\#2904](https://github.com/rero/rero-ils/issues/2904) (by @zannkukai & @Garfield-fr)
- Add rollover settings in the library / fiscal year / organisation [\#2931](https://github.com/rero/rero-ils/issues/2931) (by @Garfield-fr)
- Fees brief view [\#2851](https://github.com/rero/rero-ils/issues/2851) (by @zannkukai)
- Concepts IdRef RAMEAU are integrated into MEF [\#2952](https://github.com/rero/rero-ils/issues/2952) (by @rerowep)
- From a document detailed view, it is possible to view all linked documents [\#3006](https://github.com/rero/rero-ils/issues/3006) (by @Garfield-fr)

**Enhancements:**

- Anonymisation should work even if a location has been deleted [\#3148](https://github.com/rero/rero-ils/issues/3148) (by @jma)
- Add the barcode and call number fields in the availability notification [\#2693](https://github.com/rero/rero-ils/issues/2693)
- The subject import should be configurable between fields `subjects` and `subject_imported` [\#3079](https://github.com/rero/rero-ils/issues/3079) (by @benerken)
- Order template: add the subfield 'qualification' next the ISBN [\#2880](https://github.com/rero/rero-ils/issues/2880) (by @zannkukai)
- Two screens: "no results" and "no records in this section" [\#2576](https://github.com/rero/rero-ils/issues/2576) (by @Garfield-fr)
- Circulation interface: the name of the patron that requested an item should be clickable [\#2997](https://github.com/rero/rero-ils/issues/2997) (by @Garfield-fr)
- It should be possible to type more characters in fields displayed_status.label and circulation_information.label [\#2375](https://github.com/rero/rero-ils/issues/2375) (by @PascalRepond)
- document: open electronicLocator in new tab [\#3157](https://github.com/rero/rero-ils/pull/3157) (by @PascalRepond)
- ill requests: add warning to check organisation [\#3141](https://github.com/rero/rero-ils/pull/3141) (by @PascalRepond)
- holdings: extend `note.content` max length [\#3095](https://github.com/rero/rero-ils/pull/3095) (by @PascalRepond)

**Fixes:**

- test: fix interval for fees after extend [\#3200](https://github.com/rero/rero-ils/pull/3200) (by @Garfield-fr)
- contributions: fix contribution commit [\#3196](https://github.com/rero/rero-ils/pull/3196) (by @jma)
- security: uniformize failed login message [\#3189](https://github.com/rero/rero-ils/pull/3189) (by @PascalRepond)
- serializers: fix error when no `bf:Publication` [\#3139](https://github.com/rero/rero-ils/pull/3139) (by @PascalRepond)
- selfcheck: patron requests should differentiate available and not available for sip2 [\#3173](https://github.com/rero/rero-ils/issues/3173) (by @lauren-d)
- Vendor notification: display EAN in place of ISBN [\#3161](https://github.com/rero/rero-ils/issues/3161) (by @zannkukai)
- SRU MARC21 export: $0 within fields 100/700/710 is provided only for the first record of the list [\#2999](https://github.com/rero/rero-ils/issues/2999) (by @rerowep)
- acquisitions: common filters aren't cleared when switching from "orders" to "late issues" [\#2633](https://github.com/rero/rero-ils/issues/2633) (by @Garfield-fr)
- Parameter `simple=1` should be hidden from the interface in the public view [\#3094](https://github.com/rero/rero-ils/issues/3094) (by @Garfield-fr)
- Import duplicate check suggesting erroneous duplicates [\#3031](https://github.com/rero/rero-ils/issues/3031) (by @Garfield-fr)
- Wrong contributor URL (route) on the patron profile [\#3092](https://github.com/rero/rero-ils/issues/3092) (by @Garfield-fr)
- It should not be possible to link a document to a harvested document [\#3018](https://github.com/rero/rero-ils/issues/3018) (by @Garfield-fr)
- Some holdings information is not displayed well in small screens [\#3013](https://github.com/rero/rero-ils/issues/3013) (by @Garfield-fr)
- `call_number` search is inconsistent in item and holdings mapping [\#2908](https://github.com/rero/rero-ils/issues/2908) (by @PascalRepond)
- tests: fix notifications [\#3183](https://github.com/rero/rero-ils/pull/3183) (by @jma)
- contribution: fixes PIDDoesNotExistError [\#3182](https://github.com/rero/rero-ils/pull/3182) (by @rerowep)
- document: fix contribution error [\#3119](https://github.com/rero/rero-ils/pull/3119) (by @lauren-d)
- holdings: fix deletion of standard holdings [\#3105](https://github.com/rero/rero-ils/pull/3105) (by @lauren-d)
- export: fix zotero plugin error [\#3125](https://github.com/rero/rero-ils/pull/3125) (by @lauren-d)
- SRU: fix illegal characters [\#3134](https://github.com/rero/rero-ils/pull/3134) (by @rerowep)
- item: avoid deletion when a collection use it [\#3133](https://github.com/rero/rero-ils/pull/3133) (by @jma)
- database: fix orphan pids [\#3107](https://github.com/rero/rero-ils/pull/3107) (by @jma)
- document: fix RIS export [\#3110](https://github.com/rero/rero-ils/pull/3110) (by @jma)

**Other changes:**

- documents: better facets fiction [\#3180](https://github.com/rero/rero-ils/pull/3180) (by @rerowep)
- document: document with item and or local field [\#3155](https://github.com/rero/rero-ils/pull/3155) (by @rerowep)
- PatronTransaction: facets & serialization [\#3160](https://github.com/rero/rero-ils/pull/3160) (by @zannkukai)
- devel: add keep alive dev server support [\#3175](https://github.com/rero/rero-ils/pull/3175) (by @jma)
- tests: fix tests due to too short variables [\#3172](https://github.com/rero/rero-ils/pull/3172) (by @jma)
- dojson : remove punctuation for work_access_point [\#3144](https://github.com/rero/rero-ils/pull/3144) (by @rerowep)
- dojson: use MEF latest api for contribution link [\#3163](https://github.com/rero/rero-ils/pull/3163) (by @rerowep)
- ci: use node 14 [\#3162](https://github.com/rero/rero-ils/pull/3162) (by @rerowep)
- utils: add context manager to JsonWriter [\#3152](https://github.com/rero/rero-ils/pull/3152) (by @rerowep)
- dependencies: fix vulnerabilites [\#3151](https://github.com/rero/rero-ils/pull/3151) (by @jma)
- dependency: fix `jsonref` python package version. [\#3150](https://github.com/rero/rero-ils/pull/3150) (by @zannkukai)
- web asset: use angular 14 [\#3132](https://github.com/rero/rero-ils/pull/3132) (by @jma)
- dependencies: update the dependencies lock file [\#3135](https://github.com/rero/rero-ils/pull/3135) (by @rerowep)
- general: fix vulnerabilities [\#3115](https://github.com/rero/rero-ils/pull/3115) (by @zannkukai)
- Upgrade to Angular 14 [\#3123](https://github.com/rero/rero-ils/issues/3123)

## [v1.13.1](https://github.com/rero/rero-ils/tree/v1.13.1) (2022-09-26)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.13.0...v1.13.1)

**Fixes:**

- loans: warns for loans not changing status [/3102](https://github.com/rero/rero-ils/pull/3102) (by @rerowep)
- Irregular holdings generate interruption of the job creating the late issues [\#3103](https://github.com/rero/rero-ils/issues/3103) (by @rerowep)
- fixtures: fix bulk_save [\#3087](https://github.com/rero/rero-ils/pull/3087) (by @rerowep)
- inventory list: fix items stats incorrect values [\#3097](https://github.com/rero/rero-ils/pull/3097) (by @jma)
- documents: fix facets subject and genre form [\#3099](https://github.com/rero/rero-ils/pull/3099) (by @jma, @vgranata)
- documents: fix flask attribute error [\#3098](https://github.com/rero/rero-ils/pull/3098) (by @lauren-d)
- document: fix detailed view variant titles [\#3093](https://github.com/rero/rero-ils/pull/3093) (by @PascalRepond)

## [v1.13.0](https://github.com/rero/rero-ils/tree/v1.13.0) (2022-09-06)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.12.0...v1.13.0)

**New features:**

- Improve facets [\#2763](https://github.com/rero/rero-ils/issues/2763) (by @vgranata)
- Acquisition: export order lines and accounts information [\#2899](https://github.com/rero/rero-ils/issues/2899) (by @lauren-d)
- Loans brief view + export [\#2903](https://github.com/rero/rero-ils/issues/2903) (by @zannkukai)
- ILL request button on the global view for item of other organisations [\#2950](https://github.com/rero/rero-ils/issues/2950) (by @Garfield-fr)

**Enhancements:**

- Editor: add field `acquisition_date` in the quick access [\#3032](https://github.com/rero/rero-ils/issues/3032) (by @PascalRepond)
- Holdings request: improve UX [\#2943](https://github.com/rero/rero-ils/issues/2943) (by @Garfield-fr)
- Patron account (pro UI): display call numbers [\#3014](https://github.com/rero/rero-ils/issues/3014) (by @zannkukai)
- Changing the fiscal year in the organisation should be directly effective for all users [\#2929](https://github.com/rero/rero-ils/issues/2929) (by @Garfield-fr)
- Most used values of dropdown shown first [\#1419](https://github.com/rero/rero-ils/issues/1419) (by @PascalRepond)
- Add subtypes "Projected image" and "Pictorial book" to the document [\#2884](https://github.com/rero/rero-ils/issues/2884) (by @Garfield-fr)
- Add some fields to the Inventory list [\#2704](https://github.com/rero/rero-ils/issues/2704) (by @BadrAly)
- update flask-wiki to 0.2.1 [\#3002](https://github.com/rero/rero-ils/pull/3002) (by @PascalRepond)

**Fixes:**

- import: fix configuration [\#3082](https://github.com/rero/rero-ils/pull/3082) (by @Garfield-fr)
- patron transactions: fix incremental overdue fees [\#3019](https://github.com/rero/rero-ils/pull/3019) (by @lauren-d)
- notifications: fix notification at desk [\#3021](https://github.com/rero/rero-ils/pull/3021) (by @lauren-d)
- SIP2: user authentication should not base exclusively on the e-mail [\#2987](https://github.com/rero/rero-ils/issues/2987) (by @lauren-d)
- Some sub-fields should be indexed so that expert searches can target them [\#3027](https://github.com/rero/rero-ils/issues/3027) (by @jma)
- The title parts Number and Names should be displayed in the order of the editor [\#3050](https://github.com/rero/rero-ils/issues/3050) (by @jma)
- Search containing character "&" not consistent [\#2972](https://github.com/rero/rero-ils/issues/2972) (by @jma)
- Correct the handling of alternate graphics in Title proper fields (display and indexing) [\#2591](https://github.com/rero/rero-ils/issues/2591) (by @jma)
- Host document is not displayed when the main title contains a language value [\#3048](https://github.com/rero/rero-ils/issues/3048) (by @jma)
- Wrong display of the Variant Title's Part name [\#2906](https://github.com/rero/rero-ils/issues/2906) (by @jma)
- Only one mainTitle is indexed in a partOf document field. [\#2730](https://github.com/rero/rero-ils/issues/2730) (by @jma)
- User editor: cannot save a new user using a template [\#3053](https://github.com/rero/rero-ils/issues/3053) (by @PascalRepond)
- Block modification of resources linked to a non current fiscal year [\#2930](https://github.com/rero/rero-ils/issues/2930) (by @Garfield-fr, @BadrAly)
- Some MEF string should not have white spaces around parenthesis [\#3033](https://github.com/rero/rero-ils/issues/3033) (by @rerowep)
- At desk notification gets cancelled if `loan` is not indexed fast enough [\#3005](https://github.com/rero/rero-ils/issues/3005) (by @lauren-d)
- Removing an order line already sent creates errors [\#2688](https://github.com/rero/rero-ils/issues/2688) (by @lauren-d)
- Inventory list export: some columns counts only use active loans [\#2793](https://github.com/rero/rero-ils/issues/2793) (by @BadrAly)

**Other changes:**

- setup: limit number of ebooks in test instances [\#3070](https://github.com/rero/rero-ils/pull/3070) (by @PascalRepond)
- dependencies: fix vulnerabilities [\#3068](https://github.com/rero/rero-ils/pull/3068) (by @jma)
- holdings: fix json schema [\#3029](https://github.com/rero/rero-ils/pull/3029) (by @Garfield-fr)
- documentation: update contributing guide [\#3024](https://github.com/rero/rero-ils/pull/3024) (by @PascalRepond)
- ebooks: better ebook harvesting [\#3020](https://github.com/rero/rero-ils/pull/3020) (by @rerowep)
- documents: fix reindexing documents [\#3034](https://github.com/rero/rero-ils/pull/3034) (by @rerowep)
- dojson: better code [\#3035](https://github.com/rero/rero-ils/pull/3035) (by @rerowep)
- tests: fix pytest-invenio>1.4.11 [\#3036](https://github.com/rero/rero-ils/pull/3036) (by @jma)
- templates: update footer info [\#3017](https://github.com/rero/rero-ils/pull/3017) (by @PascalRepond)
- tests: fix tests for the new pydocstyle version [\#3028](https://github.com/rero/rero-ils/pull/3028) (by @jma)
- ebooks: fix deletion of holdings [\#3015](https://github.com/rero/rero-ils/pull/3015) (by @rerowep)
- update links: privacy policy and test instances [\#3001](https://github.com/rero/rero-ils/pull/3001) (by @PascalRepond)
- test instances: allow message translation [\#3000](https://github.com/rero/rero-ils/pull/3000) (by @PascalRepond)

## [v1.12.0](https://github.com/rero/rero-ils/tree/v1.12.0) (2022-07-08)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.11.0...v1.12.0)

**New features:**

- Expose RIS record metadata for user exports [\#2780](https://github.com/rero/rero-ils/issues/2780) (by @lauren-d)

**Enhancements:**

- contributions: get also deleted MEF records [\#2959](https://github.com/rero/rero-ils/pull/2959) (by @rerowep)
- Move test server alert to app header [\#2966](https://github.com/rero/rero-ils/pull/2966) (by @PascalRepond)
- Convert 4 last fields: abbreviated title, scale (maps), work access point, temporal coverage (RERO+ specific) [\#2878](https://github.com/rero/rero-ils/issues/2878) (by @rerowep)
- Cantook e-books are affiliated to libraries [\#2902](https://github.com/rero/rero-ils/issues/2902) (by @rerowep)
- Better size for document icons and thumbnails in the mobile version [\#2733](https://github.com/rero/rero-ils/issues/2733)
- Add identifiers fields for Document in relation (when label) and Series statement [\#2275](https://github.com/rero/rero-ils/issues/2275) (by @Garfield-fr)
- display of idref contributors in RERO ILS and MEF [\#2559](https://github.com/rero/rero-ils/issues/2559) (by @rerowep)
- Search on ISBN should be possible with or without hypens(-) in it [\#2446](https://github.com/rero/rero-ils/issues/2446)
- Requests: add a filter/Facet by location and pickup location [\#2923](https://github.com/rero/rero-ils/issues/2923) (by @zannkukai)
- E-mail validation must be stricter [\#2838](https://github.com/rero/rero-ils/issues/2838) (by @zannkukai)
- Items (UI) : rtsp procole is flagged as "unsafe" by Angular [\#2893](https://github.com/rero/rero-ils/issues/2893) (by @zannkukai)
- Billing statistics: completion, correction [\#2847](https://github.com/rero/rero-ils/issues/2847) (by @rerowep)
- Circulation interface: display due date [\#2637](https://github.com/rero/rero-ils/issues/2637) (by @vgranata)

**Fixes:**

- dojson: fix rero 260 [\#2944](https://github.com/rero/rero-ils/pull/2944) (by @rerowep)
- global front page: fix link to new ill request [\#2963](https://github.com/rero/rero-ils/pull/2963) (by @PascalRepond)
- Using the pager of the result page does not display the top of the page [\#2322](https://github.com/rero/rero-ils/issues/2322) (by @Garfield-fr)
- editor: ProvisionActivity field: change limit for Date1 and date2 [\#2948](https://github.com/rero/rero-ils/issues/2948)
- Document's editor : performance problem when adding/deleting a field [\#2882](https://github.com/rero/rero-ils/issues/2882)
- Problem when adding a "Subordinate units" in a Corporate body [\#2649](https://github.com/rero/rero-ils/issues/2649)
- Work access point is always set to "Link to work" in the editor [\#2340](https://github.com/rero/rero-ils/issues/2340)
- The editor should work differently when we update or create a resource [\#2766](https://github.com/rero/rero-ils/issues/2766) (by @Garfield-fr, @jma)
- Document editor problems with place of publication (`provisionActivity`) [\#2659](https://github.com/rero/rero-ils/issues/2659)
- Document editor: subfield "identifier" missing in Work access point field [\#2388](https://github.com/rero/rero-ils/issues/2388) (by @Garfield-fr)
- ContentMediaCarrier : value to remove and placeholder to add [\#1924](https://github.com/rero/rero-ils/issues/1924) (by @zannkukai)
- Claimed status should not be automatically set if the issue has not been claimed [\#2890](https://github.com/rero/rero-ils/issues/2890) (by @BadrAly)
- Error "400 Bad request" sometimes when opening or editing an item [\#2705](https://github.com/rero/rero-ils/issues/2705) (by @Garfield-fr)
- Editor : the ISBN check for duplicates doesn't convert ISBN 10 into 13 [\#1893](https://github.com/rero/rero-ils/issues/1893) (by @Garfield-fr, @zannkukai)
- Missing and wrong formated information in the orders sent [\#2647](https://github.com/rero/rero-ils/issues/2647) (by @zannkukai)
- ISSN search should not be case sensitive [\#2783](https://github.com/rero/rero-ils/issues/2783)
- At_desk notification: incorrect patron info [\#2938](https://github.com/rero/rero-ils/issues/2938) (by @zannkukai)
- Renew button sometimes appears for items that are not renewable [\#2872](https://github.com/rero/rero-ils/issues/2872) (by @BadrAly)
- Add user form validations [\#2765](https://github.com/rero/rero-ils/issues/2765) (by @zannkukai)
- ilsdev and bib.test should not be indexed by search engines [\#2762](https://github.com/rero/rero-ils/issues/2762) (by @rerowep)
- Import from the web: improve mapping [\#2565](https://github.com/rero/rero-ils/issues/2565) (by @benerken)
- Subjects from MEF are not displayed correctly in facet / document detailed view [\#2609](https://github.com/rero/rero-ils/issues/2609) (by @zannkukai)

**Other changes:**

- documents: fix the thumbnail size on different devices [\#2988](https://github.com/rero/rero-ils/pull/2988) (by @Garfield-fr)
- translations: fix unitest [\#2983](https://github.com/rero/rero-ils/pull/2983) (by @zannkukai)
- documents: fix streaming download of RIS file [\#2968](https://github.com/rero/rero-ils/pull/2968) (by @lauren-d)
- editor: fix subject field performance [\#2969](https://github.com/rero/rero-ils/pull/2969) (by @PascalRepond)
- fix: ill link on the frontpage [\#2976](https://github.com/rero/rero-ils/pull/2976) (by @PascalRepond)
- alembic: more robust ill request operation log [\#2967](https://github.com/rero/rero-ils/pull/2967) (by @rerowep)
- scheduler: improvments [\#2937](https://github.com/rero/rero-ils/pull/2937) (by @rerowep)
- tests: fix github actions [\#2941](https://github.com/rero/rero-ils/pull/2941) (by @rerowep)
- tests: fix test_loan_operation_log [\#2945](https://github.com/rero/rero-ils/pull/2945) (by @rerowep)
- dependencies: update the dependencies lock file [\#2935](https://github.com/rero/rero-ils/pull/2935) (by @rerowep)
- document: fix subject subdivisions min items [\#2936](https://github.com/rero/rero-ils/pull/2936) (by @zannkukai)
- help: fix easy-mde CDN [\#2933](https://github.com/rero/rero-ils/pull/2933) (by @PascalRepond)
- documents: fix alembic bf:Organization [\#2927](https://github.com/rero/rero-ils/pull/2927) (by @rerowep)
- holdings: fix items updates [\#2942](https://github.com/rero/rero-ils/pull/2942) (by @BadrAly)

## [v1.11.0](https://github.com/rero/rero-ils/tree/v1.11.0) (2022-05-18)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.10.0...v1.11.0)

**Enhancements:**

- help: update flask-wiki [\#2924](https://github.com/rero/rero-ils/issues/2924) (by @PascalRepond)
- Item local fields and item temporary circulation category should be indexed in the document [\#2211](https://github.com/rero/rero-ils/issues/2211) (by @zannkukai, @vgranata)
- Items: add rtsp protocole in jsonschema of item [\#2892](https://github.com/rero/rero-ils/issues/2892) (by @benerken)
- Librarians should receive a notification when an item arrives at desk [\#2695](https://github.com/rero/rero-ils/issues/2695) (by @zannkukai)
- Communication channel should be automatically updated if the patron adds or remove an e-mail [\#1580](https://github.com/rero/rero-ils/issues/1580) (by @BadrAly)
- Small improvements in the patron account [\#2751](https://github.com/rero/rero-ils/issues/2751) (by @zannkukai)
- Integrate IdRef and GND identifiers in the document index [\#1547](https://github.com/rero/rero-ils/issues/1547) (by @rerowep)
- Add the Subject subdivisions (MARC21 6XX $v $x $y $z) [\#2455](https://github.com/rero/rero-ils/issues/2455) (by @zannkukai)
- Add "access_note" in the online holdings [\#2607](https://github.com/rero/rero-ils/issues/2607) (by @zannkukai)
- Add a button in the patron account to extend all lines (accordion) [\#2839](https://github.com/rero/rero-ils/issues/2839) (by @zannkukai)

**Fixes:**

- alembic: reindex holdings items_count and public_items_count [\#2840](https://github.com/rero/rero-ils/pull/2840) (by @rerowep)
- document: fix thumbnail caption [\#2844](https://github.com/rero/rero-ils/pull/2844) (by @zannkukai)
- schema: correct errored values of https [\#2866](https://github.com/rero/rero-ils/pull/2866) (by @BadrAly)
- Holdings : change the name of "Available collection" and "Supplementary content" [\#1769](https://github.com/rero/rero-ils/issues/1769) (by @PascalRepond)
- Impossible to access statistics from a patron linked to more than one organisation [\#2697](https://github.com/rero/rero-ils/issues/2697) (by @vgranata)
- Missing translations in the holdings detail view [\#2276](https://github.com/rero/rero-ils/issues/2276) (by @PascalRepond)
- Edit document field `subject` (is newly implemented) [\#1869](https://github.com/rero/rero-ils/issues/1869) (by @zannkukai)
- Subjects from MEF are not displayed correctly in document detailed view [\#2609](https://github.com/rero/rero-ils/issues/2609) (by @zannkukai)
- Removing an e-mail in the user does not check in all organisations if there is still an e-mail communication channel [\#2281](https://github.com/rero/rero-ils/issues/2281) (by @BadrAly)
- "1 request" is not translated in the professional document detailed view [\#2752](https://github.com/rero/rero-ils/issues/2752) (by @PascalRepond)
- Fees: Some strings not extracted [\#2727](https://github.com/rero/rero-ils/issues/2727) (by @PascalRepond)
- Incorrect patron communication_channel after removing email. [\#2887](https://github.com/rero/rero-ils/issues/2887) (by @BadrAly)
- Reset password notification sent when changing/adding a user e-mail [\#2313](https://github.com/rero/rero-ils/issues/2313) (by @BadrAly)
- Line breaks in the `enumerationAndChronology` holding field are not displayed in the UI [\#2822](https://github.com/rero/rero-ils/issues/2822) (by @zannkukai)
- Validation error 'multiple of 0.01' at the receipt [\#2815](https://github.com/rero/rero-ils/issues/2815) (by @zannkukai)
- ISBN duplicates control shouldn't take into account the document currently edited [\#2407](https://github.com/rero/rero-ils/issues/2407) (by @Garfield-fr)
- Account name and number: duplicate should not be validated [\#2817](https://github.com/rero/rero-ils/issues/2817) (by @Garfield-fr)
- ILL request form: change default pickup location behaviour [\#2772](https://github.com/rero/rero-ils/issues/2772) (by @Garfield-fr)
- Wrong fixtures for the organisation active budgets [\#2850](https://github.com/rero/rero-ils/issues/2850) (by @BadrAly)
- Entering a patron barcode doesn't work when the checkin form contains one or more lines [\#2735](https://github.com/rero/rero-ils/issues/2735) (by @vgranata)
- Some requests are not cancelled when they expire [\#2710](https://github.com/rero/rero-ils/issues/2710) (by @zannkukai)
- Draft records accessible in public view cause Internal Server errors [\#2623](https://github.com/rero/rero-ils/issues/2623)
- Deletion of a location is not blocked if holdings are attached to it [\#2729](https://github.com/rero/rero-ils/issues/2729) (by @zannkukai)
- Wrong display of the titles parts [\#2703](https://github.com/rero/rero-ils/issues/2703) (by @zannkukai)
- Request: pickup deadline should be calculated starting from the checkin date [\#2679](https://github.com/rero/rero-ils/issues/2679) (by @zannkukai)
- Dispute creation lead to a server error [\#2774](https://github.com/rero/rero-ils/issues/2774) (by @zannkukai)

**Other changes:**

- notifications: fix random unitest [\#2916](https://github.com/rero/rero-ils/pull/2916) (by @zannkukai)
- notification: Fix AT_DESK notification [\#2913](https://github.com/rero/rero-ils/pull/2913) (by @zannkukai)
- translations: replace 'Leser' by 'Kunde' in German [\#2912](https://github.com/rero/rero-ils/pull/2912) (by @PascalRepond)
- python: use poetry >= 1.1 [\#2720](https://github.com/rero/rero-ils/pull/2720) (by @rerowep)
- docs: improve issues and PR templates [\#2896](https://github.com/rero/rero-ils/pull/2896) (by @PascalRepond)
- ebooks: fix dojson subjects [\#2888](https://github.com/rero/rero-ils/pull/2888) (by @rerowep)
- document: agent identifiers [\#2876](https://github.com/rero/rero-ils/pull/2876) (by @rerowep)
- contribution: fix replace ReplaceMefIdentifiedBy [\#2856](https://github.com/rero/rero-ils/pull/2856) (by @rerowep)
- cli: fix reroils endpoints [\#2855](https://github.com/rero/rero-ils/pull/2855) (by @rerowep)
- subjects: change bf:Organization to bf:Organisation [\#2857](https://github.com/rero/rero-ils/pull/2857) (by @rerowep)
- homepage: add viewcode on ill link for the vs skin [\#2860](https://github.com/rero/rero-ils/pull/2860) (by @Garfield-fr)
- contribution: fix fixtures [\#2863](https://github.com/rero/rero-ils/pull/2863) (by @rerowep)
- contribution: adapt refs [\#2761](https://github.com/rero/rero-ils/pull/2761) (by @rerowep)
- fixtures: extract json [\#2845](https://github.com/rero/rero-ils/pull/2845) (by @rerowep)
- dependencies: update the dependencies lock file [\#2805](https://github.com/rero/rero-ils/pull/2805) (by @rerowep)
- tests: better file fixtures management [\#2833](https://github.com/rero/rero-ils/pull/2833) (by @zannkukai)

## [v1.10.0](https://github.com/rero/rero-ils/tree/v1.10.0) (2022-04-04)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.9.0...v1.10.0)

**New feature:**

- Holdings request [\#2651](https://github.com/rero/rero-ils/pull/2651) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)] [[f: notifications](https://github.com/rero/rero-ils/labels/f:%20notifications)] [[f: user management](https://github.com/rero/rero-ils/labels/f:%20user%20management)] [[f: data migration](https://github.com/rero/rero-ils/labels/f:%20data%20migration)] [[f: activity-logs](https://github.com/rero/rero-ils/labels/f:%20activity-logs)] ([vgranata](https://github.com/vgranata))

**Implemented enhancements:**

- Display 20 loans instead of 10 loans in the public patron account [\#2750](https://github.com/rero/rero-ils/issues/2750) [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)]
- The first document title should be of type `bf:Title` [\#2581](https://github.com/rero/rero-ils/issues/2581) [[f: editor](https://github.com/rero/rero-ils/labels/f:%20editor)] [[f: activity-logs](https://github.com/rero/rero-ils/labels/f:%20activity-logs)]
- Loans should be sorted in ascending order on due date [\#2263](https://github.com/rero/rero-ils/issues/2263) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)] [[f: user management](https://github.com/rero/rero-ils/labels/f:%20user%20management)]
- The organisation view is lost after a patron edited his/her profile or account [\#2195](https://github.com/rero/rero-ils/issues/2195) [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)]
- Edit profile for a patron: descriptions missing [\#2101](https://github.com/rero/rero-ils/issues/2101) [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)] [[f: user management](https://github.com/rero/rero-ils/labels/f:%20user%20management)]
- selfcheck: add column for comments [\#2744](https://github.com/rero/rero-ils/pull/2744) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: data migration](https://github.com/rero/rero-ils/labels/f:%20data%20migration)] ([lauren-d](https://github.com/lauren-d))

**Fixed bugs:**

- Field `reproductionOf` has wrong label in the document public view [\#2801](https://github.com/rero/rero-ils/issues/2801) [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)]
- The due date of a loan is displayed with a delay of one day in the UI [\#2748](https://github.com/rero/rero-ils/issues/2748) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)] [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)]
- A late renewal does not effectively generate the overdue preview fees [\#2741](https://github.com/rero/rero-ils/issues/2741) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)]
- Item tasks: temporary locations are not cleaned correctly [\#2694](https://github.com/rero/rero-ils/issues/2694) [[f: activity-logs](https://github.com/rero/rero-ils/labels/f:%20activity-logs)]
- "Show more" button doesn't work in public interface [\#2691](https://github.com/rero/rero-ils/issues/2691) [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)]
- Add fixtures: accounts, library acquisition settings, order and order lines [\#2687](https://github.com/rero/rero-ils/issues/2687)
- ProvisionActivity field : wrong separator for agents [\#2670](https://github.com/rero/rero-ils/issues/2670) [[f: editor](https://github.com/rero/rero-ils/labels/f:%20editor)]
- Item number displayed on holdings for serial and standard items [\#2494](https://github.com/rero/rero-ils/issues/2494) [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)] [[f: serials](https://github.com/rero/rero-ils/labels/f:%20serials)]
- Cancellation of a request leads in some cases to the wrong item status [\#2454](https://github.com/rero/rero-ils/issues/2454) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)]
- In the notification "Prêt impossible car l’exemplaire est déjà prêté" precise the document is on loan to another patron [\#2401](https://github.com/rero/rero-ils/issues/2401) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)]
- Item location and category update when parents holdings is changed. [\#1436](https://github.com/rero/rero-ils/issues/1436) [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)] [[f: serials](https://github.com/rero/rero-ils/labels/f:%20serials)]
- dojson: fix work access point and title [\#2824](https://github.com/rero/rero-ils/pull/2824) ([rerowep](https://github.com/rerowep))
- tests: fix acquisition translation problem [\#2823](https://github.com/rero/rero-ils/pull/2823) ([zannkukai](https://github.com/zannkukai))
- items: delete obsolete temporary locations [\#2790](https://github.com/rero/rero-ils/pull/2790) [[f: data migration](https://github.com/rero/rero-ils/labels/f:%20data%20migration)] ([BadrAly](https://github.com/BadrAly))
- operation log: fix document title for loan [\#2788](https://github.com/rero/rero-ils/pull/2788) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: activity-logs](https://github.com/rero/rero-ils/labels/f:%20activity-logs)] ([lauren-d](https://github.com/lauren-d))
- oauth: make some information optional [\#2757](https://github.com/rero/rero-ils/pull/2757) [[f: user management](https://github.com/rero/rero-ils/labels/f:%20user%20management)] ([jma](https://github.com/jma))
- Some strings of the user profile editor (public interface) are not translated [\#2000](https://github.com/rero/rero-ils/issues/2000)
- Add fixtures: accounts, library acquisition settings, order and order lines [\#2687](https://github.com/rero/rero-ils/issues/2687)
- circulation: cancel intransit request with loans [\#2756](https://github.com/rero/rero-ils/pull/2756) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([BadrAly](https://github.com/BadrAly))
- items: update location and type after parents changes [\#2747](https://github.com/rero/rero-ils/pull/2747) ([BadrAly](https://github.com/BadrAly))
- alembic: fix elasticsearch timeout [\#2743](https://github.com/rero/rero-ils/pull/2743) ([lauren-d](https://github.com/lauren-d))
- selfcheck: fix item not found. [\#2740](https://github.com/rero/rero-ils/pull/2740) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([lauren-d](https://github.com/lauren-d))

**Merged pull requests:**

- tests: fix `test_fees_after_extend` uni test [\#2807](https://github.com/rero/rero-ils/pull/2807) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([zannkukai](https://github.com/zannkukai))
- dojson: fix contribution [\#2806](https://github.com/rero/rero-ils/pull/2806) [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)] ([rerowep](https://github.com/rerowep))
- public ui: fix wrong label for ReproductionOf [\#2804](https://github.com/rero/rero-ils/pull/2804) ([PascalRepond](https://github.com/PascalRepond))
- acquisition: complete fixtures for some resources [\#2802](https://github.com/rero/rero-ils/pull/2802) ([BadrAly](https://github.com/BadrAly))
- documentation: update changelog parameters [\#2797](https://github.com/rero/rero-ils/pull/2797) ([PascalRepond](https://github.com/PascalRepond))
- item: fix item serialization [\#2789](https://github.com/rero/rero-ils/pull/2789) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([zannkukai](https://github.com/zannkukai))
- documents: escape double quotes in summary [\#2787](https://github.com/rero/rero-ils/pull/2787) ([vgranata](https://github.com/vgranata))
- documentation: rework and improve readme [\#2785](https://github.com/rero/rero-ils/pull/2785) ([PascalRepond](https://github.com/PascalRepond))
- UI: fix the profile menu name [\#2776](https://github.com/rero/rero-ils/pull/2776) ([jma](https://github.com/jma))
- circulation: fix extend end date [\#2771](https://github.com/rero/rero-ils/pull/2771) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([jma](https://github.com/jma))
- dependencies: update the dependencies lock file [\#2770](https://github.com/rero/rero-ils/pull/2770) ([rerowep](https://github.com/rerowep))
- circulation: fix checkout end date [\#2760](https://github.com/rero/rero-ils/pull/2760) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([jma](https://github.com/jma))
- dojson: fix BN [\#2754](https://github.com/rero/rero-ils/pull/2754) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)] [[f: data migration](https://github.com/rero/rero-ils/labels/f:%20data%20migration)] [[f: activity-logs](https://github.com/rero/rero-ils/labels/f:%20activity-logs)] ([rerowep](https://github.com/rerowep))
- circulation: create patron fees on extend [\#2745](https://github.com/rero/rero-ils/pull/2745) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([jma](https://github.com/jma))
- documentation: improve changelog generation [\#2738](https://github.com/rero/rero-ils/pull/2738) ([PascalRepond](https://github.com/PascalRepond))
- dependencies: update python packages [\#2736](https://github.com/rero/rero-ils/pull/2736) ([jma](https://github.com/jma))
- contributions: better update_contributions [\#2728](https://github.com/rero/rero-ils/pull/2728) ([rerowep](https://github.com/rerowep))
- monitoring: better time stamps [\#2725](https://github.com/rero/rero-ils/pull/2725) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([rerowep](https://github.com/rerowep))
- holding: better delete_standard_holdings_having_no_items [\#2724](https://github.com/rero/rero-ils/pull/2724) ([rerowep](https://github.com/rerowep))
- documentation: update PR labeler to new Github label list [\#2719](https://github.com/rero/rero-ils/pull/2719) ([PascalRepond](https://github.com/PascalRepond))
- circulation: fix extension duration calculation. [\#2686](https://github.com/rero/rero-ils/pull/2686) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([zannkukai](https://github.com/zannkukai))
- interface: keep the viewcode in the urls [\#2681](https://github.com/rero/rero-ils/pull/2681) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: user management](https://github.com/rero/rero-ils/labels/f:%20user%20management)] ([Garfield-fr](https://github.com/Garfield-fr))
- statistics: add tests, query and csv download button for librarian statistics [\#2661](https://github.com/rero/rero-ils/pull/2661) [[f: statistics](https://github.com/rero/rero-ils/labels/f:%20statistics)] ([vgranata](https://github.com/vgranata))
- acquisition: complete fixtures for some resources [\#2802](https://github.com/rero/rero-ils/pull/2802) ([BadrAly](https://github.com/BadrAly))

## [v1.9.0](https://github.com/rero/rero-ils/tree/v1.9.0) (2022-02-24)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.8.0...v1.9.0)

**Implemented enhancements:**

- Scanning a patron barcode in the circulation interface gives the following error: "Patron or item not found" [\#2677](https://github.com/rero/rero-ils/issues/2677) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)]
- Document editor: field Type : add a new main type with subtypes [\#2666](https://github.com/rero/rero-ils/issues/2666) [[f: editor](https://github.com/rero/rero-ils/labels/f:%20editor)]
- Allow to enable/disable notification creation by `config` settings [\#2665](https://github.com/rero/rero-ils/issues/2665) [[f: notifications](https://github.com/rero/rero-ils/labels/f:%20notifications)]
- Convert steps dates in iso format for patron overdue preview [\#2629](https://github.com/rero/rero-ils/issues/2629)
- Inventory : Add a checkout and due date to the export [\#2611](https://github.com/rero/rero-ils/issues/2611) [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)]
- Library holidays: add an open option for a period [\#2577](https://github.com/rero/rero-ils/issues/2577) [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)]
- Improve the Holdings detail view \(Issue's section\) [\#2554](https://github.com/rero/rero-ils/issues/2554) [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)] [[f: serials](https://github.com/rero/rero-ils/labels/f:%20serials)]
- RERO+ logo on login page [\#2544](https://github.com/rero/rero-ils/issues/2544)
- Add the edition statements in the search result \(document brief views\) [\#2429](https://github.com/rero/rero-ils/issues/2429) [[f: search](https://github.com/rero/rero-ils/labels/f:%20search)] [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)] [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)]
- Creation date mentioned in patron account [\#2377](https://github.com/rero/rero-ils/issues/2377) [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)] [[f: user management](https://github.com/rero/rero-ils/labels/f:%20user%20management)]
- Inventory list: add a facet for the temporary circulation category and temporary location [\#2364](https://github.com/rero/rero-ils/issues/2364) [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)] [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)]
- Document : Display subtitle in brief view \(public and professional\) [\#2335](https://github.com/rero/rero-ils/issues/2335) [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)] [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)] [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)]
- `responsibilityStatement` should be a quick access field [\#2324](https://github.com/rero/rero-ils/issues/2324) [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)]

**Fixed bugs:**

- Calculation of fees based on the library of the renewal or checkin, instead of the library of the checkout [\#2683](https://github.com/rero/rero-ils/issues/2683) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)]
- `request` notification not sent if library settings is incomplete [\#2656](https://github.com/rero/rero-ils/issues/2656) [[f: notifications](https://github.com/rero/rero-ils/labels/f:%20notifications)]
- Problem with the first search of a document on the pro interface [\#2652](https://github.com/rero/rero-ils/issues/2652) [[f: search](https://github.com/rero/rero-ils/labels/f:%20search)] [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)]
- Incremental overdue fees should always be calculated according to the checkout library's opening days [\#2640](https://github.com/rero/rero-ils/issues/2640) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)]
- Document editor : missing value "bul-latn"and "bul-cyrl" in language drop down menu [\#2628](https://github.com/rero/rero-ils/issues/2628) [[f: editor](https://github.com/rero/rero-ils/labels/f:%20editor)]
- Error when deleting a fine [\#2602](https://github.com/rero/rero-ils/issues/2602) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)]
- Search gives no result after applying a sort [\#2562](https://github.com/rero/rero-ils/issues/2562) [[f: search](https://github.com/rero/rero-ils/labels/f:%20search)]
- Search parameter `bestmatch` should not be required [\#2527](https://github.com/rero/rero-ils/issues/2527) [[f: search](https://github.com/rero/rero-ils/labels/f:%20search)] [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)]
- Availability of serials \(at the document level\) should be "See collections and items" if a serial holding is attached [\#2502](https://github.com/rero/rero-ils/issues/2502) [[f: professional ui](https://github.com/rero/rero-ils/labels/f:%20professional%20ui)] [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)] [[f: serials](https://github.com/rero/rero-ils/labels/f:%20serials)]
- Circ policies: overdue fees not displayed if the reminders are not configured [\#2325](https://github.com/rero/rero-ils/issues/2325) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)]

**Merged pull requests:**

- contribution: fix update-contributions [\#2723](https://github.com/rero/rero-ils/pull/2723) ([rerowep](https://github.com/rerowep))
- issues: fix 'received_date' required conditions. [\#2721](https://github.com/rero/rero-ils/pull/2721) ([zannkukai](https://github.com/zannkukai))
- item: add a organisation filter [\#2718](https://github.com/rero/rero-ils/pull/2718) ([Garfield-fr](https://github.com/Garfield-fr))
- dependencies: fix [\#2711](https://github.com/rero/rero-ils/pull/2711) ([rerowep](https://github.com/rerowep))
- modules: add logging to create [\#2709](https://github.com/rero/rero-ils/pull/2709) ([rerowep](https://github.com/rerowep))
- holding: fix delete all items for issue [\#2706](https://github.com/rero/rero-ils/pull/2706) ([rerowep](https://github.com/rerowep))
- menu: fix bad caret alignment in mobile menu [\#2702](https://github.com/rero/rero-ils/pull/2702) [[f: public ui](https://github.com/rero/rero-ils/labels/f:%20public%20ui)] ([lauren-d](https://github.com/lauren-d))
- contribution: online update [\#2699](https://github.com/rero/rero-ils/pull/2699) ([rerowep](https://github.com/rerowep))
- document: fix invenio_celery.tasks endpoints. [\#2696](https://github.com/rero/rero-ils/pull/2696) ([rerowep](https://github.com/rerowep))
- notification: disable notifications creation by config [\#2690](https://github.com/rero/rero-ils/pull/2690) ([zannkukai](https://github.com/zannkukai))
- patron transaction event: fix decimal amount [\#2682](https://github.com/rero/rero-ils/pull/2682) ([zannkukai](https://github.com/zannkukai))
- circulation: compute fees on checkout location [\#2678](https://github.com/rero/rero-ils/pull/2678) ([zannkukai](https://github.com/zannkukai))
- vendor: allow more flexibility on phone number. [\#2671](https://github.com/rero/rero-ils/pull/2671) ([zannkukai](https://github.com/zannkukai))
- general: fix RERO logo for sign-in sign-up page. [\#2669](https://github.com/rero/rero-ils/pull/2669) ([zannkukai](https://github.com/zannkukai))
- document: add `teaching material` document type [\#2668](https://github.com/rero/rero-ils/pull/2668) ([zannkukai](https://github.com/zannkukai))
- holdings: serial issue isn't new acquisition [\#2667](https://github.com/rero/rero-ils/pull/2667) ([zannkukai](https://github.com/zannkukai))
- document: fix `educationalSheet` translation [\#2664](https://github.com/rero/rero-ils/pull/2664) ([zannkukai](https://github.com/zannkukai))
- notifications: refactoring email getter function [\#2657](https://github.com/rero/rero-ils/pull/2657) ([zannkukai](https://github.com/zannkukai))
- dependencies: update the dependencies lock file [\#2655](https://github.com/rero/rero-ils/pull/2655) ([jma](https://github.com/jma))
- items: dump `request date` for any loan request [\#2646](https://github.com/rero/rero-ils/pull/2646) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] ([zannkukai](https://github.com/zannkukai))
- patron_types: add a limit for unpaid subscription [\#2644](https://github.com/rero/rero-ils/pull/2644) [[f: circulation](https://github.com/rero/rero-ils/labels/f:%20circulation)] [[f: search](https://github.com/rero/rero-ils/labels/f:%20search)] [[f: user management](https://github.com/rero/rero-ils/labels/f:%20user%20management)] [[f: data migration](https://github.com/rero/rero-ils/labels/f:%20data%20migration)] ([zannkukai](https://github.com/zannkukai))
- patrons: use ISO format for dates into API [\#2642](https://github.com/rero/rero-ils/pull/2642) [[f: user management](https://github.com/rero/rero-ils/labels/f:%20user%20management)] ([zannkukai](https://github.com/zannkukai))
- document: set `responsibilities` as essential field [\#2641](https://github.com/rero/rero-ils/pull/2641) [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)] [[f: data migration](https://github.com/rero/rero-ils/labels/f:%20data%20migration)] ([zannkukai](https://github.com/zannkukai))
- document: add Bulgarian script languages [\#2638](https://github.com/rero/rero-ils/pull/2638) [[f: data](https://github.com/rero/rero-ils/labels/f:%20data)] [[f: data migration](https://github.com/rero/rero-ils/labels/f:%20data%20migration)] ([zannkukai](https://github.com/zannkukai))
- item: fix item availability API. [\#2634](https://github.com/rero/rero-ils/pull/2634) ([zannkukai](https://github.com/zannkukai))
- search: add facets for inventory list [\#2612](https://github.com/rero/rero-ils/pull/2612) ([lauren-d](https://github.com/lauren-d))

## [v1.8.0](https://github.com/rero/rero-ils/tree/v1.8.0) (2022-01-20)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.7.0...v1.8.0)

**Implemented enhancements:**

- User account \(public\): filter by institution [\#2615](https://github.com/rero/rero-ils/issues/2615)
- Access to circulation complex from patron detailed view [\#2533](https://github.com/rero/rero-ils/issues/2533)
- Allow the librarian to see other organisations items and holdings [\#1945](https://github.com/rero/rero-ils/issues/1945)

**Fixed bugs:**

- circulation: unable to do a checkout in prof. interface [\#2626](https://github.com/rero/rero-ils/issues/2626)
- Account number: the systems says it is already taken, but it is not [\#2618](https://github.com/rero/rero-ils/issues/2618)
- circulation: problem to manage checkin operations when item/patron barcode are identical [\#2597](https://github.com/rero/rero-ils/issues/2597)
- It should not be possible to remove a temporary location used in items [\#2578](https://github.com/rero/rero-ils/issues/2578)
- Summary not displayed after clicking on 'show more' [\#2551](https://github.com/rero/rero-ils/issues/2551)
- Dates are not displayed correctly \(delay of 1 day\) in the fee tab of the patron account [\#2550](https://github.com/rero/rero-ils/issues/2550)
- "User editor" should be replaced by "Personal data" and translated [\#2538](https://github.com/rero/rero-ils/issues/2538)
- Impossible de create a patron type [\#2479](https://github.com/rero/rero-ils/issues/2479)
- Language code translation problem in the "Language of representative expression" [\#2416](https://github.com/rero/rero-ils/issues/2416)
- Often the public and professional interface changes the language [\#2277](https://github.com/rero/rero-ils/issues/2277)
- Removing a pick-up location creates bugs on the loans [\#2162](https://github.com/rero/rero-ils/issues/2162)

**Merged pull requests:**

- notification: fix `reply-to` recipient [\#2645](https://github.com/rero/rero-ils/pull/2645) ([zannkukai](https://github.com/zannkukai))
- deployment: fix flask-wiki [\#2643](https://github.com/rero/rero-ils/pull/2643) ([rerowep](https://github.com/rerowep))
- statistics: implement basic statistics for librarians [\#2632](https://github.com/rero/rero-ils/pull/2632) ([vgranata](https://github.com/vgranata))
- notifications: fix creation [\#2624](https://github.com/rero/rero-ils/pull/2624) ([rerowep](https://github.com/rerowep))
- modules: fix get_all_pids [\#2614](https://github.com/rero/rero-ils/pull/2614) ([rerowep](https://github.com/rerowep))
- Merge `US\_acquisition` on `staging` [\#2613](https://github.com/rero/rero-ils/pull/2613) ([zannkukai](https://github.com/zannkukai))
- notification: fix notification fee amount calculation [\#2600](https://github.com/rero/rero-ils/pull/2600) ([zannkukai](https://github.com/zannkukai))
- dependencies: update the dependencies lock file [\#2596](https://github.com/rero/rero-ils/pull/2596) ([rerowep](https://github.com/rerowep))
- circulation: fix overdue fees timestamp calculation [\#2593](https://github.com/rero/rero-ils/pull/2593) ([zannkukai](https://github.com/zannkukai))
- loans: dumping related circulation policy [\#2589](https://github.com/rero/rero-ils/pull/2589) ([zannkukai](https://github.com/zannkukai))
- documents: fix translation on original language field [\#2588](https://github.com/rero/rero-ils/pull/2588) ([Garfield-fr](https://github.com/Garfield-fr))
- locations: fix temporary deletion [\#2586](https://github.com/rero/rero-ils/pull/2586) ([rerowep](https://github.com/rerowep))
- jsonschema: introduce exclusiveMinimum for fields [\#2580](https://github.com/rero/rero-ils/pull/2580) ([BadrAly](https://github.com/BadrAly))
- items: delete checked-in provisional items [\#2572](https://github.com/rero/rero-ils/pull/2572) ([BadrAly](https://github.com/BadrAly))
- add organisation name on the title tag [\#2571](https://github.com/rero/rero-ils/pull/2571) ([Garfield-fr](https://github.com/Garfield-fr))
- professional: fix patron type creation [\#2566](https://github.com/rero/rero-ils/pull/2566) ([jma](https://github.com/jma))
- documents: replace identifiedBy subjects with $ref [\#2558](https://github.com/rero/rero-ils/pull/2558) ([rerowep](https://github.com/rerowep))
- holdings/items: remove query filter and add a sort on the holdings [\#2528](https://github.com/rero/rero-ils/pull/2528) ([Garfield-fr](https://github.com/Garfield-fr))

## [v1.7.0](https://github.com/rero/rero-ils/tree/v1.7.0) (2021-12-13)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.6.1...v1.7.0)

**Implemented enhancements:**

- User account: display the loans of other institutions [\#2545](https://github.com/rero/rero-ils/issues/2545)
- Fields `provisionActivity.startDate` and `provisionActivity.startDate` should be indexed [\#2517](https://github.com/rero/rero-ils/issues/2517)
- Add link to the item in the patron history \(professional interface\) [\#2499](https://github.com/rero/rero-ils/issues/2499)
- Display a warning when canceling in the editor [\#2413](https://github.com/rero/rero-ils/issues/2413)

**Fixed bugs:**

- Item circulation history does not display most of the transactions [\#2531](https://github.com/rero/rero-ils/issues/2531)
- Operation history for items, holdings, documents cannot be opened and displayed [\#2530](https://github.com/rero/rero-ils/issues/2530)
- Impossible to save a document with field `seriesStatement` [\#2529](https://github.com/rero/rero-ils/issues/2529)
- Some barcode searches giving too many results [\#2526](https://github.com/rero/rero-ils/issues/2526)
- Typo error in document JSON schema, `adminMetadata`: "Core leve" [\#2519](https://github.com/rero/rero-ils/issues/2519)
- The SIP2 connexion for Cantook fails most of the time [\#2462](https://github.com/rero/rero-ils/issues/2462)
- Checkout possible only after cancelling the request of the patron [\#2367](https://github.com/rero/rero-ils/issues/2367)
- Server error if the checkout is made from a library that does not have any pick-up location [\#2318](https://github.com/rero/rero-ils/issues/2318)
- Person and corporate body search should be restricted on the organisation scope [\#2176](https://github.com/rero/rero-ils/issues/2176)
- Subtype facets are buggy on the "import from web" interface [\#2065](https://github.com/rero/rero-ils/issues/2065)
- Parts of public patron account are not translated [\#1819](https://github.com/rero/rero-ils/issues/1819)

**Closed issues:**

- Loan expiry notices sent only once, even in case of renewals [\#2470](https://github.com/rero/rero-ils/issues/2470)
- BnF: only the EAN is imported, ISBN is ignored. [\#1825](https://github.com/rero/rero-ils/issues/1825)

**Merged pull requests:**

- translations: translate v1.7.0 [\#2590](https://github.com/rero/rero-ils/pull/2590) ([vgranata](https://github.com/vgranata))
- notifications: fix multiple notification creation [\#2583](https://github.com/rero/rero-ils/pull/2583) ([zannkukai](https://github.com/zannkukai))
- PatronTransaction: fix event creation [\#2582](https://github.com/rero/rero-ils/pull/2582) ([zannkukai](https://github.com/zannkukai))
- dependencies: update the dependencies lock file [\#2570](https://github.com/rero/rero-ils/pull/2570) ([rerowep](https://github.com/rerowep))
- notifications: fix email_notification_type [\#2568](https://github.com/rero/rero-ils/pull/2568) ([rerowep](https://github.com/rerowep))
- import: fix links for contributors with DNB identifiers [\#2564](https://github.com/rero/rero-ils/pull/2564) ([benerken](https://github.com/benerken))
- dependencies: update the dependencies lock file [\#2561](https://github.com/rero/rero-ils/pull/2561) ([jma](https://github.com/jma))
- documents: fix reference exist test [\#2555](https://github.com/rero/rero-ils/pull/2555) ([rerowep](https://github.com/rerowep))
- notifications: fix overdue notification creation [\#2552](https://github.com/rero/rero-ils/pull/2552) ([zannkukai](https://github.com/zannkukai))
- ui: add a location level in facets [\#2547](https://github.com/rero/rero-ils/pull/2547) ([benerken](https://github.com/benerken))
- items: find item creation problem [\#2540](https://github.com/rero/rero-ils/pull/2540) ([rerowep](https://github.com/rerowep))
- operation logs: fix query if the user is both patron and librarian role [\#2536](https://github.com/rero/rero-ils/pull/2536) ([Garfield-fr](https://github.com/Garfield-fr))
- documents: delete default value on identifiedby field [\#2535](https://github.com/rero/rero-ils/pull/2535) ([Garfield-fr](https://github.com/Garfield-fr))
- documents: fixes too many results [\#2534](https://github.com/rero/rero-ils/pull/2534) ([jma](https://github.com/jma))
- notifications: fix request notification without recipient [\#2525](https://github.com/rero/rero-ils/pull/2525) ([rerowep](https://github.com/rerowep))
- ebook: fix import [\#2524](https://github.com/rero/rero-ils/pull/2524) ([rerowep](https://github.com/rerowep))
- documents: fix core level [\#2520](https://github.com/rero/rero-ils/pull/2520) ([rerowep](https://github.com/rerowep))
- documents: find and replace identifiedBy [\#2518](https://github.com/rero/rero-ils/pull/2518) ([rerowep](https://github.com/rerowep))
- notifications: fix reminders notification template [\#2508](https://github.com/rero/rero-ils/pull/2508) ([zannkukai](https://github.com/zannkukai))
- documents: validate JSON references [\#2506](https://github.com/rero/rero-ils/pull/2506) ([rerowep](https://github.com/rerowep))
- monitoring: improve diff from ES to DB calculation [\#2490](https://github.com/rero/rero-ils/pull/2490) ([rerowep](https://github.com/rerowep))
- circulation: add automatic request expiration [\#2485](https://github.com/rero/rero-ils/pull/2485) ([zannkukai](https://github.com/zannkukai))
- circulation: support non-circulating libraries [\#2431](https://github.com/rero/rero-ils/pull/2431) ([BadrAly](https://github.com/BadrAly))
- import: add new sources to import from the web [\#2394](https://github.com/rero/rero-ils/pull/2394) ([benerken](https://github.com/benerken))

## [v1.6.1](https://github.com/rero/rero-ils/tree/v1.6.1) (2021-11-11)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.6.0...v1.6.1)

**Merged pull requests:**

- acquisition: calculate indexed fields [\#2512](https://github.com/rero/rero-ils/pull/2512) ([BadrAly](https://github.com/BadrAly))
- setup: fix setup script [\#2510](https://github.com/rero/rero-ils/pull/2510) ([rerowep](https://github.com/rerowep))
- setup: fix setup script [\#2509](https://github.com/rero/rero-ils/pull/2509) ([rerowep](https://github.com/rerowep))
- dependencies: fix wtform [\#2507](https://github.com/rero/rero-ils/pull/2507) ([jma](https://github.com/jma))
- indexer: use different queues for indexing [\#2492](https://github.com/rero/rero-ils/pull/2492) ([rerowep](https://github.com/rerowep))

## [v1.6.0](https://github.com/rero/rero-ils/tree/v1.6.0) (2021-10-28)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.5.1...v1.6.0)

**Implemented enhancements:**

- Make field "second_call_number" visible in requests interface [\#2398](https://github.com/rero/rero-ils/issues/2398)
- Anonymise loans with some delay after they are closed [\#2068](https://github.com/rero/rero-ils/issues/2068)

**Fixed bugs:**

- It should not be possible to link an order line to a harvested document [\#2439](https://github.com/rero/rero-ils/issues/2439)
- 2 translations disappeared after `v1.5.0` [\#2438](https://github.com/rero/rero-ils/issues/2438)
- Overdue notifications: inconsistency between reminder numbers [\#2390](https://github.com/rero/rero-ils/issues/2390)
- Fee counter not correct in the patron account \(public interface\) [\#2319](https://github.com/rero/rero-ils/issues/2319)
- Manage deleted patron during the loan anonymisation [\#2251](https://github.com/rero/rero-ils/issues/2251)
- Patron profile does not always contains the opened ILL requests [\#1902](https://github.com/rero/rero-ils/issues/1902)
- The transaction history should base on the operation logs and not on the loans [\#1227](https://github.com/rero/rero-ils/issues/1227)
- Search diacritics issues: économie vs economie [\#2396](https://github.com/rero/rero-ils/issues/2396)
- Creating an item template from an existing item creates errors [\#2385](https://github.com/rero/rero-ils/issues/2385)
- Availability sent to the owning library instead of the pickup [\#2373](https://github.com/rero/rero-ils/issues/2373)
- Document: the temporary location URL \(route\) is wrong [\#2337](https://github.com/rero/rero-ils/issues/2337)
- Due date not computed correcty \(also after renewal\) [\#2198](https://github.com/rero/rero-ils/issues/2198)
- notifications: fix fixtures notification [\#2477](https://github.com/rero/rero-ils/pull/2477) ([BadrAly](https://github.com/BadrAly))
- holdings: fix serial item deletion in ES [\#2453](https://github.com/rero/rero-ils/pull/2453) ([rerowep](https://github.com/rerowep))

**Closed issues:**

- Notification should be cancelled if item is deleted [\#2410](https://github.com/rero/rero-ils/issues/2410)
- Document model : add "note" in the Languages field [\#1867](https://github.com/rero/rero-ils/issues/1867)

**Merged pull requests:**

- release: v1.6.0 [\#2487](https://github.com/rero/rero-ils/pull/2487) ([jma](https://github.com/jma))
- loans: fix loan_anonymizer [\#2433](https://github.com/rero/rero-ils/pull/2433) ([rerowep](https://github.com/rerowep))
- documents: improve work access point field [\#2478](https://github.com/rero/rero-ils/pull/2478) ([Garfield-fr](https://github.com/Garfield-fr))
- security: update dependencies [\#2475](https://github.com/rero/rero-ils/pull/2475) ([rerowep](https://github.com/rerowep))
- cli: reindex into a second index [\#2468](https://github.com/rero/rero-ils/pull/2468) ([jma](https://github.com/jma))
- documents: translate issuance subtype [\#2467](https://github.com/rero/rero-ils/pull/2467) ([Garfield-fr](https://github.com/Garfield-fr))
- staging [\#2466](https://github.com/rero/rero-ils/pull/2466) ([iGormilhit](https://github.com/iGormilhit))
- translations: translate v1.6.0 [\#2461](https://github.com/rero/rero-ils/pull/2461) ([iGormilhit](https://github.com/iGormilhit))
- circulation: update invenio-circulation to v1.0.0a33 [\#2447](https://github.com/rero/rero-ils/pull/2447) ([BadrAly](https://github.com/BadrAly))
- templates: suppress links from the data section [\#2444](https://github.com/rero/rero-ils/pull/2444) ([BadrAly](https://github.com/BadrAly))
- items: add second call_number on dump [\#2442](https://github.com/rero/rero-ils/pull/2442) ([zannkukai](https://github.com/zannkukai))
- documents: add note for language [\#2441](https://github.com/rero/rero-ils/pull/2441) ([rerowep](https://github.com/rerowep))
- circulation: fix anonymization behavior [\#2440](https://github.com/rero/rero-ils/pull/2440) ([zannkukai](https://github.com/zannkukai))
- users: case insensitive email validation [\#2437](https://github.com/rero/rero-ils/pull/2437) ([rerowep](https://github.com/rerowep))
- documents: add identifiedBy subfield on some fields [\#2428](https://github.com/rero/rero-ils/pull/2428) ([Garfield-fr](https://github.com/Garfield-fr))
- documents: index subjects as keyword [\#2402](https://github.com/rero/rero-ils/pull/2402) ([rerowep](https://github.com/rerowep))
- notifications: generalize notification resource [\#2393](https://github.com/rero/rero-ils/pull/2393) ([zannkukai](https://github.com/zannkukai))
- data: implement stop words [\#2387](https://github.com/rero/rero-ils/pull/2387) ([Garfield-fr](https://github.com/Garfield-fr))

## [v1.5.1](https://github.com/rero/rero-ils/tree/v1.5.1) (2021-10-06)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.5.0...v1.5.1)

**Implemented enhancements:**

- Make the field "gender" visible on the patron view [\#2399](https://github.com/rero/rero-ils/issues/2399)

**Merged pull requests:**

- documents: fix libraries aggregations [\#2434](https://github.com/rero/rero-ils/pull/2434) ([jma](https://github.com/jma))
- dependencies: fix jsonschema [\#2432](https://github.com/rero/rero-ils/pull/2432) ([rerowep](https://github.com/rerowep))
- release: v1.5.1 [\#2445](https://github.com/rero/rero-ils/pull/2445) ([iGormilhit](https://github.com/iGormilhit))
- theme: fix wrong URL on production front pages [\#2443](https://github.com/rero/rero-ils/pull/2443) ([iGormilhit](https://github.com/iGormilhit))
- circulation: fix loan end_date [\#2435](https://github.com/rero/rero-ils/pull/2435) ([zannkukai](https://github.com/zannkukai))

## [v1.5.0](https://github.com/rero/rero-ils/tree/v1.5.0) (2021-09-30)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.11...v1.5.0)

**Implemented enhancements:**

- Make the document typehead of the document editor usable [\#2249](https://github.com/rero/rero-ils/issues/2249)
- Adapt the field list in quick access in the document editor [\#1921](https://github.com/rero/rero-ils/issues/1921)
- An autocomplete enables to create links between documents [\#1920](https://github.com/rero/rero-ils/issues/1920)
- Delete a holdings with items should be possible [\#1720](https://github.com/rero/rero-ils/issues/1720)
- documents: optimize serialization [\#2309](https://github.com/rero/rero-ils/pull/2309) ([Garfield-fr](https://github.com/Garfield-fr))
- local fields: improve validation [\#2268](https://github.com/rero/rero-ils/pull/2268) ([Garfield-fr](https://github.com/Garfield-fr))

**Fixed bugs:**

- It should not be possible to delete a document that is linked to another document [\#2414](https://github.com/rero/rero-ils/issues/2414)
- Some items have been loaded with the same barcode [\#2272](https://github.com/rero/rero-ils/issues/2272)
- Check-in form loads all previous loans at each checkin [\#2259](https://github.com/rero/rero-ils/issues/2259)
- Sometimes the input field is not cleared in the 2 circulation forms. [\#2244](https://github.com/rero/rero-ils/issues/2244)
- Issues become "late" one day too early [\#2224](https://github.com/rero/rero-ils/issues/2224)
- Corporate bodies with subdivision are displayed with quotes and square brackets [\#2213](https://github.com/rero/rero-ils/issues/2213)
- Request list: the wrong pick-up name is displayed [\#2207](https://github.com/rero/rero-ils/issues/2207)
- Remove an item with linked fees should open a warning [\#2102](https://github.com/rero/rero-ils/issues/2102)
- Duplicate item, or item list different in public and professional interface [\#2095](https://github.com/rero/rero-ils/issues/2095)
- When editing a resource, default values are automatically added to fields \(that were not present before edition\) [\#2080](https://github.com/rero/rero-ils/issues/2080)
- Two users can have the same e-mail if the case is different. [\#2048](https://github.com/rero/rero-ils/issues/2048)
- Two API requests for on search query on the global search [\#1970](https://github.com/rero/rero-ils/issues/1970)
- Field `modeOfIssuance.subtype` sometimes not imported [\#1928](https://github.com/rero/rero-ils/issues/1928)
- Zabix should capture when the schedular does not execute the tasks [\#1339](https://github.com/rero/rero-ils/issues/1339)
- operation logs: restore configuration [\#2421](https://github.com/rero/rero-ils/pull/2421) ([Garfield-fr](https://github.com/Garfield-fr))
- items: disable the delete action if there is a fee [\#2271](https://github.com/rero/rero-ils/pull/2271) ([Garfield-fr](https://github.com/Garfield-fr))
- selfcheck: fix patron informations [\#2248](https://github.com/rero/rero-ils/pull/2248) ([jma](https://github.com/jma))

**Closed issues:**

- Generate square brackets in genre_form field [\#2237](https://github.com/rero/rero-ils/issues/2237)
- Collection should have metadata table in DB [\#2193](https://github.com/rero/rero-ils/issues/2193)
- Remove validation on field `copyrightDate` [\#2214](https://github.com/rero/rero-ils/issues/2214)
- Wrong default value of `subject.source` and `genreForm.source` [\#2212](https://github.com/rero/rero-ils/issues/2212)
- Item types CLI does not work as expected [\#1992](https://github.com/rero/rero-ils/issues/1992)
- Add a request on an item should not update the operation logs [\#1779](https://github.com/rero/rero-ils/issues/1779)

**Merged pull requests:**

- release: v1.5.0 [\#2425](https://github.com/rero/rero-ils/pull/2425) ([iGormilhit](https://github.com/iGormilhit))
- translations: complete v1.5.0 translations [\#2424](https://github.com/rero/rero-ils/pull/2424) ([iGormilhit](https://github.com/iGormilhit))
- dev [\#2420](https://github.com/rero/rero-ils/pull/2420) ([iGormilhit](https://github.com/iGormilhit))
- notification: fix loan notification candidates [\#2417](https://github.com/rero/rero-ils/pull/2417) ([zannkukai](https://github.com/zannkukai))
- documentation: add a minimal security policy [\#2415](https://github.com/rero/rero-ils/pull/2415) ([iGormilhit](https://github.com/iGormilhit))
- documentation: extend labeler rules [\#2409](https://github.com/rero/rero-ils/pull/2409) ([iGormilhit](https://github.com/iGormilhit))
- translations: translate v1.5.0 [\#2404](https://github.com/rero/rero-ils/pull/2404) ([iGormilhit](https://github.com/iGormilhit))
- operation logs: untrack some changes. [\#2395](https://github.com/rero/rero-ils/pull/2395) ([zannkukai](https://github.com/zannkukai))
- footer: fix missing version [\#2392](https://github.com/rero/rero-ils/pull/2392) ([Garfield-fr](https://github.com/Garfield-fr))
- documents: prevent referenced document deletion [\#2389](https://github.com/rero/rero-ils/pull/2389) ([rerowep](https://github.com/rerowep))
- templates: prevent resolving $ref from data field [\#2386](https://github.com/rero/rero-ils/pull/2386) ([zannkukai](https://github.com/zannkukai))
- patrons: improve patron dumping [\#2384](https://github.com/rero/rero-ils/pull/2384) ([zannkukai](https://github.com/zannkukai))
- documents: create documents with item CLI [\#2371](https://github.com/rero/rero-ils/pull/2371) ([rerowep](https://github.com/rerowep))
- editor: remove default values on optional fields [\#2316](https://github.com/rero/rero-ils/pull/2316) ([Garfield-fr](https://github.com/Garfield-fr))
- selfcheck: force the version [\#2250](https://github.com/rero/rero-ils/pull/2250) ([jma](https://github.com/jma))
- contributions: improve display on detailed view [\#2246](https://github.com/rero/rero-ils/pull/2246) ([Garfield-fr](https://github.com/Garfield-fr))
- theme: update the demo website frontpage [\#2245](https://github.com/rero/rero-ils/pull/2245) ([iGormilhit](https://github.com/iGormilhit))
- documents: display all fields on the detail view [\#2241](https://github.com/rero/rero-ils/pull/2241) ([Garfield-fr](https://github.com/Garfield-fr))
- document: no default value for `subject.source` [\#2233](https://github.com/rero/rero-ils/pull/2233) ([zannkukai](https://github.com/zannkukai))
- document: fix corporate bodies subdivision serialization [\#2231](https://github.com/rero/rero-ils/pull/2231) ([zannkukai](https://github.com/zannkukai))
- document: remove pattern on `copyrightDate` field [\#2230](https://github.com/rero/rero-ils/pull/2230) ([zannkukai](https://github.com/zannkukai))
- holdings: allow deletion of serials holdings [\#2219](https://github.com/rero/rero-ils/pull/2219) ([rerowep](https://github.com/rerowep))
- items: fix loans circulation dump [\#2210](https://github.com/rero/rero-ils/pull/2210) ([zannkukai](https://github.com/zannkukai))
- collections: create a specific DB table [\#2208](https://github.com/rero/rero-ils/pull/2208) ([zannkukai](https://github.com/zannkukai))
- editor: remove imported fields on quick list [\#2169](https://github.com/rero/rero-ils/pull/2169) ([Garfield-fr](https://github.com/Garfield-fr))
- design: improve responsive interface [\#2132](https://github.com/rero/rero-ils/pull/2132) ([zannkukai](https://github.com/zannkukai))
- ILL requests: allow free text into year field [\#2116](https://github.com/rero/rero-ils/pull/2116) ([zannkukai](https://github.com/zannkukai))

## [v1.4.11](https://github.com/rero/rero-ils/tree/v1.4.11) (2021-09-14)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.10...v1.4.11)

**Merged pull requests:**

- loans: fix requested items dump [\#2382](https://github.com/rero/rero-ils/pull/2382) ([zannkukai](https://github.com/zannkukai))
- acquisition: create acquisition resources dumpers [\#2369](https://github.com/rero/rero-ils/pull/2369) ([zannkukai](https://github.com/zannkukai))
- release: v1.4.11 [\#2381](https://github.com/rero/rero-ils/pull/2381) ([iGormilhit](https://github.com/iGormilhit))
- theme: change the link for ILL prices [\#2380](https://github.com/rero/rero-ils/pull/2380) ([iGormilhit](https://github.com/iGormilhit))
- professional: fix angular assets [\#2379](https://github.com/rero/rero-ils/pull/2379) ([jma](https://github.com/jma))

## [v1.4.10](https://github.com/rero/rero-ils/tree/v1.4.10) (2021-09-09)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.9...v1.4.10)

**Implemented enhancements:**

- Add indexes for retrieval when linkink document to another document or authority [\#2352](https://github.com/rero/rero-ils/issues/2352)
- Disable "add request" button after first click [\#2317](https://github.com/rero/rero-ils/issues/2317)
- Edition: performance [\#1747](https://github.com/rero/rero-ils/issues/1747)

**Fixed bugs:**

- 2nd, 3rd… overdue notification \(reminders\) should be identified in the body message [\#2348](https://github.com/rero/rero-ils/issues/2348)
- Request list: all items with a temporary circulation category are hidden [\#2296](https://github.com/rero/rero-ils/issues/2296)
- Late issues list should take into account the locations linked to my login [\#2284](https://github.com/rero/rero-ils/issues/2284)

**Closed issues:**

- "Press space for all" only display the 20 first fields in the editor [\#1908](https://github.com/rero/rero-ils/issues/1908)

**Merged pull requests:**

- release: v1.4.10 [\#2378](https://github.com/rero/rero-ils/pull/2378) ([iGormilhit](https://github.com/iGormilhit))
- translations: translate v1.5.0 [\#2374](https://github.com/rero/rero-ils/pull/2374) ([iGormilhit](https://github.com/iGormilhit))
- security: update dependencies [\#2344](https://github.com/rero/rero-ils/pull/2344) ([rerowep](https://github.com/rerowep))
- items: fix requested loans by library list [\#2307](https://github.com/rero/rero-ils/pull/2307) ([zannkukai](https://github.com/zannkukai))

## [v1.4.9](https://github.com/rero/rero-ils/tree/v1.4.9) (2021-09-04)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.8...v1.4.9)

**Fixed bugs:**

- Some due soon notifications are sent too early [\#2336](https://github.com/rero/rero-ils/issues/2336)
- Reminders notifications are not generated correctly [\#2303](https://github.com/rero/rero-ils/issues/2303)
- Notifications sent to the library \(for printing\) instead of the patron [\#2279](https://github.com/rero/rero-ils/issues/2279)

**Merged pull requests:**

- library: update resource for acquisition settings [\#2361](https://github.com/rero/rero-ils/pull/2361) ([zannkukai](https://github.com/zannkukai))
- notifications: do not send email in case of error [\#2342](https://github.com/rero/rero-ils/pull/2342) ([jma](https://github.com/jma))
- locations: improve reason not to delete [\#2366](https://github.com/rero/rero-ils/pull/2366) ([rerowep](https://github.com/rerowep))
- release: v1.4.9 [\#2365](https://github.com/rero/rero-ils/pull/2365) ([iGormilhit](https://github.com/iGormilhit))
- locations: fix delete locations used in loans [\#2362](https://github.com/rero/rero-ils/pull/2362) ([rerowep](https://github.com/rerowep))
- notifications: process due soon, overdue almost without delay [\#2360](https://github.com/rero/rero-ils/pull/2360) ([jma](https://github.com/jma))
- selfcheck: fix checkout on item with pick-up status [\#2359](https://github.com/rero/rero-ils/pull/2359) ([lauren-d](https://github.com/lauren-d))
- notifications: add due soon date [\#2357](https://github.com/rero/rero-ils/pull/2357) ([jma](https://github.com/jma))
- locations: fix delete locations used in loans [\#2355](https://github.com/rero/rero-ils/pull/2355) ([rerowep](https://github.com/rerowep))
- selfcheck: fix attibute error [\#2351](https://github.com/rero/rero-ils/pull/2351) ([lauren-d](https://github.com/lauren-d))
- patrons: ignore created loans at patrons deletion [\#2350](https://github.com/rero/rero-ils/pull/2350) ([BadrAly](https://github.com/BadrAly))
- notifications: fix overdue without library open days [\#2349](https://github.com/rero/rero-ils/pull/2349) ([jma](https://github.com/jma))
- loans: handle loans without patrons [\#2347](https://github.com/rero/rero-ils/pull/2347) ([rerowep](https://github.com/rerowep))
- notifications: support pickup location deletion [\#2346](https://github.com/rero/rero-ils/pull/2346) ([rerowep](https://github.com/rerowep))
- notifications: add cancel notification [\#2345](https://github.com/rero/rero-ils/pull/2345) ([jma](https://github.com/jma))
- monitoring: time stamp without expiration [\#2343](https://github.com/rero/rero-ils/pull/2343) ([rerowep](https://github.com/rerowep))

## [v1.4.8](https://github.com/rero/rero-ils/tree/v1.4.8) (2021-08-26)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.7...v1.4.8)

**Implemented enhancements:**

- Request expiration date should be displayed on requests list for items to pick up [\#2266](https://github.com/rero/rero-ils/issues/2266)
- Readability of grouped notifications to be improved. [\#2247](https://github.com/rero/rero-ils/issues/2247)

**Fixed bugs:**

- Impossible to save a duplicated document that does not contain all default values [\#2308](https://github.com/rero/rero-ils/issues/2308)
- Availability notification: wrong recipient or notification not sent at all [\#2300](https://github.com/rero/rero-ils/issues/2300)
- The link to the patron account should redirect to a login page if the user is not authentified [\#2282](https://github.com/rero/rero-ils/issues/2282)
- Error 500 on the document JSON schema when opening an empty document editor [\#2150](https://github.com/rero/rero-ils/issues/2150)
- public interface : too many clicks to get all items of a holding [\#2326](https://github.com/rero/rero-ils/issues/2326)

**Merged pull requests:**

- release: v1.4.8 [\#2338](https://github.com/rero/rero-ils/pull/2338) ([iGormilhit](https://github.com/iGormilhit))
- notifications: use the library name for pickup_name [\#2333](https://github.com/rero/rero-ils/pull/2333) ([jma](https://github.com/jma))
- loans: fix serializer for deleted item or doc [\#2332](https://github.com/rero/rero-ils/pull/2332) ([jma](https://github.com/jma))
- theme: fix another typos on the VS frontpage [\#2330](https://github.com/rero/rero-ils/pull/2330) ([iGormilhit](https://github.com/iGormilhit))
- selfcheck: improve circulation error messages [\#2329](https://github.com/rero/rero-ils/pull/2329) ([lauren-d](https://github.com/lauren-d))
- notifications: log the error [\#2328](https://github.com/rero/rero-ils/pull/2328) ([jma](https://github.com/jma))
- sru: fix search [\#2321](https://github.com/rero/rero-ils/pull/2321) ([rerowep](https://github.com/rerowep))
- notifications: fix notification problems [\#2312](https://github.com/rero/rero-ils/pull/2312) ([zannkukai](https://github.com/zannkukai))
- notification: fix patron profile URL [\#2302](https://github.com/rero/rero-ils/pull/2302) ([zannkukai](https://github.com/zannkukai))

## [v1.4.7](https://github.com/rero/rero-ils/tree/v1.4.7) (2021-08-24)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.6...v1.4.7)

**Fixed bugs:**

- Availability notification: wrong pick-up location name [\#2295](https://github.com/rero/rero-ils/issues/2295)
- Temporary circulation category : circulation info not displayed [\#2273](https://github.com/rero/rero-ils/issues/2273)
- A template created from an existing record can't be used [\#2269](https://github.com/rero/rero-ils/issues/2269)
- Wrong pick-up location name in the booking notification [\#2262](https://github.com/rero/rero-ils/issues/2262)
- Some added local fields not displayed in the professional interface [\#2257](https://github.com/rero/rero-ils/issues/2257)
- The cancel button of the delete dialog on a detail view returns to an empty document [\#2253](https://github.com/rero/rero-ils/issues/2253)
- The request date is modified when an action is done on the loan [\#2235](https://github.com/rero/rero-ils/issues/2235)
- Requests for patrons by librarians are impossible with librarian accounts of a specific library [\#2234](https://github.com/rero/rero-ils/issues/2234)
- Apparently connected to someone else session [\#2168](https://github.com/rero/rero-ils/issues/2168)

**Closed issues:**

- Wrong default value of `genreForm.source` [\#2310](https://github.com/rero/rero-ils/issues/2310)

**Merged pull requests:**

- documents: fix duplicate documents [\#2305](https://github.com/rero/rero-ils/pull/2305) ([rerowep](https://github.com/rerowep))
- documents: Fix subdivisions separator [\#2298](https://github.com/rero/rero-ils/pull/2298) ([rerowep](https://github.com/rerowep))
- translations: translate v1.4.7 [\#2293](https://github.com/rero/rero-ils/pull/2293) ([jma](https://github.com/jma))
- notifications: fix pickup name for booking [\#2290](https://github.com/rero/rero-ils/pull/2290) ([jma](https://github.com/jma))
- sip2: improve selfcheck checkout [\#2274](https://github.com/rero/rero-ils/pull/2274) ([lauren-d](https://github.com/lauren-d))
- template: remove pid from template record [\#2270](https://github.com/rero/rero-ils/pull/2270) ([BadrAly](https://github.com/BadrAly))
- security: update dependencies [\#2261](https://github.com/rero/rero-ils/pull/2261) ([sebdeleze](https://github.com/sebdeleze))
- issues: fix late issue generation. [\#2238](https://github.com/rero/rero-ils/pull/2238) ([zannkukai](https://github.com/zannkukai))
- theme: fix typos on the VS frontpage \(de\) [\#2320](https://github.com/rero/rero-ils/pull/2320) ([iGormilhit](https://github.com/iGormilhit))
- circulation: fix request with different locations [\#2260](https://github.com/rero/rero-ils/pull/2260) ([jma](https://github.com/jma))

## [v1.4.6](https://github.com/rero/rero-ils/tree/v1.4.6) (2021-07-22)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.5...v1.4.6)

**Fixed bugs:**

- Unable to check-in items [\#2185](https://github.com/rero/rero-ils/issues/2185)
- Request list: items that have a temporary circulation category "not available" are still displayed for validation [\#2225](https://github.com/rero/rero-ils/issues/2225)
- The library facet of the organisation view of the public interface is empty [\#2215](https://github.com/rero/rero-ils/issues/2215)
- Request is sent to the wrong e-mail and even if the document is on loan [\#2152](https://github.com/rero/rero-ils/issues/2152)

**Closed issues:**

- Booking notification: patron name is not correct [\#2197](https://github.com/rero/rero-ils/issues/2197)
- Request notifications sent for items that are not available [\#2191](https://github.com/rero/rero-ils/issues/2191)
- Some e-mails / notifications for the patron sent to the library don't have the addressee block [\#2188](https://github.com/rero/rero-ils/issues/2188)

**Merged pull requests:**

- release: v1.4.6 [\#2232](https://github.com/rero/rero-ils/pull/2232) ([iGormilhit](https://github.com/iGormilhit))
- homepage: add warning about request on bulle page [\#2229](https://github.com/rero/rero-ils/pull/2229) ([iGormilhit](https://github.com/iGormilhit))
- translations: translate v1.5.0 [\#2228](https://github.com/rero/rero-ils/pull/2228) ([iGormilhit](https://github.com/iGormilhit))
- Translations update from Weblate [\#2227](https://github.com/rero/rero-ils/pull/2227) ([weblate](https://github.com/weblate))
- requests: hide non available items from the list [\#2226](https://github.com/rero/rero-ils/pull/2226) ([Garfield-fr](https://github.com/Garfield-fr))
- notifications: fix request with temporary item type [\#2223](https://github.com/rero/rero-ils/pull/2223) ([jma](https://github.com/jma))
- notifications: add request patron information [\#2222](https://github.com/rero/rero-ils/pull/2222) ([jma](https://github.com/jma))
- notifications: fix patron address block missing [\#2221](https://github.com/rero/rero-ils/pull/2221) ([jma](https://github.com/jma))
- notifications: fix patron with additional email [\#2220](https://github.com/rero/rero-ils/pull/2220) ([jma](https://github.com/jma))
- public ui: fix missing library facet on org view [\#2217](https://github.com/rero/rero-ils/pull/2217) ([jma](https://github.com/jma))
- users: verify that user exists when logging in [\#2216](https://github.com/rero/rero-ils/pull/2216) ([rerowep](https://github.com/rerowep))
- tasks: add the holdings deletion task [\#2141](https://github.com/rero/rero-ils/pull/2141) ([BadrAly](https://github.com/BadrAly))
- operation_log: replace pid by value for operation_log indexing [\#2138](https://github.com/rero/rero-ils/pull/2138) ([BadrAly](https://github.com/BadrAly))

## [v1.4.5](https://github.com/rero/rero-ils/tree/v1.4.5) (2021-07-20)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.4...v1.4.5)

**Implemented enhancements:**

- Item are displayed on the fly on document detailed view [\#2134](https://github.com/rero/rero-ils/issues/2134)
- Holdings are collapsed by default in the public and professional document detailed view [\#2133](https://github.com/rero/rero-ils/issues/2133)

**Fixed bugs:**

- Document editor: Form validation error when adding the usageAndAccessPolicy field [\#2202](https://github.com/rero/rero-ils/issues/2202)
- Unable to compile `public-holdings-items` UI project [\#2172](https://github.com/rero/rero-ils/issues/2172)

**Merged pull requests:**

- documents: add default value on hidden type field [\#2206](https://github.com/rero/rero-ils/pull/2206) ([Garfield-fr](https://github.com/Garfield-fr))
- items: make the aggregations optional [\#2205](https://github.com/rero/rero-ils/pull/2205) ([jma](https://github.com/jma))
- users: verify that user exists when logging in [\#2204](https://github.com/rero/rero-ils/pull/2204) ([rerowep](https://github.com/rerowep))
- sru: add one more level [\#2203](https://github.com/rero/rero-ils/pull/2203) ([rerowep](https://github.com/rerowep))
- indexer: add from and until date [\#2199](https://github.com/rero/rero-ils/pull/2199) ([rerowep](https://github.com/rerowep))

## [v1.4.4](https://github.com/rero/rero-ils/tree/v1.4.4) (2021-07-19)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.3...v1.4.4)

**Implemented enhancements:**

- Entered data can be easily lost in the modal window of the user editor [\#2098](https://github.com/rero/rero-ils/issues/2098)

**Fixed bugs:**

- It is not possible to search documents by their second call number. [\#2106](https://github.com/rero/rero-ils/issues/2106)
- Checkout on item of type "issue" creates server error and the item is not reindexed [\#2187](https://github.com/rero/rero-ils/issues/2187)
- document `adminMetadata` is required but hidden by default [\#2180](https://github.com/rero/rero-ils/issues/2180)

**Closed issues:**

- import BNF : suject fields are not imported in right field [\#2175](https://github.com/rero/rero-ils/issues/2175)
- `classification` of type `classification\_musicale\_instruments` misses the required fields [\#2136](https://github.com/rero/rero-ils/issues/2136)
- The availability of a serial item should not be "on shelf" when it's not yet received [\#2063](https://github.com/rero/rero-ils/issues/2063)
- Interlibrary loan request should be editable by a librarian of another library [\#1871](https://github.com/rero/rero-ils/issues/1871)
- ILL request: `year` should be a free text field [\#1632](https://github.com/rero/rero-ils/issues/1632)

**Merged pull requests:**

- theme: fix links on the frontpages [\#2196](https://github.com/rero/rero-ils/pull/2196) ([iGormilhit](https://github.com/iGormilhit))
- documents: add autocomplete for document link [\#2194](https://github.com/rero/rero-ils/pull/2194) ([zannkukai](https://github.com/zannkukai))
- sip2: fix date format [\#2192](https://github.com/rero/rero-ils/pull/2192) ([lauren-d](https://github.com/lauren-d))
- circulation: fix item serial checkout [\#2190](https://github.com/rero/rero-ils/pull/2190) ([jma](https://github.com/jma))
- search: add an option to limit the `i18n\_aggs` [\#2186](https://github.com/rero/rero-ils/pull/2186) ([jma](https://github.com/jma))
- monitoring: improve operation logs monitoring [\#2184](https://github.com/rero/rero-ils/pull/2184) ([rerowep](https://github.com/rerowep))
- ill requests: fix edit permission. [\#2183](https://github.com/rero/rero-ils/pull/2183) ([zannkukai](https://github.com/zannkukai))
- item: fix issue availability [\#2182](https://github.com/rero/rero-ils/pull/2182) ([zannkukai](https://github.com/zannkukai))
- document: display `adminMetadata` by default [\#2181](https://github.com/rero/rero-ils/pull/2181) ([zannkukai](https://github.com/zannkukai))
- document: add item `second\_call\_number` into ES [\#2179](https://github.com/rero/rero-ils/pull/2179) ([zannkukai](https://github.com/zannkukai))
- import: fix `subject\_imported` field [\#2178](https://github.com/rero/rero-ils/pull/2178) ([zannkukai](https://github.com/zannkukai))
- operation logs: improve `dump\_operation\_logs` CLI [\#2154](https://github.com/rero/rero-ils/pull/2154) ([rerowep](https://github.com/rerowep))
- document: fix `classification\_musicale\_instruments` [\#2146](https://github.com/rero/rero-ils/pull/2146) ([zannkukai](https://github.com/zannkukai))

## [v1.4.3](https://github.com/rero/rero-ils/tree/v1.4.3) (2021-07-15)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.2...v1.4.3)

**Merged pull requests:**

- users: improve user login error [\#2167](https://github.com/rero/rero-ils/pull/2167) ([rerowep](https://github.com/rerowep))
- notifications: fix request and recall [\#2164](https://github.com/rero/rero-ils/pull/2164) ([jma](https://github.com/jma))
- dependencies: update invenio-sip2 [\#2148](https://github.com/rero/rero-ils/pull/2148) ([lauren-d](https://github.com/lauren-d))

## [v1.4.2](https://github.com/rero/rero-ils/tree/v1.4.2) (2021-07-14)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.1...v1.4.2)

**Fixed bugs:**

- Field `bookFormat` not correctly displayed in the editor [\#2088](https://github.com/rero/rero-ils/issues/2088)
- It should not be possible to delete an item type with linked items [\#2159](https://github.com/rero/rero-ils/issues/2159)
- URL in e-mail sent to patrons with the wrong instance's URL [\#2151](https://github.com/rero/rero-ils/issues/2151)
- "To pick up until" in the notifications does not work [\#2140](https://github.com/rero/rero-ils/issues/2140)
- Notifications sent without object in the e-mail [\#2139](https://github.com/rero/rero-ils/issues/2139)

**Closed issues:**

- "Your Libray" instead of "Your library" [\#2149](https://github.com/rero/rero-ils/issues/2149)

**Merged pull requests:**

- patrons: display user PID in error message [\#2153](https://github.com/rero/rero-ils/pull/2153) ([rerowep](https://github.com/rerowep))
- release: v1.4.2 [\#2171](https://github.com/rero/rero-ils/pull/2171) ([iGormilhit](https://github.com/iGormilhit))
- cli: fix create_or_update when pid is reserved [\#2163](https://github.com/rero/rero-ils/pull/2163) ([BadrAly](https://github.com/BadrAly))
- item types: deny deletion with temporary item type [\#2161](https://github.com/rero/rero-ils/pull/2161) ([Garfield-fr](https://github.com/Garfield-fr))
- notification: fix availability date [\#2158](https://github.com/rero/rero-ils/pull/2158) ([zannkukai](https://github.com/zannkukai))
- circulation: improve request to validate list [\#2157](https://github.com/rero/rero-ils/pull/2157) ([Garfield-fr](https://github.com/Garfield-fr))
- notifications: fix email subject [\#2156](https://github.com/rero/rero-ils/pull/2156) ([zannkukai](https://github.com/zannkukai))
- translation: fix "Your Libray" [\#2155](https://github.com/rero/rero-ils/pull/2155) ([zannkukai](https://github.com/zannkukai))

## [v1.4.1](https://github.com/rero/rero-ils/tree/v1.4.1) (2021-07-09)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.4.0...v1.4.1)

## [v1.4.0](https://github.com/rero/rero-ils/tree/v1.4.0) (2021-07-07)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.3.1...v1.4.0)

**Implemented enhancements:**

- ILL requests appear in the patron account even if they are closed or refused [\#2076](https://github.com/rero/rero-ils/issues/2076)
- Help: add a link to home page \(or ideally a table of content\) [\#1578](https://github.com/rero/rero-ils/issues/1578)
- Field `item.temporary\_location` is displayed in the public and professional interfaces [\#2038](https://github.com/rero/rero-ils/issues/2038)
- Display the queue position/number of requests \(prof. view/requests screen\) [\#2034](https://github.com/rero/rero-ils/issues/2034)
- ISBN are indexed in "keyword" mode but should be tokenised [\#2017](https://github.com/rero/rero-ils/issues/2017)
- documents: improve display of uniform resource locator [\#2071](https://github.com/rero/rero-ils/pull/2071) ([Garfield-fr](https://github.com/Garfield-fr))

**Fixed bugs:**

- Only one default circulation policy by organisation should be possible [\#2079](https://github.com/rero/rero-ils/issues/2079)
- The document field `relatedTo` is repeated three times in the list of field to be added, in the editor [\#2061](https://github.com/rero/rero-ils/issues/2061)
- Sub-field "Assigning agency" has the wrong title [\#2053](https://github.com/rero/rero-ils/issues/2053)
- Github actions test stops with an error related to test_document_boosting [\#1603](https://github.com/rero/rero-ils/issues/1603)
- Default filter by logged in organisation in document search does not work anymore [\#2130](https://github.com/rero/rero-ils/issues/2130)
- v1.4.0 RC bug list [\#2118](https://github.com/rero/rero-ils/issues/2118)
- No circulation transaction is anonymized [\#2055](https://github.com/rero/rero-ils/issues/2055)
- Issues on v1.3.0rc [\#2035](https://github.com/rero/rero-ils/issues/2035)
- The limit by overdue items is activated while the loans are not yet overdue [\#2014](https://github.com/rero/rero-ils/issues/2014)
- Circulation error for item migrated from Virtua [\#1983](https://github.com/rero/rero-ils/issues/1983)
- Item does not get the correct status after migrating Virtua loans [\#1974](https://github.com/rero/rero-ils/issues/1974)
- Missing activity data in the user DB [\#1961](https://github.com/rero/rero-ils/issues/1961)
- Problems on ilspilot, v1.2.0 [\#1959](https://github.com/rero/rero-ils/issues/1959)
- The "City" facet of the patron search relies on the wrong field [\#1949](https://github.com/rero/rero-ils/issues/1949)
- An item linked to a exhibition / course / collection is not displayed in the document detailed view [\#1942](https://github.com/rero/rero-ils/issues/1942)
- Adapt template fixtures to complete JSON schema [\#1905](https://github.com/rero/rero-ils/issues/1905)
- Unable to create circulation policies with different loan period for 2 different libraries [\#1859](https://github.com/rero/rero-ils/issues/1859)
- Interface does not display the right language [\#1391](https://github.com/rero/rero-ils/issues/1391)
- monitoring: fix ES duplicate display [\#2081](https://github.com/rero/rero-ils/pull/2081) ([rerowep](https://github.com/rerowep))
- public search: fix loading assets [\#2066](https://github.com/rero/rero-ils/pull/2066) ([Garfield-fr](https://github.com/Garfield-fr))
- circulation: fix `can\_extend` check method [\#2040](https://github.com/rero/rero-ils/pull/2040) ([zannkukai](https://github.com/zannkukai))

**Closed issues:**

- Prevent browser's suggestions when adding a new editor field [\#2037](https://github.com/rero/rero-ils/issues/2037)
- Only the first local field of each is imported from Virtua [\#1995](https://github.com/rero/rero-ils/issues/1995)
- Document encoding level should be required [\#1919](https://github.com/rero/rero-ils/issues/1919)

**Merged pull requests:**

- documents: adds missing item in book format [\#2115](https://github.com/rero/rero-ils/pull/2115) ([rerowep](https://github.com/rerowep))
- Implement stats for pricing [\#2112](https://github.com/rero/rero-ils/pull/2112) ([jma](https://github.com/jma))
- notifications: fix German availability template [\#2083](https://github.com/rero/rero-ils/pull/2083) ([rerowep](https://github.com/rerowep))
- circulation: allow only one default policy [\#2082](https://github.com/rero/rero-ils/pull/2082) ([zannkukai](https://github.com/zannkukai))
- tests: fix library `is\_open` unit test [\#2074](https://github.com/rero/rero-ils/pull/2074) ([zannkukai](https://github.com/zannkukai))
- cli: delete unused function [\#1976](https://github.com/rero/rero-ils/pull/1976) ([rerowep](https://github.com/rerowep))
- release: v1.4.1 [\#2137](https://github.com/rero/rero-ils/pull/2137) ([iGormilhit](https://github.com/iGormilhit))
- homepage: adaptation of the wallis homepage [\#2131](https://github.com/rero/rero-ils/pull/2131) ([Garfield-fr](https://github.com/Garfield-fr))
- users: fix CLI for user creation [\#2129](https://github.com/rero/rero-ils/pull/2129) ([rerowep](https://github.com/rerowep))
- release: v1.4.0 [\#2128](https://github.com/rero/rero-ils/pull/2128) ([iGormilhit](https://github.com/iGormilhit))
- translations: complete the v1.4.0 translations [\#2127](https://github.com/rero/rero-ils/pull/2127) ([iGormilhit](https://github.com/iGormilhit))
- operation logs: translate trigger actions [\#2125](https://github.com/rero/rero-ils/pull/2125) ([Garfield-fr](https://github.com/Garfield-fr))
- users: allow to save an user without email [\#2124](https://github.com/rero/rero-ils/pull/2124) ([zannkukai](https://github.com/zannkukai))
- documents: set `adminMetadata` as required field. [\#2120](https://github.com/rero/rero-ils/pull/2120) ([zannkukai](https://github.com/zannkukai))
- theme: fix missing ILL request menu [\#2119](https://github.com/rero/rero-ils/pull/2119) ([iGormilhit](https://github.com/iGormilhit))
- documents: improve BNF import [\#2117](https://github.com/rero/rero-ils/pull/2117) ([rerowep](https://github.com/rerowep))
- circulation: fix method for "is loan overdue" check [\#2114](https://github.com/rero/rero-ils/pull/2114) ([zannkukai](https://github.com/zannkukai))
- tests: fix unit test about loan overdue [\#2111](https://github.com/rero/rero-ils/pull/2111) ([zannkukai](https://github.com/zannkukai))
- items: add temporary location name by serializer [\#2105](https://github.com/rero/rero-ils/pull/2105) ([Garfield-fr](https://github.com/Garfield-fr))
- templates: remove `data` field from ES mapping [\#2100](https://github.com/rero/rero-ils/pull/2100) ([zannkukai](https://github.com/zannkukai))
- documentation: fix gh-actions labeler [\#2097](https://github.com/rero/rero-ils/pull/2097) ([iGormilhit](https://github.com/iGormilhit))
- documents: remove a trailing dot in a title key [\#2093](https://github.com/rero/rero-ils/pull/2093) ([iGormilhit](https://github.com/iGormilhit))
- security: update dependencies [\#2091](https://github.com/rero/rero-ils/pull/2091) ([rerowep](https://github.com/rerowep))
- dojson: correct bookFormat transformation [\#2090](https://github.com/rero/rero-ils/pull/2090) ([rerowep](https://github.com/rerowep))
- patrons: allow to update user and patron records [\#2086](https://github.com/rero/rero-ils/pull/2086) ([BadrAly](https://github.com/BadrAly))
- document: fix multiple relatedTo [\#2085](https://github.com/rero/rero-ils/pull/2085) ([rerowep](https://github.com/rerowep))
- documents: reinforce availability robustness [\#2084](https://github.com/rero/rero-ils/pull/2084) ([rerowep](https://github.com/rerowep))
- fixtures: allow only one circulation policy [\#2078](https://github.com/rero/rero-ils/pull/2078) ([Garfield-fr](https://github.com/Garfield-fr))
- patrons: add email field on authenticate service [\#2077](https://github.com/rero/rero-ils/pull/2077) ([Garfield-fr](https://github.com/Garfield-fr))
- circulation: add rank position information [\#2073](https://github.com/rero/rero-ils/pull/2073) ([zannkukai](https://github.com/zannkukai))
- homepage: implement organisation view [\#2070](https://github.com/rero/rero-ils/pull/2070) ([Garfield-fr](https://github.com/Garfield-fr))
- sip2: improve command line utilities [\#2069](https://github.com/rero/rero-ils/pull/2069) ([lauren-d](https://github.com/lauren-d))
- documentation: extend the gh-action labeler rules [\#2064](https://github.com/rero/rero-ils/pull/2064) ([iGormilhit](https://github.com/iGormilhit))
- search: add isbn text search [\#2057](https://github.com/rero/rero-ils/pull/2057) ([rerowep](https://github.com/rerowep))
- sru: fix xml format and type [\#2054](https://github.com/rero/rero-ils/pull/2054) ([rerowep](https://github.com/rerowep))
- stats: compute stats for pricing [\#2052](https://github.com/rero/rero-ils/pull/2052) ([jma](https://github.com/jma))
- global: use JsonWriter [\#2047](https://github.com/rero/rero-ils/pull/2047) ([rerowep](https://github.com/rerowep))
- core: fix the wrong way to update a record [\#2046](https://github.com/rero/rero-ils/pull/2046) ([jma](https://github.com/jma))
- patrons: tests multiple librarian roles [\#2030](https://github.com/rero/rero-ils/pull/2030) ([rerowep](https://github.com/rerowep))
- items: fix status according to migrated loans [\#2016](https://github.com/rero/rero-ils/pull/2016) ([BadrAly](https://github.com/BadrAly))

## [v1.3.1](https://github.com/rero/rero-ils/tree/v1.3.1) (2021-06-17)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.3.0...v1.3.1)

## [v1.3.0](https://github.com/rero/rero-ils/tree/v1.3.0) (2021-06-16)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.2.0...v1.3.0)

**Implemented enhancements:**

- Late issues: possibility to access directly the holdings [\#1808](https://github.com/rero/rero-ils/issues/1808)
- Add the target library in the checkin note "the item is in transit" [\#1798](https://github.com/rero/rero-ils/issues/1798)
- Allow to add an identifier to an author in a document [\#1793](https://github.com/rero/rero-ils/issues/1793)
- The request date should be displayed in the patron account of the professional interface [\#1778](https://github.com/rero/rero-ils/issues/1778)
- Autocomplete doesn't work if your search contains diactrictics [\#1042](https://github.com/rero/rero-ils/issues/1042)
- `ils.rero.ch` is renamed into `bib.rero.ch` [\#1896](https://github.com/rero/rero-ils/issues/1896)
- Toggle in each brief view to enable the standard query instead of the simple query [\#1824](https://github.com/rero/rero-ils/issues/1824)
- In a holdings, only active predictions should generate expected and late issues. [\#1807](https://github.com/rero/rero-ils/issues/1807)
- Find a better operation log implementation [\#1725](https://github.com/rero/rero-ils/issues/1725)
- Improve CSV export perfomance \(inventory list\) [\#1456](https://github.com/rero/rero-ils/issues/1456)
- Make the field `title.type` required for value "bf:Title" [\#1361](https://github.com/rero/rero-ils/issues/1361)
- circulation: enhance notifications in order to group emails sent to patrons [\#1236](https://github.com/rero/rero-ils/issues/1236)
- notifications: group notifications for each patron [\#1845](https://github.com/rero/rero-ils/pull/1845) ([rerowep](https://github.com/rerowep))
- items: improve response time for csv export [\#1842](https://github.com/rero/rero-ils/pull/1842) ([lauren-d](https://github.com/lauren-d))

**Fixed bugs:**

- No more warning on checkout page for a blocked patron [\#1964](https://github.com/rero/rero-ils/issues/1964)
- Impossible to save a document when created with a template [\#1926](https://github.com/rero/rero-ils/issues/1926)
- Template does not store the values of field `contentMediaCarrier` [\#1907](https://github.com/rero/rero-ils/issues/1907)
- Logged user without the patron role should not be able to edit the ILL request form [\#1895](https://github.com/rero/rero-ils/issues/1895)
- Identifier's qualifier, status and note should be displayed in professional interface [\#1846](https://github.com/rero/rero-ils/issues/1846)
- "Role" is not translated in the patron brief view. [\#1821](https://github.com/rero/rero-ils/issues/1821)
- Two confirmation messages when deleting the last item of a document [\#1817](https://github.com/rero/rero-ils/issues/1817)
- Toast message "dispute saved" is not completely translated [\#1814](https://github.com/rero/rero-ils/issues/1814)
- "Catalog" in the main menu is not translated [\#1812](https://github.com/rero/rero-ils/issues/1812)
- ILL requests: scope is always set to 'copy' [\#1671](https://github.com/rero/rero-ils/issues/1671)
- Translate the organisation detailed view of the professional interface [\#2036](https://github.com/rero/rero-ils/issues/2036)
- When editing an item of a document with lots of holdings and items, ES takes to much time [\#1943](https://github.com/rero/rero-ils/issues/1943)
- Toast message of circulation interface are not translated [\#1820](https://github.com/rero/rero-ils/issues/1820)
- Can't index an item template when field `item.type` exists [\#1776](https://github.com/rero/rero-ils/issues/1776)
- Notifications and fees don't respect the circulation policy settings [\#1741](https://github.com/rero/rero-ils/issues/1741)
- Missing Online access for bibliographic records with "Uniform Resource Locator" [\#1722](https://github.com/rero/rero-ils/issues/1722)
- Some expected issues don't get the "late" status [\#1674](https://github.com/rero/rero-ils/issues/1674)
- Receive an issue: confusion between the status date and the date of receipt [\#1654](https://github.com/rero/rero-ils/issues/1654)
- template: allow to user `type` field into templates [\#1913](https://github.com/rero/rero-ils/pull/1913) ([zannkukai](https://github.com/zannkukai))
- patrons: correct city facet mapping [\#1990](https://github.com/rero/rero-ils/pull/1990) ([zannkukai](https://github.com/zannkukai))
- collections: fix item brief view. [\#1978](https://github.com/rero/rero-ils/pull/1978) ([zannkukai](https://github.com/zannkukai))
- resources: improve organisation ref link validation [\#1973](https://github.com/rero/rero-ils/pull/1973) ([BadrAly](https://github.com/BadrAly))
- circulation: fix fees calculation [\#1955](https://github.com/rero/rero-ils/pull/1955) ([zannkukai](https://github.com/zannkukai))
- serials: fix issue.status_date field update [\#1911](https://github.com/rero/rero-ils/pull/1911) ([zannkukai](https://github.com/zannkukai))
- circulation: restrict ILL request form to patron [\#1910](https://github.com/rero/rero-ils/pull/1910) ([zannkukai](https://github.com/zannkukai))

**Closed issues:**

- `encodingLevel` should be required in the document [\#1909](https://github.com/rero/rero-ils/issues/1909)
- ebooks: subjects are not unique [\#1731](https://github.com/rero/rero-ils/issues/1731)
- Label of the request list on item detailed view should be improved [\#1599](https://github.com/rero/rero-ils/issues/1599)
- Item with barcode 1002157781 is imported in the wrong location [\#2019](https://github.com/rero/rero-ils/issues/2019)
- The `price` is not correctly imported for items. [\#2007](https://github.com/rero/rero-ils/issues/2007)
- All fields from the bibliographic record to be imported in the item are missing [\#1997](https://github.com/rero/rero-ils/issues/1997)
- Intern note on document \(field 019\) is not correctly imported when MARC field is repeated [\#1996](https://github.com/rero/rero-ils/issues/1996)
- Country for users seems to be always set on Switzerland [\#1994](https://github.com/rero/rero-ils/issues/1994)
- User with a short last or first name are wrongly imported [\#1993](https://github.com/rero/rero-ils/issues/1993)
- 2 holdings created in RERO ILS instead of 1 present in Virtua [\#1989](https://github.com/rero/rero-ils/issues/1989)
- Some document records not imported from Virtua [\#1988](https://github.com/rero/rero-ils/issues/1988)
- The MARC field 555 is not considered in the import from Virtua [\#1987](https://github.com/rero/rero-ils/issues/1987)
- Local field for holdings \(incl. prediction\) not well formated [\#1985](https://github.com/rero/rero-ils/issues/1985)
- Items from 6 libraries affiliated to wrong libraries [\#1979](https://github.com/rero/rero-ils/issues/1979)
- The system doesn't use the today's date to compute overdue fees [\#1954](https://github.com/rero/rero-ils/issues/1954)
- The import of document field `issuance` is sometimes wrong [\#1951](https://github.com/rero/rero-ils/issues/1951)
- Wrong mapping for user secondary address and phone [\#1950](https://github.com/rero/rero-ils/issues/1950)
- `otherPhysicalFormat` should have as title "Also issued as" [\#1929](https://github.com/rero/rero-ils/issues/1929)
- Keep the ID of RERO authorities when IdRef or RERO-RAMEAU does not exist [\#1886](https://github.com/rero/rero-ils/issues/1886)
- Fields with links to authorities are adapted to be able to store identifiers [\#1885](https://github.com/rero/rero-ils/issues/1885)
- Harvested e-books should be marked as available [\#1872](https://github.com/rero/rero-ils/issues/1872)
- Title of the host document not indexed in the child document [\#1788](https://github.com/rero/rero-ils/issues/1788)
- Edit document fields `titlesProper`, `translatedFrom`, `abstracts` \(are newly implemented\) [\#1620](https://github.com/rero/rero-ils/issues/1620)
- Provision activity has no country for articles [\#1617](https://github.com/rero/rero-ils/issues/1617)

**Merged pull requests:**

- acquisitions: adds an account serializer [\#2028](https://github.com/rero/rero-ils/pull/2028) ([zannkukai](https://github.com/zannkukai))
- search: increase API limit [\#2010](https://github.com/rero/rero-ils/pull/2010) ([rerowep](https://github.com/rerowep))
- tests: fix external tests [\#1998](https://github.com/rero/rero-ils/pull/1998) ([rerowep](https://github.com/rerowep))
- translations: fix minor issues [\#1986](https://github.com/rero/rero-ils/pull/1986) ([rerowep](https://github.com/rerowep))
- Implements SRU [\#1962](https://github.com/rero/rero-ils/pull/1962) ([rerowep](https://github.com/rerowep))
- permissions: improve generation records permissions [\#1956](https://github.com/rero/rero-ils/pull/1956) ([lauren-d](https://github.com/lauren-d))
- acquisitions: create new extension [\#1948](https://github.com/rero/rero-ils/pull/1948) ([lauren-d](https://github.com/lauren-d))
- utils: add JSON writer [\#1941](https://github.com/rero/rero-ils/pull/1941) ([rerowep](https://github.com/rerowep))
- cli: fix wait_empty_tasks [\#1938](https://github.com/rero/rero-ils/pull/1938) ([rerowep](https://github.com/rerowep))
- merging 1.3.0 to dev [\#1903](https://github.com/rero/rero-ils/pull/1903) ([zannkukai](https://github.com/zannkukai))
- release v1.3.1 [\#2045](https://github.com/rero/rero-ils/pull/2045) ([iGormilhit](https://github.com/iGormilhit))
- release: v1.3.0 [\#2041](https://github.com/rero/rero-ils/pull/2041) ([iGormilhit](https://github.com/iGormilhit))
- sip2: implements selfcheck renewal [\#2039](https://github.com/rero/rero-ils/pull/2039) ([lauren-d](https://github.com/lauren-d))
- orders: remove the total amount from the DB [\#2032](https://github.com/rero/rero-ils/pull/2032) ([jma](https://github.com/jma))
- documents: complete the data conversion [\#2031](https://github.com/rero/rero-ils/pull/2031) ([reropag](https://github.com/reropag))
- sip2: use item barcode instead item pid [\#2029](https://github.com/rero/rero-ils/pull/2029) ([lauren-d](https://github.com/lauren-d))
- document: make document `mainTitle` unique [\#2024](https://github.com/rero/rero-ils/pull/2024) ([zannkukai](https://github.com/zannkukai))
- translations: translate v1.3.0 [\#2023](https://github.com/rero/rero-ils/pull/2023) ([iGormilhit](https://github.com/iGormilhit))
- authentication: implement OAuth server [\#2022](https://github.com/rero/rero-ils/pull/2022) ([sebdeleze](https://github.com/sebdeleze))
- Implement history loan logs [\#2018](https://github.com/rero/rero-ils/pull/2018) ([jma](https://github.com/jma))
- circulation: masked item are not available [\#2015](https://github.com/rero/rero-ils/pull/2015) ([zannkukai](https://github.com/zannkukai))
- holdings: add item counts [\#2012](https://github.com/rero/rero-ils/pull/2012) ([jma](https://github.com/jma))
- patrons: allow external service to authenticate users [\#2006](https://github.com/rero/rero-ils/pull/2006) ([Garfield-fr](https://github.com/Garfield-fr))
- tests: script to test a lot of update [\#2003](https://github.com/rero/rero-ils/pull/2003) ([sebdeleze](https://github.com/sebdeleze))
- items: add new temporary_location field [\#2002](https://github.com/rero/rero-ils/pull/2002) ([BadrAly](https://github.com/BadrAly))
- user profiles: translate username description [\#2001](https://github.com/rero/rero-ils/pull/2001) ([iGormilhit](https://github.com/iGormilhit))
- resources: speed up the indexing [\#1999](https://github.com/rero/rero-ils/pull/1999) ([jma](https://github.com/jma))
- documents: fix `encodingLevel` admin metadata [\#1991](https://github.com/rero/rero-ils/pull/1991) ([zannkukai](https://github.com/zannkukai))
- patron type: add `code` field [\#1980](https://github.com/rero/rero-ils/pull/1980) ([sebdeleze](https://github.com/sebdeleze))
- data: set local_fields field minLength to 1 char [\#1972](https://github.com/rero/rero-ils/pull/1972) ([BadrAly](https://github.com/BadrAly))
- documentation: extend the gh-actions labeler rules [\#1969](https://github.com/rero/rero-ils/pull/1969) ([iGormilhit](https://github.com/iGormilhit))
- wiki: improve flask-wiki integration [\#1968](https://github.com/rero/rero-ils/pull/1968) ([iGormilhit](https://github.com/iGormilhit))
- translations: fix minor issues [\#1963](https://github.com/rero/rero-ils/pull/1963) ([rerowep](https://github.com/rerowep))
- fixtures: adapt templates to the complete document schema [\#1960](https://github.com/rero/rero-ils/pull/1960) ([rerowep](https://github.com/rerowep))
- api: fix delete in api and dojson issuance [\#1940](https://github.com/rero/rero-ils/pull/1940) ([rerowep](https://github.com/rerowep))
- Remove legacy documents fields [\#1935](https://github.com/rero/rero-ils/pull/1935) ([rerowep](https://github.com/rerowep))
- update gh labeler [\#1934](https://github.com/rero/rero-ils/pull/1934) ([iGormilhit](https://github.com/iGormilhit))
- documents: fix elasticsearch mapping [\#1933](https://github.com/rero/rero-ils/pull/1933) ([lauren-d](https://github.com/lauren-d))
- documents: update the publication statement text [\#1931](https://github.com/rero/rero-ils/pull/1931) ([rerowep](https://github.com/rerowep))
- tests: remove manifest fix [\#1930](https://github.com/rero/rero-ils/pull/1930) ([rerowep](https://github.com/rerowep))
- tests: copy manifest.json to fix tests [\#1927](https://github.com/rero/rero-ils/pull/1927) ([rerowep](https://github.com/rerowep))
- search: add missing mappings [\#1925](https://github.com/rero/rero-ils/pull/1925) ([rerowep](https://github.com/rerowep))
- tests: constrain the Flask version to fix tests [\#1923](https://github.com/rero/rero-ils/pull/1923) ([iGormilhit](https://github.com/iGormilhit))
- documents: store source of authority identifiers [\#1917](https://github.com/rero/rero-ils/pull/1917) ([rerowep](https://github.com/rerowep))
- notifications: adds library notifications [\#1914](https://github.com/rero/rero-ils/pull/1914) ([Garfield-fr](https://github.com/Garfield-fr))
- resources: improve indexing performance & ES mapping [\#1912](https://github.com/rero/rero-ils/pull/1912) ([zannkukai](https://github.com/zannkukai))
- gh actions: add the labeler workflow [\#1904](https://github.com/rero/rero-ils/pull/1904) ([iGormilhit](https://github.com/iGormilhit))
- Translations update from Weblate [\#1897](https://github.com/rero/rero-ils/pull/1897) ([weblate](https://github.com/weblate))
- readme: add translation info and update copyright [\#1891](https://github.com/rero/rero-ils/pull/1891) ([mmo](https://github.com/mmo))
- cli: fix several things [\#1881](https://github.com/rero/rero-ils/pull/1881) ([rerowep](https://github.com/rerowep))
- documents: improve online access information [\#1844](https://github.com/rero/rero-ils/pull/1844) ([Garfield-fr](https://github.com/Garfield-fr))
- search: improve control of the simple parameter [\#1843](https://github.com/rero/rero-ils/pull/1843) ([Garfield-fr](https://github.com/Garfield-fr))
- metadata: import, export, create csv data files [\#1710](https://github.com/rero/rero-ils/pull/1710) ([rerowep](https://github.com/rerowep))

## [v1.2.0](https://github.com/rero/rero-ils/tree/v1.2.0) (2021-05-06)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.1.0...v1.2.0)

**Implemented enhancements:**

- Singular/plural should be taken into consideration for some nouns [\#1805](https://github.com/rero/rero-ils/issues/1805)
- Serial issue: add "expected" in the item status [\#1796](https://github.com/rero/rero-ils/issues/1796)
- The acquisition accounts should be alphabetically sorted [\#1781](https://github.com/rero/rero-ils/issues/1781)
- Confirmation before submitting an ILL request [\#1771](https://github.com/rero/rero-ils/issues/1771)
- Check for duplicated identifier \(ISBN/ISSN\) in the document editor [\#1664](https://github.com/rero/rero-ils/issues/1664)
- Collection title and description should be indexed in the document index [\#1583](https://github.com/rero/rero-ils/issues/1583)
- A librarian shouldn't be able to resolve fees of item not belonging to the login location [\#1533](https://github.com/rero/rero-ils/issues/1533)
- A user has an account in multiple organisations. [\#1460](https://github.com/rero/rero-ils/issues/1460)
- documents: improve search result boosting [\#1863](https://github.com/rero/rero-ils/pull/1863) ([rerowep](https://github.com/rerowep))
- users: validate records through a CLI [\#1878](https://github.com/rero/rero-ils/pull/1878) ([rerowep](https://github.com/rerowep))

**Fixed bugs:**

- It is impossible to create a circulation policy with overdue fees [\#1848](https://github.com/rero/rero-ils/issues/1848)
- User with patron and librarian roles can't view request info in item detail view [\#1839](https://github.com/rero/rero-ils/issues/1839)
- Delete a vendor is possible even if holdings are linked to it [\#1822](https://github.com/rero/rero-ils/issues/1822)
- The identifier qualification / qualifier is not imported from MARC [\#1799](https://github.com/rero/rero-ils/issues/1799)
- Fees: transaction history not sorted by date/time [\#1766](https://github.com/rero/rero-ils/issues/1766)
- Local fields shouldn't be displayed in the 'import from the web' document view [\#1564](https://github.com/rero/rero-ils/issues/1564)
- Bug list for the v1.2.0 RC [\#1873](https://github.com/rero/rero-ils/issues/1873)
- Position in the request waiting queue is not displayed anymore to the patron [\#1851](https://github.com/rero/rero-ils/issues/1851)
- "My Account" menu doesn't appear for user with role librarian [\#1837](https://github.com/rero/rero-ils/issues/1837)
- Keep history settings enabled but not taken into account [\#1804](https://github.com/rero/rero-ils/issues/1804)
- Some Virtua vendors are missing in RERO ILS [\#1791](https://github.com/rero/rero-ils/issues/1791)
- Sort by due date not applied by default in the circulation interface [\#1703](https://github.com/rero/rero-ils/issues/1703)
- In the pro and public patron account, loans are marked as overdue too late. [\#1389](https://github.com/rero/rero-ils/issues/1389)
- add icon_docmaintype_children.svg [\#1831](https://github.com/rero/rero-ils/pull/1831) ([rerowep](https://github.com/rerowep))
- fix Exception [\#1826](https://github.com/rero/rero-ils/pull/1826) ([rerowep](https://github.com/rerowep))
- tests: fix `test\_documents\_import\_bnf\_ean` for pycodestyle [\#1809](https://github.com/rero/rero-ils/pull/1809) ([lauren-d](https://github.com/lauren-d))
- contributions: restore missing Jinja templates [\#1874](https://github.com/rero/rero-ils/pull/1874) ([jma](https://github.com/jma))
- documents: fix json schema for identifier [\#1862](https://github.com/rero/rero-ils/pull/1862) ([rerowep](https://github.com/rerowep))
- fees: fix creation of not overdue fee [\#1861](https://github.com/rero/rero-ils/pull/1861) ([zannkukai](https://github.com/zannkukai))
- search: fix circulation search factory [\#1840](https://github.com/rero/rero-ils/pull/1840) ([lauren-d](https://github.com/lauren-d))

**Closed issues:**

- Rename in the item field "Enumeration and chronology" into "Unit" [\#1830](https://github.com/rero/rero-ils/issues/1830)
- Description of field `checkout\_duration` is not correct in the circulation policy editor [\#1813](https://github.com/rero/rero-ils/issues/1813)
- The patron `local\_code` should be repetitive [\#1806](https://github.com/rero/rero-ils/issues/1806)
- Document model : add usageAndAccessPolicy [\#1757](https://github.com/rero/rero-ils/issues/1757)
- In the brief view, the word "Organisation" is changed in the tab and in the facet. [\#1728](https://github.com/rero/rero-ils/issues/1728)
- "Collection" is renamed into "exhibition/course" [\#1672](https://github.com/rero/rero-ils/issues/1672)
- The availability of a holdings of type "serial" with no items should not be "no items received" [\#1586](https://github.com/rero/rero-ils/issues/1586)
- Collection identifier should be optional [\#1584](https://github.com/rero/rero-ils/issues/1584)
- Prevent the enter key to submit the form in some fields that may be filled though a scanning device [\#1421](https://github.com/rero/rero-ils/issues/1421)

**Merged pull requests:**

- Us 2034 multiple patron [\#1858](https://github.com/rero/rero-ils/pull/1858) ([jma](https://github.com/jma))
- documents: improve editor [\#1832](https://github.com/rero/rero-ils/pull/1832) ([Garfield-fr](https://github.com/Garfield-fr))
- security: update dependencies [\#1823](https://github.com/rero/rero-ils/pull/1823) ([jma](https://github.com/jma))
- collections: rename into "Exhibition/course" [\#1815](https://github.com/rero/rero-ils/pull/1815) ([Garfield-fr](https://github.com/Garfield-fr))
- US2014 SIP2 implementation at RERO [\#1810](https://github.com/rero/rero-ils/pull/1810) ([lauren-d](https://github.com/lauren-d))
- circulation category: negative availability [\#1803](https://github.com/rero/rero-ils/pull/1803) ([zannkukai](https://github.com/zannkukai))
- records: fix bug when reading the input file of pids [\#1785](https://github.com/rero/rero-ils/pull/1785) ([BadrAly](https://github.com/BadrAly))
- transaction: add library for patron transactions [\#1773](https://github.com/rero/rero-ils/pull/1773) ([jma](https://github.com/jma))
- editor: prevent the enter key to submit the form [\#1772](https://github.com/rero/rero-ils/pull/1772) ([jma](https://github.com/jma))
- test: fix `test\_item\_loans\_elements` unit test. [\#1768](https://github.com/rero/rero-ils/pull/1768) ([zannkukai](https://github.com/zannkukai))
- Document: index collection title and description. [\#1764](https://github.com/rero/rero-ils/pull/1764) ([zannkukai](https://github.com/zannkukai))
- tests: mocked BNF tests [\#1700](https://github.com/rero/rero-ils/pull/1700) ([rerowep](https://github.com/rerowep))
- documents: complete the JSON schema [\#1693](https://github.com/rero/rero-ils/pull/1693) ([rerowep](https://github.com/rerowep))
- release: v1.2.0 [\#1892](https://github.com/rero/rero-ils/pull/1892) ([iGormilhit](https://github.com/iGormilhit))
- translations: translate further v1.2.0 [\#1890](https://github.com/rero/rero-ils/pull/1890) ([iGormilhit](https://github.com/iGormilhit))
- selfcheck: fix checkin/checkout action [\#1889](https://github.com/rero/rero-ils/pull/1889) ([lauren-d](https://github.com/lauren-d))
- users: set local_code field minLength to 1 [\#1880](https://github.com/rero/rero-ils/pull/1880) ([BadrAly](https://github.com/BadrAly))
- translations: translate v1.2.0 [\#1870](https://github.com/rero/rero-ils/pull/1870) ([iGormilhit](https://github.com/iGormilhit))
- Translations update from Weblate [\#1849](https://github.com/rero/rero-ils/pull/1849) ([weblate](https://github.com/weblate))
- data: allow to update existing records [\#1841](https://github.com/rero/rero-ils/pull/1841) ([BadrAly](https://github.com/BadrAly))
- translations: fix the extraction process [\#1836](https://github.com/rero/rero-ils/pull/1836) ([iGormilhit](https://github.com/iGormilhit))
- documents: complete the data conversion [\#1835](https://github.com/rero/rero-ils/pull/1835) ([reropag](https://github.com/reropag))
- tests: restore pycodestyle check [\#1784](https://github.com/rero/rero-ils/pull/1784) ([rerowep](https://github.com/rerowep))

## [v1.1.0](https://github.com/rero/rero-ils/tree/v1.1.0) (2021-03-29)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.0.1...v1.1.0)

**Implemented enhancements:**

- The expected issues are difficult to read, the grey is to light. [\#1717](https://github.com/rero/rero-ils/issues/1717)
- Patron barcodes should be imported into the username field [\#1670](https://github.com/rero/rero-ils/issues/1670)
- Sort option for items within a holdings [\#1625](https://github.com/rero/rero-ils/issues/1625)
- Fields name and birth date should not be editable by a user/patron [\#1318](https://github.com/rero/rero-ils/issues/1318)
- libraries: closed date API [\#1730](https://github.com/rero/rero-ils/pull/1730) ([zannkukai](https://github.com/zannkukai))

**Fixed bugs:**

- E-books are not searchable in the organisation views of ilspilot [\#1780](https://github.com/rero/rero-ils/issues/1780)
- Migrated bibs should have the correct URL format [\#1737](https://github.com/rero/rero-ils/issues/1737)
- Loan end date is false [\#1735](https://github.com/rero/rero-ils/issues/1735)
- Search spinner in progress even after search is complete [\#1689](https://github.com/rero/rero-ils/issues/1689)
- The affiliation library disappears in some cases in the patron editor [\#1634](https://github.com/rero/rero-ils/issues/1634)
- Checkout at fixed date doesn't allow to choose the current date [\#1574](https://github.com/rero/rero-ils/issues/1574)
- No feedback is given to the user if the email is not confirmed [\#1490](https://github.com/rero/rero-ils/issues/1490)
- Wrong display of some fields on the circulation interface [\#1447](https://github.com/rero/rero-ils/issues/1447)
- Document main title is not displayed with all subtitles [\#1745](https://github.com/rero/rero-ils/issues/1745)
- Fixed date: closed date with repetition not taken into account [\#1734](https://github.com/rero/rero-ils/issues/1734)
- Request - item detail view: request section should be always displayed [\#1715](https://github.com/rero/rero-ils/issues/1715)
- ILL request detail view: error message if the librarian has also the role patron. [\#1709](https://github.com/rero/rero-ils/issues/1709)
- ILL request form: patron wrongly displayed [\#1708](https://github.com/rero/rero-ils/issues/1708)
- Add a second filter to the organisation facet filter has no effect [\#1684](https://github.com/rero/rero-ils/issues/1684)
- In the professional patron account, the counter of the "Pending" tab is not updated after a checkout [\#1579](https://github.com/rero/rero-ils/issues/1579)
- Impossible to save a circulation policy if only one toggle is enabled [\#1573](https://github.com/rero/rero-ils/issues/1573)
- Creating a patron with a username and an email corresponding to two different invenio user cause unpredictable errors [\#1467](https://github.com/rero/rero-ils/issues/1467)

**Closed issues:**

- Document model : add the type bf:Lccn to identifiers [\#1756](https://github.com/rero/rero-ils/issues/1756)
- Remove codes with a colon from the document JSON schema [\#1619](https://github.com/rero/rero-ils/issues/1619)
- Place should be required in document field "Provision activity" [\#1739](https://github.com/rero/rero-ils/issues/1739)
- Improve response time for circulation operations [\#1600](https://github.com/rero/rero-ils/issues/1600)
- circulation: block checkout/renew/request when patron expiration date is reached [\#1495](https://github.com/rero/rero-ils/issues/1495)
- Send notification "availability" some time after the item is checked in [\#913](https://github.com/rero/rero-ils/issues/913)

**Merged pull requests:**

- menu: display "my account" only for a patron [\#1792](https://github.com/rero/rero-ils/pull/1792) ([Garfield-fr](https://github.com/Garfield-fr))
- release: v1.1.0 [\#1787](https://github.com/rero/rero-ils/pull/1787) ([jma](https://github.com/jma))
- document: add 'bf:Lccn' as identifier type [\#1767](https://github.com/rero/rero-ils/pull/1767) ([zannkukai](https://github.com/zannkukai))
- document: place field required for provision activity [\#1762](https://github.com/rero/rero-ils/pull/1762) ([zannkukai](https://github.com/zannkukai))
- library: correct exception dates behavior. [\#1761](https://github.com/rero/rero-ils/pull/1761) ([zannkukai](https://github.com/zannkukai))
- test: fix break test. [\#1755](https://github.com/rero/rero-ils/pull/1755) ([zannkukai](https://github.com/zannkukai))
- Us cipo reminders fees [\#1753](https://github.com/rero/rero-ils/pull/1753) ([zannkukai](https://github.com/zannkukai))
- documents: fix coverart [\#1750](https://github.com/rero/rero-ils/pull/1750) ([rerowep](https://github.com/rerowep))
- security: update dependencies [\#1748](https://github.com/rero/rero-ils/pull/1748) ([BadrAly](https://github.com/BadrAly))
- US1889 patron edit personnal data [\#1742](https://github.com/rero/rero-ils/pull/1742) ([jma](https://github.com/jma))
- circulation: improve response time for circulation operations [\#1668](https://github.com/rero/rero-ils/pull/1668) ([rerowep](https://github.com/rerowep))
- US1906 complete item model [\#1777](https://github.com/rero/rero-ils/pull/1777) ([BadrAly](https://github.com/BadrAly))
- permissions: correct caching problems [\#1765](https://github.com/rero/rero-ils/pull/1765) ([zannkukai](https://github.com/zannkukai))
- document: resolve the processing of the title field [\#1760](https://github.com/rero/rero-ils/pull/1760) ([Garfield-fr](https://github.com/Garfield-fr))
- user profile: reorganize menu [\#1759](https://github.com/rero/rero-ils/pull/1759) ([Garfield-fr](https://github.com/Garfield-fr))
- circulation: block operations for expired patron [\#1743](https://github.com/rero/rero-ils/pull/1743) ([zannkukai](https://github.com/zannkukai))
- circulation: Fix in-house checkout [\#1736](https://github.com/rero/rero-ils/pull/1736) ([zannkukai](https://github.com/zannkukai))
- circulation: update invenio-circulation to v1.0.0a30 [\#1733](https://github.com/rero/rero-ils/pull/1733) ([BadrAly](https://github.com/BadrAly))
- holdings: allow optional fields for electronic holdings [\#1723](https://github.com/rero/rero-ils/pull/1723) ([lauren-d](https://github.com/lauren-d))
- patrons: update data for the new patron profile [\#1721](https://github.com/rero/rero-ils/pull/1721) ([Garfield-fr](https://github.com/Garfield-fr))
- ILL request: fix permissions [\#1714](https://github.com/rero/rero-ils/pull/1714) ([zannkukai](https://github.com/zannkukai))
- libraries: add notification settings in library definition [\#1691](https://github.com/rero/rero-ils/pull/1691) ([AoNoOokami](https://github.com/AoNoOokami))
- public ui: better document type facet [\#1680](https://github.com/rero/rero-ils/pull/1680) ([rerowep](https://github.com/rerowep))

## [v1.0.1](https://github.com/rero/rero-ils/tree/v1.0.1) (2021-03-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v1.0.0...v1.0.1)

**Implemented enhancements:**

- Add a validation for field `electronicLocator.url` [\#1426](https://github.com/rero/rero-ils/issues/1426)
- Display a hyper text link when adding a $ref link to another resource in the editor [\#1425](https://github.com/rero/rero-ils/issues/1425)
- Agent is difficult to understand in the provision activity of the document editor [\#1423](https://github.com/rero/rero-ils/issues/1423)
- Restrict pick-up in the location editor should be possible only if requests are enabled. [\#1366](https://github.com/rero/rero-ils/issues/1366)
- Display optional repetitive field only once [\#1604](https://github.com/rero/rero-ils/issues/1604)
- Add authority link to contributor suggestions in the document editor [\#1598](https://github.com/rero/rero-ils/issues/1598)
- Display `partOf` on the brief views [\#1596](https://github.com/rero/rero-ils/issues/1596)

**Fixed bugs:**

- A user get an internal servor error as he wants to save changes in his profile [\#1724](https://github.com/rero/rero-ils/issues/1724)
- Cannot add new fields to a duplicate bibliographic record [\#1601](https://github.com/rero/rero-ils/issues/1601)
- Document subtype "audio book" is missing. [\#1712](https://github.com/rero/rero-ils/issues/1712)
- serials: enumeration and chronology field is incorrect in the slow issue receive [\#1696](https://github.com/rero/rero-ils/issues/1696)
- items attached to holdings are not shown in the organisational public view [\#1688](https://github.com/rero/rero-ils/issues/1688)
- Missing string translation on holdings/items screen [\#1687](https://github.com/rero/rero-ils/issues/1687)
- Admin menu entries cannot be translated. [\#1627](https://github.com/rero/rero-ils/issues/1627)

**Closed issues:**

- An issue with status "deleted" is displayed in the public interface [\#1719](https://github.com/rero/rero-ils/issues/1719)
- Only received issues are displayed on the document detailed view of the public interface [\#1661](https://github.com/rero/rero-ils/issues/1661)
- Holdings of serial type should be displayed on document detailed view of all kind of document type \(public interface\) [\#1660](https://github.com/rero/rero-ils/issues/1660)
- Contributor autocomplete in document editor does not ignore diacritics [\#1462](https://github.com/rero/rero-ils/issues/1462)

**Merged pull requests:**

- release: v1.0.1 [\#1738](https://github.com/rero/rero-ils/pull/1738) ([iGormilhit](https://github.com/iGormilhit))
- documents: fix bug when generating the big and small items [\#1727](https://github.com/rero/rero-ils/pull/1727) ([BadrAly](https://github.com/BadrAly))
- items: fix holding update when receiving an issue [\#1713](https://github.com/rero/rero-ils/pull/1713) ([zannkukai](https://github.com/zannkukai))
- query: search filter on item [\#1699](https://github.com/rero/rero-ils/pull/1699) ([Garfield-fr](https://github.com/Garfield-fr))
- various: fix and improve several things [\#1698](https://github.com/rero/rero-ils/pull/1698) ([rerowep](https://github.com/rerowep))
- monitoring: configure ElasticSearch monitoring [\#1694](https://github.com/rero/rero-ils/pull/1694) ([rerowep](https://github.com/rerowep))
- tests: fix cypress tests [\#1685](https://github.com/rero/rero-ils/pull/1685) ([AoNoOokami](https://github.com/AoNoOokami))
- operation logs: migrate legacy operation logs [\#1677](https://github.com/rero/rero-ils/pull/1677) ([BadrAly](https://github.com/BadrAly))
- editor: adapt JSON schema form options [\#1647](https://github.com/rero/rero-ils/pull/1647) ([jma](https://github.com/jma))
- test: add cypress tests for document creation [\#1595](https://github.com/rero/rero-ils/pull/1595) ([AoNoOokami](https://github.com/AoNoOokami))

## [v1.0.0](https://github.com/rero/rero-ils/tree/v1.0.0) (2021-02-09)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.15.0...v1.0.0)

**Implemented enhancements:**

- Index both ISBN 10 and 13 format in the document index [\#1486](https://github.com/rero/rero-ils/issues/1486)
- Serial holdings should be allowed on any document types [\#1612](https://github.com/rero/rero-ils/issues/1612)
- "Label" should be renamed into "Unit" in the professional document detailed view [\#1577](https://github.com/rero/rero-ils/issues/1577)
- The "Login \(to see request options\)" button should be more visible on public document detailed view. [\#1473](https://github.com/rero/rero-ils/issues/1473)
- Performance issue when loading and displaying documents with many items in the public interface [\#1401](https://github.com/rero/rero-ils/issues/1401)
- Holdings should be grouped by libraries [\#1399](https://github.com/rero/rero-ils/issues/1399)
- Two result counts are not understandable by end users [\#1395](https://github.com/rero/rero-ils/issues/1395)
- The tab displayed when opening a detailed view seems to be random. [\#1394](https://github.com/rero/rero-ils/issues/1394)
- Reset password e-mails are too terse and untranslated [\#1387](https://github.com/rero/rero-ils/issues/1387)
- The issue call number should be generated according to the holdings call number. [\#1288](https://github.com/rero/rero-ils/issues/1288)
- Image thumbnails for documents should be displayed in pro interface [\#1188](https://github.com/rero/rero-ils/issues/1188)
- notification: improve password reset notifications [\#1589](https://github.com/rero/rero-ils/pull/1589) ([AoNoOokami](https://github.com/AoNoOokami))
- documents: group holdings by libraries [\#1541](https://github.com/rero/rero-ils/pull/1541) ([Garfield-fr](https://github.com/Garfield-fr))

**Fixed bugs:**

- 2nd-level values of hierarchical facets are not always sorted according to their parent value [\#1697](https://github.com/rero/rero-ils/issues/1697)
- The error message in the prediction preview is not for end users. [\#1290](https://github.com/rero/rero-ils/issues/1290)
- Button 'login \(to see request options\)' has a wrong URL [\#1639](https://github.com/rero/rero-ils/issues/1639)
- Help link on ilspilot refers to ils.test [\#1575](https://github.com/rero/rero-ils/issues/1575)
- Contribution aggregations are missing on the "import from the web" professional interface [\#1571](https://github.com/rero/rero-ils/issues/1571)
- Notification history not in chronological order in the circulation interface [\#1549](https://github.com/rero/rero-ils/issues/1549)
- The search of the public interface does not adapt its suggestions to the browser locale [\#1509](https://github.com/rero/rero-ils/issues/1509)
- Cannot save a prediction pattern for an existing holding [\#1471](https://github.com/rero/rero-ils/issues/1471)
- CHECKOUT_4 or CHECKOUT_5 does not work as expected. [\#1379](https://github.com/rero/rero-ils/issues/1379)
- In the pro patron account, the message for item in transit is not translated. [\#1376](https://github.com/rero/rero-ils/issues/1376)
- Unable to use dynamic date with a "+" character for the new acquisition URL creation [\#1237](https://github.com/rero/rero-ils/issues/1237)
- There is no information on the item when a checkin without action is performed [\#1168](https://github.com/rero/rero-ils/issues/1168)
- holdings: fix several bugs related to version 1.0.0 [\#1681](https://github.com/rero/rero-ils/pull/1681) ([BadrAly](https://github.com/BadrAly))
- public ui: fix standard coverart in detailed view [\#1678](https://github.com/rero/rero-ils/pull/1678) ([rerowep](https://github.com/rerowep))
- public ui: fix login button on holdings section [\#1663](https://github.com/rero/rero-ils/pull/1663) ([rerowep](https://github.com/rerowep))
- test: fix test in house [\#1644](https://github.com/rero/rero-ils/pull/1644) ([zannkukai](https://github.com/zannkukai))
- search: fix author facet of BnF import search view [\#1572](https://github.com/rero/rero-ils/pull/1572) ([rerowep](https://github.com/rerowep))

**Closed issues:**

- Remove unnecessary description in the loan JSON schema [\#1565](https://github.com/rero/rero-ils/issues/1565)
- Field `patterns` should be optional in the holdings [\#1539](https://github.com/rero/rero-ils/issues/1539)
- A library should have as many pickup locations as wanted [\#1341](https://github.com/rero/rero-ils/issues/1341)
- No notification generation for some loans [\#1308](https://github.com/rero/rero-ils/issues/1308)
- A barcode should not be required when editing an expected issue instead of receiving it. [\#1287](https://github.com/rero/rero-ils/issues/1287)

**Merged pull requests:**

- tests: fix cypress tests [\#1643](https://github.com/rero/rero-ils/pull/1643) ([AoNoOokami](https://github.com/AoNoOokami))
- monitoring: monitor redis and add monitoring user [\#1626](https://github.com/rero/rero-ils/pull/1626) ([rerowep](https://github.com/rerowep))
- ci: fix coveralls issue [\#1602](https://github.com/rero/rero-ils/pull/1602) ([BadrAly](https://github.com/BadrAly))
- search: adapt suggestions to the locale [\#1588](https://github.com/rero/rero-ils/pull/1588) ([Garfield-fr](https://github.com/Garfield-fr))
- merge branch v1.0.0 [\#1585](https://github.com/rero/rero-ils/pull/1585) ([AoNoOokami](https://github.com/AoNoOokami))
- holdings: remove extra enum from the completeness field [\#1665](https://github.com/rero/rero-ils/pull/1665) ([BadrAly](https://github.com/BadrAly))
- search: index ISBN 10 and 13 format [\#1658](https://github.com/rero/rero-ils/pull/1658) ([rerowep](https://github.com/rerowep))
- documents: fix form options label/value [\#1657](https://github.com/rero/rero-ils/pull/1657) ([iGormilhit](https://github.com/iGormilhit))
- editor: display EnumerationAndChronology item field [\#1652](https://github.com/rero/rero-ils/pull/1652) ([BadrAly](https://github.com/BadrAly))
- holdings: fix is_serial definition [\#1648](https://github.com/rero/rero-ils/pull/1648) ([BadrAly](https://github.com/BadrAly))
- document: document type [\#1638](https://github.com/rero/rero-ils/pull/1638) ([rerowep](https://github.com/rerowep))
- Complete the holdings record [\#1637](https://github.com/rero/rero-ils/pull/1637) ([BadrAly](https://github.com/BadrAly))
- Us1376 temporary item type [\#1633](https://github.com/rero/rero-ils/pull/1633) ([zannkukai](https://github.com/zannkukai))
- gh-actions: fix wrong label in stale workflow file [\#1613](https://github.com/rero/rero-ils/pull/1613) ([iGormilhit](https://github.com/iGormilhit))
- documents: improve holdings display performance [\#1611](https://github.com/rero/rero-ils/pull/1611) ([Garfield-fr](https://github.com/Garfield-fr))
- items: use temporary item_type for circulation [\#1609](https://github.com/rero/rero-ils/pull/1609) ([zannkukai](https://github.com/zannkukai))
- gh actions: fix wrong yaml format in stale worflow [\#1607](https://github.com/rero/rero-ils/pull/1607) ([iGormilhit](https://github.com/iGormilhit))
- gh actions: set the stale workflow [\#1605](https://github.com/rero/rero-ils/pull/1605) ([iGormilhit](https://github.com/iGormilhit))
- items: improve automatic barcode generation [\#1590](https://github.com/rero/rero-ils/pull/1590) ([zannkukai](https://github.com/zannkukai))
- search: improve ES template for configuration [\#1582](https://github.com/rero/rero-ils/pull/1582) ([rerowep](https://github.com/rerowep))
- dependencies: upgrade invenio to version 3.4 [\#1581](https://github.com/rero/rero-ils/pull/1581) ([rerowep](https://github.com/rerowep))
- documents: increase login button visibility [\#1556](https://github.com/rero/rero-ils/pull/1556) ([zannkukai](https://github.com/zannkukai))
- configuration: allow notifications sorting [\#1553](https://github.com/rero/rero-ils/pull/1553) ([zannkukai](https://github.com/zannkukai))
- patrons: fix document title in the fees tab [\#1548](https://github.com/rero/rero-ils/pull/1548) ([zannkukai](https://github.com/zannkukai))
- items: inherit holdings first call_number [\#1538](https://github.com/rero/rero-ils/pull/1538) ([BadrAly](https://github.com/BadrAly))

## [v0.15.0](https://github.com/rero/rero-ils/tree/v0.15.0) (2020-12-16)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.14.1...v0.15.0)

**Implemented enhancements:**

- document: unable to edit a document \(duplicated from an ebook\) [\#1542](https://github.com/rero/rero-ils/issues/1542)
- patron: use the subscription end date as the patron expiration date, if it exists [\#1524](https://github.com/rero/rero-ils/issues/1524)
- Notes on items should be displayed in professional document detailed view [\#1501](https://github.com/rero/rero-ils/issues/1501)
- Language menu in the public interface should not be in "Menu" [\#1466](https://github.com/rero/rero-ils/issues/1466)
- The `new acquisition` toggle should be disabled by default for issue items [\#1449](https://github.com/rero/rero-ils/issues/1449)
- Prediction pattern: add ability to use ordinal numbers [\#948](https://github.com/rero/rero-ils/issues/948)
- Set the focus in the forms. [\#542](https://github.com/rero/rero-ils/issues/542)
- Fields `startDate` and `endDate` in `provisionActivity` title and description should be improved [\#1424](https://github.com/rero/rero-ils/issues/1424)
- The manual blocking of a user should block also the renewals. [\#1383](https://github.com/rero/rero-ils/issues/1383)
- The user account should be made more visible, at least on public interface. [\#1332](https://github.com/rero/rero-ils/issues/1332)
- Labels of the circulation policy editor shoud be improved. [\#1305](https://github.com/rero/rero-ils/issues/1305)
- Put better labels for checkin/checkout pages [\#1280](https://github.com/rero/rero-ils/issues/1280)

**Fixed bugs:**

- Loading the professional interface with the role editor should display a permission error [\#1508](https://github.com/rero/rero-ils/issues/1508)
- Status facet is not working in the inventory list [\#1507](https://github.com/rero/rero-ils/issues/1507)
- Error message when checking out a 'no checkout' item should be useful to the librarian [\#1470](https://github.com/rero/rero-ils/issues/1470)
- The patron loan transaction history does not always display the item and the document title. [\#1369](https://github.com/rero/rero-ils/issues/1369)
- The link to patron profil in the notification is not correct [\#1353](https://github.com/rero/rero-ils/issues/1353)
- serial pattern preview type error [\#1351](https://github.com/rero/rero-ils/issues/1351)
- Save as a template does not always create a template [\#1331](https://github.com/rero/rero-ils/issues/1331)
- When a new self registered user access to a document detailed view, an internal server error is raised [\#1255](https://github.com/rero/rero-ils/issues/1255)
- Switching library to place a request for a patron, result in a none displayed requests [\#1150](https://github.com/rero/rero-ils/issues/1150)
- Unused RERO_ILS environment variables [\#546](https://github.com/rero/rero-ils/issues/546)
- holdings detailed view page is broken [\#1562](https://github.com/rero/rero-ils/issues/1562)
- User profile: sometimes the document field of the overdue item in the fees tab is empty. [\#1543](https://github.com/rero/rero-ils/issues/1543)
- jsonschema form is loaded two times in document editor [\#1531](https://github.com/rero/rero-ils/issues/1531)
- Counter is missing in the history tab [\#1515](https://github.com/rero/rero-ils/issues/1515)
- Changing the affiliation library of a librarian makes the editor spin for ever. [\#1510](https://github.com/rero/rero-ils/issues/1510)
- Series statement, color content, mode of issuance should be translated on professional interface [\#1488](https://github.com/rero/rero-ils/issues/1488)
- Fees history: the link of the item is wrong. [\#1487](https://github.com/rero/rero-ils/issues/1487)
- The counter of the tab 'to pickup' is not refreshed automatically [\#1482](https://github.com/rero/rero-ils/issues/1482)
- "Show more" button displayed wrongly and problematic counter [\#1400](https://github.com/rero/rero-ils/issues/1400)
- The application section of the circulation policy editor does not behave as expected. [\#1363](https://github.com/rero/rero-ils/issues/1363)
- A lot of document country codes have not been imported. [\#1328](https://github.com/rero/rero-ils/issues/1328)
- Logout from professional interface raises a 404 error [\#1322](https://github.com/rero/rero-ils/issues/1322)
- ILL request form is not translated [\#1320](https://github.com/rero/rero-ils/issues/1320)
- Toggle buttons are not translated. [\#1306](https://github.com/rero/rero-ils/issues/1306)
- Same "partOf" field generated twice [\#1242](https://github.com/rero/rero-ils/issues/1242)
- circulation: add control on circulation operation [\#1502](https://github.com/rero/rero-ils/pull/1502) ([zannkukai](https://github.com/zannkukai))

**Security fixes:**

- Static files on production delivers more file than expected ie. package-lock.json [\#713](https://github.com/rero/rero-ils/issues/713)

**Closed issues:**

- Do not expose currency codes to the translation worflow [\#1519](https://github.com/rero/rero-ils/issues/1519)
- Add a pager to the brief view of the import from BnF [\#1491](https://github.com/rero/rero-ils/issues/1491)
- Error : ExpressionChangedAfterItHasBeenCheckedError into console [\#1002](https://github.com/rero/rero-ils/issues/1002)
- Displayed page after creation/update of a ressource [\#376](https://github.com/rero/rero-ils/issues/376)
- In the patron account, the email should not depend on the communication channel. [\#1499](https://github.com/rero/rero-ils/issues/1499)
- Some circulation policy fields can have negative values or be zero. [\#1365](https://github.com/rero/rero-ils/issues/1365)
- The loans in transit to house are not displayed in the patron history. [\#1360](https://github.com/rero/rero-ils/issues/1360)

**Merged pull requests:**

- search: fix broken collection search page [\#1567](https://github.com/rero/rero-ils/pull/1567) ([jma](https://github.com/jma))
- build\(deps\): bump ini from 1.3.5 to 1.3.8 in /tests/e2e/cypress [\#1560](https://github.com/rero/rero-ils/pull/1560) ([dependabot[bot]](https://github.com/apps/dependabot))
- ci: fix github actions [\#1554](https://github.com/rero/rero-ils/pull/1554) ([rerowep](https://github.com/rerowep))
- document: identify deleted contribution records [\#1545](https://github.com/rero/rero-ils/pull/1545) ([rerowep](https://github.com/rerowep))
- circulation: fix transaction end_date. [\#1532](https://github.com/rero/rero-ils/pull/1532) ([zannkukai](https://github.com/zannkukai))
- permissions: fix error message for users [\#1520](https://github.com/rero/rero-ils/pull/1520) ([Garfield-fr](https://github.com/Garfield-fr))
- document: fix call number display. [\#1568](https://github.com/rero/rero-ils/pull/1568) ([zannkukai](https://github.com/zannkukai))
- users: allows the 2nd email to be the only one [\#1561](https://github.com/rero/rero-ils/pull/1561) ([jma](https://github.com/jma))
- Implement the keep loan history patron setting \(US 1422\) [\#1552](https://github.com/rero/rero-ils/pull/1552) ([BadrAly](https://github.com/BadrAly))
- invenio-circulation: upgrade to version v1.0.0a29 [\#1551](https://github.com/rero/rero-ils/pull/1551) ([BadrAly](https://github.com/BadrAly))
- sip2: return circulation notes [\#1550](https://github.com/rero/rero-ils/pull/1550) ([lauren-d](https://github.com/lauren-d))
- serials: fix claim task [\#1546](https://github.com/rero/rero-ils/pull/1546) ([lauren-d](https://github.com/lauren-d))
- assets: move to webpack [\#1537](https://github.com/rero/rero-ils/pull/1537) ([jma](https://github.com/jma))
- vendors: do not translate currency codes [\#1536](https://github.com/rero/rero-ils/pull/1536) ([Garfield-fr](https://github.com/Garfield-fr))
- Implement SIP2 checkin/checkout actions \(US 1357\) [\#1535](https://github.com/rero/rero-ils/pull/1535) ([lauren-d](https://github.com/lauren-d))
- package: update lxml to version 4.6.2 [\#1527](https://github.com/rero/rero-ils/pull/1527) ([Garfield-fr](https://github.com/Garfield-fr))
- data: fix field partOf multiple generation [\#1523](https://github.com/rero/rero-ils/pull/1523) ([reropag](https://github.com/reropag))
- menu: update the language menu entry [\#1504](https://github.com/rero/rero-ils/pull/1504) ([zannkukai](https://github.com/zannkukai))
- dependencies: update after v0.14.1 [\#1500](https://github.com/rero/rero-ils/pull/1500) ([rerowep](https://github.com/rerowep))
- documentation: improve issues templates [\#1497](https://github.com/rero/rero-ils/pull/1497) ([iGormilhit](https://github.com/iGormilhit))
- users: allow librarian with multiple libraries [\#1496](https://github.com/rero/rero-ils/pull/1496) ([Garfield-fr](https://github.com/Garfield-fr))
- circulation: allow overriding exception [\#1494](https://github.com/rero/rero-ils/pull/1494) ([zannkukai](https://github.com/zannkukai))
- circulation: allow 'less than one day' checkout [\#1477](https://github.com/rero/rero-ils/pull/1477) ([AoNoOokami](https://github.com/AoNoOokami))
- UI: improve account menu entry visibility [\#1465](https://github.com/rero/rero-ils/pull/1465) ([zannkukai](https://github.com/zannkukai))
- tests: fix Cypress tests after v0.14.0 [\#1448](https://github.com/rero/rero-ils/pull/1448) ([AoNoOokami](https://github.com/AoNoOokami))
- circulation: update ILL request JSON schema [\#1441](https://github.com/rero/rero-ils/pull/1441) ([zannkukai](https://github.com/zannkukai))
- git: update PR template [\#1433](https://github.com/rero/rero-ils/pull/1433) ([AoNoOokami](https://github.com/AoNoOokami))
- document: improve provision activity date fields [\#1432](https://github.com/rero/rero-ils/pull/1432) ([AoNoOokami](https://github.com/AoNoOokami))
- data: implements local fields [\#1410](https://github.com/rero/rero-ils/pull/1410) ([Garfield-fr](https://github.com/Garfield-fr))

## [v0.14.1](https://github.com/rero/rero-ils/tree/v0.14.1) (2020-11-24)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.14.0...v0.14.1)

**Implemented enhancements:**

- The patron email should be required if the communication channel is email. [\#1455](https://github.com/rero/rero-ils/issues/1455)
- Holdings Editor: extra titles for the location and circulation_category fields [\#1452](https://github.com/rero/rero-ils/issues/1452)
- MEF ID for a person \(agent\) is not on same line [\#131](https://github.com/rero/rero-ils/issues/131)

**Fixed bugs:**

- Thumbnails and document types are not displayed in the public detailed view. [\#1396](https://github.com/rero/rero-ils/issues/1396)
- Message for a request that is denied is partially untranslated. [\#1367](https://github.com/rero/rero-ils/issues/1367)
- Bulle items with item type of other organisation [\#1326](https://github.com/rero/rero-ils/issues/1326)
- Note labels for holdings are not translated in the professional interface [\#1319](https://github.com/rero/rero-ils/issues/1319)
- Internal server error when an exhibition has an empty library field [\#1481](https://github.com/rero/rero-ils/issues/1481)
- Patron without email is not able to change his personal informations [\#1459](https://github.com/rero/rero-ils/issues/1459)
- Changing the patron the email in the RERO ID does not sync in the user resource. [\#1458](https://github.com/rero/rero-ils/issues/1458)
- Creating a user with a patron role and with an existing RERO ID email does not works. [\#1454](https://github.com/rero/rero-ils/issues/1454)
- Cancel button does not work correctly after loading templates [\#1453](https://github.com/rero/rero-ils/issues/1453)
- Holdings Editor: vendor field can not be deselected [\#1451](https://github.com/rero/rero-ils/issues/1451)
- Patterns preview does not work any more after an error 400 [\#1450](https://github.com/rero/rero-ils/issues/1450)
- In the patron account of the professional interface, the fee tab contains labels not translated. [\#1371](https://github.com/rero/rero-ils/issues/1371)
- The link to the patron profile is not translated in the public interface. [\#1283](https://github.com/rero/rero-ils/issues/1283)
- The roles are not translated in the user editor. [\#1282](https://github.com/rero/rero-ils/issues/1282)
- modeOfIssuance conversion is sometimes wrong [\#1243](https://github.com/rero/rero-ils/issues/1243)

**Closed issues:**

- \[\] should not be removed from field "responsibilityStatement" [\#1406](https://github.com/rero/rero-ils/issues/1406)

**Merged pull requests:**

- collection: fix public view [\#1484](https://github.com/rero/rero-ils/pull/1484) ([AoNoOokami](https://github.com/AoNoOokami))
- dojson: update convertion for IdRef links [\#1480](https://github.com/rero/rero-ils/pull/1480) ([rerowep](https://github.com/rerowep))
- data: set several minLength to 1 [\#1479](https://github.com/rero/rero-ils/pull/1479) ([BadrAly](https://github.com/BadrAly))
- notes: allow notes of short size [\#1476](https://github.com/rero/rero-ils/pull/1476) ([BadrAly](https://github.com/BadrAly))
- release: v0.14.1 [\#1472](https://github.com/rero/rero-ils/pull/1472) ([iGormilhit](https://github.com/iGormilhit))
- tests: fix sort title error [\#1464](https://github.com/rero/rero-ils/pull/1464) ([rerowep](https://github.com/rerowep))
- patrons: fix patron creation and modification [\#1463](https://github.com/rero/rero-ils/pull/1463) ([jma](https://github.com/jma))
- data: fix responsibilityStatement conversion [\#1461](https://github.com/rero/rero-ils/pull/1461) ([reropag](https://github.com/reropag))
- holdings: remove extra titles for some fields in editor [\#1457](https://github.com/rero/rero-ils/pull/1457) ([BadrAly](https://github.com/BadrAly))
- CI: fix github actions [\#1446](https://github.com/rero/rero-ils/pull/1446) ([rerowep](https://github.com/rerowep))
- ui: fix translation issues [\#1429](https://github.com/rero/rero-ils/pull/1429) ([AoNoOokami](https://github.com/AoNoOokami))
- frontpage: fix patron profile link translation [\#1413](https://github.com/rero/rero-ils/pull/1413) ([AoNoOokami](https://github.com/AoNoOokami))
- metadata: adds corporate bodies to contributions [\#1274](https://github.com/rero/rero-ils/pull/1274) ([rerowep](https://github.com/rerowep))

## [v0.14.0](https://github.com/rero/rero-ils/tree/v0.14.0) (2020-11-16)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.13.1...v0.14.0)

**Implemented enhancements:**

- Sort issues by unit in the document detailed view [\#1437](https://github.com/rero/rero-ils/issues/1437)
- Add export functionality to the Late issues screen [\#1435](https://github.com/rero/rero-ils/issues/1435)
- Search by patron name and have an autocomplete in the checkin/checkout form [\#1364](https://github.com/rero/rero-ils/issues/1364)
- Identifier qualifier, status and note should be displayed in the document detailed view [\#1403](https://github.com/rero/rero-ils/issues/1403)
- On the document detailed view of the public interface, the due date should display the time [\#1398](https://github.com/rero/rero-ils/issues/1398)
- Don't display birth date on top of public patron account [\#1386](https://github.com/rero/rero-ils/issues/1386)
- Replace patron barcode by patron number in the public patron account [\#1385](https://github.com/rero/rero-ils/issues/1385)
- In the check-in form, the patron information can be more useful \(link + age\). [\#1378](https://github.com/rero/rero-ils/issues/1378)
- Display disabled "renew" button in patron account of the public interface [\#1357](https://github.com/rero/rero-ils/issues/1357)
- Display the authors in the requests \(pending and at desk\) of the pro patron account [\#1355](https://github.com/rero/rero-ils/issues/1355)
- The checkouts should be sorted by due date in patron account. [\#1296](https://github.com/rero/rero-ils/issues/1296)
- The patron account tab should contain the count of the items. [\#1278](https://github.com/rero/rero-ils/issues/1278)

**Fixed bugs:**

- In the pro patron account, some paid fees still appear. [\#1373](https://github.com/rero/rero-ils/issues/1373)
- Item CHECKIN_1_1_2 does not work [\#1334](https://github.com/rero/rero-ils/issues/1334)
- A system librarian without role librarian doesn't have all rights and has bugs [\#1340](https://github.com/rero/rero-ils/issues/1340)
- issue with the patron subscription renewal task [\#1317](https://github.com/rero/rero-ils/issues/1317)
- Requests in the queue are not correctly ordered. [\#1314](https://github.com/rero/rero-ils/issues/1314)
- Cannot delete a request of an item with multiple requests. [\#1303](https://github.com/rero/rero-ils/issues/1303)
- Display the pickup location name in the circulation interface [\#1300](https://github.com/rero/rero-ils/issues/1300)
- circulation: a staff cannot delete a request of an item with the status 'at desk' [\#1293](https://github.com/rero/rero-ils/issues/1293)
- "Fees" is not translated in the patron account of the professional interface [\#1281](https://github.com/rero/rero-ils/issues/1281)
- The help link on home page is deprecated. [\#1277](https://github.com/rero/rero-ils/issues/1277)
- After a renewal, the new due date is not displayed in the professional view [\#1256](https://github.com/rero/rero-ils/issues/1256)
- circulation: check in an item with no loans [\#1408](https://github.com/rero/rero-ils/pull/1408) ([BadrAly](https://github.com/BadrAly))
- transactions: fix paid fees still opened [\#1404](https://github.com/rero/rero-ils/pull/1404) ([zannkukai](https://github.com/zannkukai))

**Closed issues:**

- Cypress: use access token for operations that are not part of a test \(before & after\) [\#1221](https://github.com/rero/rero-ils/issues/1221)
- A user without the editor role should not be able to delete file. [\#1289](https://github.com/rero/rero-ils/issues/1289)
- Identifier type not translated in document detailed view [\#918](https://github.com/rero/rero-ils/issues/918)

**Merged pull requests:**

- V0.14 [\#1402](https://github.com/rero/rero-ils/pull/1402) ([zannkukai](https://github.com/zannkukai))
- holdings: make vendor field optional [\#1442](https://github.com/rero/rero-ils/pull/1442) ([BadrAly](https://github.com/BadrAly))
- acquisition: implements serial claims [\#1439](https://github.com/rero/rero-ils/pull/1439) ([BadrAly](https://github.com/BadrAly))
- Translations update from Weblate [\#1431](https://github.com/rero/rero-ils/pull/1431) ([weblate](https://github.com/weblate))
- deployment: fix poetry version to \< 1.1.0 [\#1430](https://github.com/rero/rero-ils/pull/1430) ([rerowep](https://github.com/rerowep))
- patrons: manage patrons without e-mail [\#1418](https://github.com/rero/rero-ils/pull/1418) ([jma](https://github.com/jma))
- document: fix identifier display in detail view [\#1416](https://github.com/rero/rero-ils/pull/1416) ([AoNoOokami](https://github.com/AoNoOokami))
- document: fix due date in detailed view [\#1414](https://github.com/rero/rero-ils/pull/1414) ([AoNoOokami](https://github.com/AoNoOokami))
- public ui: improve displayed information [\#1411](https://github.com/rero/rero-ils/pull/1411) ([zannkukai](https://github.com/zannkukai))
- cypress: improve tests [\#1409](https://github.com/rero/rero-ils/pull/1409) ([AoNoOokami](https://github.com/AoNoOokami))
- app: update help link on the frontpage [\#1304](https://github.com/rero/rero-ils/pull/1304) ([AoNoOokami](https://github.com/AoNoOokami))

## [v0.13.1](https://github.com/rero/rero-ils/tree/v0.13.1) (2020-11-05)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.13.0...v0.13.1)

**Implemented enhancements:**

- An e-mail without complete domain name can be saved in the patron editor [\#1381](https://github.com/rero/rero-ils/issues/1381)
- Rename the request status "ready" into "to pick up" in the patron account of the public interface [\#1356](https://github.com/rero/rero-ils/issues/1356)
- A value for the field "title" with type "bf:Title" should be required. [\#1286](https://github.com/rero/rero-ils/issues/1286)
- The non required fields of the document editor should support default values. [\#1119](https://github.com/rero/rero-ils/issues/1119)

**Fixed bugs:**

- ILSPILOT: Add a subscription for patron [\#1349](https://github.com/rero/rero-ils/issues/1349)
- The "Home" link in the help is not translated. [\#1333](https://github.com/rero/rero-ils/issues/1333)
- Patron lastname/firstname are reversed for the requests [\#1297](https://github.com/rero/rero-ils/issues/1297)
- Fees are not updated instantly. [\#1294](https://github.com/rero/rero-ils/issues/1294)
- Selector with possible multiple value are not alphabetically sorted [\#1231](https://github.com/rero/rero-ils/issues/1231)
- Default values for prediction patterns are translated [\#1022](https://github.com/rero/rero-ils/issues/1022)
- circulation: fix bug on checkout with request [\#1346](https://github.com/rero/rero-ils/pull/1346) ([zannkukai](https://github.com/zannkukai))

**Closed issues:**

- The description of the user/patron `street` field should not ask for a coma. [\#1382](https://github.com/rero/rero-ils/issues/1382)

**Merged pull requests:**

- tests: force npm version for github actions [\#1388](https://github.com/rero/rero-ils/pull/1388) ([jma](https://github.com/jma))
- patron_type: implements checkouts restrictions [\#1324](https://github.com/rero/rero-ils/pull/1324) ([zannkukai](https://github.com/zannkukai))
- patrons: fix patron editor [\#1368](https://github.com/rero/rero-ils/pull/1368) ([jma](https://github.com/jma))
- editor: restore default value for hidden field [\#1338](https://github.com/rero/rero-ils/pull/1338) ([jma](https://github.com/jma))
- release: v0.13.1 [\#1323](https://github.com/rero/rero-ils/pull/1323) ([iGormilhit](https://github.com/iGormilhit))
- facets: fix contribution filter [\#1316](https://github.com/rero/rero-ils/pull/1316) ([lauren-d](https://github.com/lauren-d))
- ill_request: fix form validation problem [\#1315](https://github.com/rero/rero-ils/pull/1315) ([zannkukai](https://github.com/zannkukai))

## [v0.13.0](https://github.com/rero/rero-ils/tree/v0.13.0) (2020-10-19)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.12.0...v0.13.0)

**Implemented enhancements:**

- The canton dropdown should appear only if the country Switzerland is selected. [\#1285](https://github.com/rero/rero-ils/issues/1285)
- Holding : expected date should be today's date by default [\#1249](https://github.com/rero/rero-ils/issues/1249)
- circulation: need a better response time for the patron account \(public/pro interface\) [\#1246](https://github.com/rero/rero-ils/issues/1246)
- The date in the data should be better checked. [\#1187](https://github.com/rero/rero-ils/issues/1187)
- Every document should have a `provisionActivity` field [\#1132](https://github.com/rero/rero-ils/issues/1132)
- maximum number of results [\#112](https://github.com/rero/rero-ils/issues/112)
- The help menu should point to the public help page if clicked from public interface [\#1127](https://github.com/rero/rero-ils/issues/1127)
- monitoring: fix es duplicate monitoring [\#1206](https://github.com/rero/rero-ils/pull/1206) ([rerowep](https://github.com/rerowep))

**Fixed bugs:**

- New due date is not displayed after a renewal in pro interface. [\#1279](https://github.com/rero/rero-ils/issues/1279)
- circulation: unable to display a patron account in public view when he has a dispute. [\#1272](https://github.com/rero/rero-ils/issues/1272)
- Write a full sentence: The edit button should not be activated for not logged in users. [\#1265](https://github.com/rero/rero-ils/issues/1265)
- circulation: change text in courtesy notification [\#1264](https://github.com/rero/rero-ils/issues/1264)
- Holdings for journals have various problems [\#1252](https://github.com/rero/rero-ils/issues/1252)
- A due_soon notification should not have "Not renewable" [\#1342](https://github.com/rero/rero-ils/issues/1342)
- The circulation interface mixes item barcodes between organisations. [\#1085](https://github.com/rero/rero-ils/issues/1085)

**Closed issues:**

- A call number \(1st and 2nd\) should not have a minimum caracter constraint. [\#1284](https://github.com/rero/rero-ils/issues/1284)
- The patron first and last names are inverted in circulation UI. [\#1230](https://github.com/rero/rero-ils/issues/1230)
- Cypress: find a way to preserve auth info and server in 'after' part of tests [\#1220](https://github.com/rero/rero-ils/issues/1220)
- Make isort consistent for Travis and local development [\#816](https://github.com/rero/rero-ils/issues/816)
- elasticsearch document_type deprecated [\#83](https://github.com/rero/rero-ils/issues/83)
- new cookiecutter [\#80](https://github.com/rero/rero-ils/issues/80)
- Results page: Unable to extend a search to all organisations in professional view. [\#975](https://github.com/rero/rero-ils/issues/975)
- Impossible to request a document of another library [\#927](https://github.com/rero/rero-ils/issues/927)

**Merged pull requests:**

- release: 0.13.0 [\#1313](https://github.com/rero/rero-ils/pull/1313) ([jma](https://github.com/jma))
- refactors user resource [\#1302](https://github.com/rero/rero-ils/pull/1302) ([jma](https://github.com/jma))
- patron: Fix user import problem. [\#1292](https://github.com/rero/rero-ils/pull/1292) ([zannkukai](https://github.com/zannkukai))
- implements template resource for document, holdings, item and patron records [\#1275](https://github.com/rero/rero-ils/pull/1275) ([zannkukai](https://github.com/zannkukai))
- monitoring: display db connection counts [\#1271](https://github.com/rero/rero-ils/pull/1271) ([rerowep](https://github.com/rerowep))
- circulation: change text in courtesy notification [\#1266](https://github.com/rero/rero-ils/pull/1266) ([benerken](https://github.com/benerken))
- document: fix internal server error when display view [\#1263](https://github.com/rero/rero-ils/pull/1263) ([lauren-d](https://github.com/lauren-d))
- circulation: increase loan API performance [\#1262](https://github.com/rero/rero-ils/pull/1262) ([zannkukai](https://github.com/zannkukai))
- tests: Use github actions [\#1258](https://github.com/rero/rero-ils/pull/1258) ([rerowep](https://github.com/rerowep))
- ill_request: merge US to dev [\#1251](https://github.com/rero/rero-ils/pull/1251) ([zannkukai](https://github.com/zannkukai))
- deploy: fix lxml error [\#1248](https://github.com/rero/rero-ils/pull/1248) ([jma](https://github.com/jma))
- celery: use celery 5.0.0 [\#1247](https://github.com/rero/rero-ils/pull/1247) ([zannkukai](https://github.com/zannkukai))
- general: use better regular expression for date [\#1239](https://github.com/rero/rero-ils/pull/1239) ([zannkukai](https://github.com/zannkukai))
- patrons: fix patrons search api [\#1307](https://github.com/rero/rero-ils/pull/1307) ([jma](https://github.com/jma))
- patron: fix patron profile for dispute event [\#1299](https://github.com/rero/rero-ils/pull/1299) ([zannkukai](https://github.com/zannkukai))
- implements collection resource [\#1267](https://github.com/rero/rero-ils/pull/1267) ([AoNoOokami](https://github.com/AoNoOokami))
- holdings: add optional fields for holdings display [\#1244](https://github.com/rero/rero-ils/pull/1244) ([BadrAly](https://github.com/BadrAly))
- translation: standardization of enumerations with form options [\#1238](https://github.com/rero/rero-ils/pull/1238) ([Garfield-fr](https://github.com/Garfield-fr))
- loan: fix patron name [\#1232](https://github.com/rero/rero-ils/pull/1232) ([AoNoOokami](https://github.com/AoNoOokami))
- merge US1489 circulation cypress tests [\#1215](https://github.com/rero/rero-ils/pull/1215) ([AoNoOokami](https://github.com/AoNoOokami))
- indexer: fix bulk indexing [\#1202](https://github.com/rero/rero-ils/pull/1202) ([rerowep](https://github.com/rerowep))
- acquisition: add document selector for order lines [\#1185](https://github.com/rero/rero-ils/pull/1185) ([lauren-d](https://github.com/lauren-d))
- dependencies: update to ES7 and invenio 3.3 [\#1175](https://github.com/rero/rero-ils/pull/1175) ([rerowep](https://github.com/rerowep))
- help: update the public help menu entry url [\#1172](https://github.com/rero/rero-ils/pull/1172) ([zannkukai](https://github.com/zannkukai))
- wiki: update the public help menu entry url [\#1162](https://github.com/rero/rero-ils/pull/1162) ([zannkukai](https://github.com/zannkukai))

## [v0.12.0](https://github.com/rero/rero-ils/tree/v0.12.0) (2020-09-21)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.12.0rc...v0.12.0)

**Implemented enhancements:**

- Switch to professional interface at login [\#933](https://github.com/rero/rero-ils/issues/933)

**Fixed bugs:**

- The BnF import is wrong for provision activity. [\#1219](https://github.com/rero/rero-ils/issues/1219)
- State of button on/off in circulation policy editor [\#891](https://github.com/rero/rero-ils/issues/891)
- A wrong message appears on the document detailed view of the professional interface [\#1223](https://github.com/rero/rero-ils/issues/1223)
- message 'prêt impossible' : l'exemplaire est demandé par un autre lecteur [\#1160](https://github.com/rero/rero-ils/issues/1160)
- celery scheduler can not locate the method task_clear_and_renew_subscriptions [\#1158](https://github.com/rero/rero-ils/issues/1158)
- Public patron profile view raises an error 500 [\#1145](https://github.com/rero/rero-ils/issues/1145)
- Contributors without MEF links not displayed in pro detailed view [\#1030](https://github.com/rero/rero-ils/issues/1030)

**Closed issues:**

- Network protection and "any later version" removed from license [\#1186](https://github.com/rero/rero-ils/issues/1186)
- Removing existing restriction on available pickup location prevents to save the record [\#988](https://github.com/rero/rero-ils/issues/988)
- Check that all buttons \(from UI\) follow the circulation policy [\#936](https://github.com/rero/rero-ils/issues/936)
- Translations of roles in patron editor [\#881](https://github.com/rero/rero-ils/issues/881)
- No action is performed in checkin form [\#831](https://github.com/rero/rero-ils/issues/831)
- Checked in item from other library doesn't go in transit [\#813](https://github.com/rero/rero-ils/issues/813)
- Checkin of item on shelf, with request to validate [\#801](https://github.com/rero/rero-ils/issues/801)
- Checkin on item on shelf from other library [\#800](https://github.com/rero/rero-ils/issues/800)
- Version v0.12.0rc is missing existing translations [\#1222](https://github.com/rero/rero-ils/issues/1222)

**Merged pull requests:**

- release: v0.12.0 [\#1235](https://github.com/rero/rero-ils/pull/1235) ([jma](https://github.com/jma))
- translations: translate for release v0.12.0 [\#1234](https://github.com/rero/rero-ils/pull/1234) ([jma](https://github.com/jma))
- patron: fix profile translations [\#1229](https://github.com/rero/rero-ils/pull/1229) ([Garfield-fr](https://github.com/Garfield-fr))
- dojson: fix unimarc publishers provision activity [\#1224](https://github.com/rero/rero-ils/pull/1224) ([rerowep](https://github.com/rerowep))
- release: v0.12.0rc [\#1210](https://github.com/rero/rero-ils/pull/1210) ([iGormilhit](https://github.com/iGormilhit))
- persons: fix public search count [\#1205](https://github.com/rero/rero-ils/pull/1205) ([rerowep](https://github.com/rerowep))
- holdings: allow creating std holdings on journal [\#1197](https://github.com/rero/rero-ils/pull/1197) ([BadrAly](https://github.com/BadrAly))
- search: remove useless translated facets [\#1195](https://github.com/rero/rero-ils/pull/1195) ([lauren-d](https://github.com/lauren-d))
- document: replace role label content with values [\#1194](https://github.com/rero/rero-ils/pull/1194) ([iGormilhit](https://github.com/iGormilhit))
- editor: fix error 400 when saving a simple document [\#1192](https://github.com/rero/rero-ils/pull/1192) ([AoNoOokami](https://github.com/AoNoOokami))
- package: update dependencies [\#1191](https://github.com/rero/rero-ils/pull/1191) ([BadrAly](https://github.com/BadrAly))
- US1546 marcxml support [\#1189](https://github.com/rero/rero-ils/pull/1189) ([BadrAly](https://github.com/BadrAly))
- circulation: fix validate request return type [\#1177](https://github.com/rero/rero-ils/pull/1177) ([zannkukai](https://github.com/zannkukai))
- circulation: fix change pickup location on loans [\#1174](https://github.com/rero/rero-ils/pull/1174) ([BadrAly](https://github.com/BadrAly))
- permission: refactoring the loan permission factory [\#1170](https://github.com/rero/rero-ils/pull/1170) ([zannkukai](https://github.com/zannkukai))
- circulation: allow requests on ITEM_IN_TRANSIT_TO_HOUSE loans. [\#1169](https://github.com/rero/rero-ils/pull/1169) ([BadrAly](https://github.com/BadrAly))
- inventory: export document creator field [\#1163](https://github.com/rero/rero-ils/pull/1163) ([lauren-d](https://github.com/lauren-d))
- data: reorganisation of json schema. [\#1156](https://github.com/rero/rero-ils/pull/1156) ([rerowep](https://github.com/rerowep))
- marc21tojson: fix transformation errors [\#1134](https://github.com/rero/rero-ils/pull/1134) ([rerowep](https://github.com/rerowep))
- item: update item/doc for new acquisition [\#1130](https://github.com/rero/rero-ils/pull/1130) ([zannkukai](https://github.com/zannkukai))
- data model: implement contribution [\#1129](https://github.com/rero/rero-ils/pull/1129) ([rerowep](https://github.com/rerowep))
- SIP2: implement patron information [\#1096](https://github.com/rero/rero-ils/pull/1096) ([lauren-d](https://github.com/lauren-d))

## [v0.12.0rc](https://github.com/rero/rero-ils/tree/v0.12.0rc) (2020-09-14)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.11.0...v0.12.0rc)

**Implemented enhancements:**

- scripts: install ng-core and ui in main project [\#1142](https://github.com/rero/rero-ils/pull/1142) ([blankoworld](https://github.com/blankoworld))
- cypress: enhance Cypress commands precision [\#1136](https://github.com/rero/rero-ils/pull/1136) ([blankoworld](https://github.com/blankoworld))
- tests: enhance Cypress with fixtures [\#1125](https://github.com/rero/rero-ils/pull/1125) ([blankoworld](https://github.com/blankoworld))

**Fixed bugs:**

- Selects aren't alphabetically sorted when the form options have the code as value of the `label` and `value` keys [\#1149](https://github.com/rero/rero-ils/issues/1149)
- Patron profile view raises an error 410 \(error 500 displayed\) when an item of the history is deleted [\#1137](https://github.com/rero/rero-ils/issues/1137)
- documents: import EAN - some abstracts are HTML encoded [\#743](https://github.com/rero/rero-ils/issues/743)
- test: fix autoflake errors [\#1176](https://github.com/rero/rero-ils/pull/1176) ([rerowep](https://github.com/rerowep))

**Closed issues:**

- The property numbering_script is either in the wrong file, or to be deleted [\#1147](https://github.com/rero/rero-ils/issues/1147)
- Renewal badge irrelevant for checked in items [\#797](https://github.com/rero/rero-ils/issues/797)
- UI : Replace RXJS "combineLatest" [\#549](https://github.com/rero/rero-ils/issues/549)

**Merged pull requests:**

- utils: new method to return record class [\#1183](https://github.com/rero/rero-ils/pull/1183) ([BadrAly](https://github.com/BadrAly))
- Translations update from Weblate [\#1171](https://github.com/rero/rero-ils/pull/1171) ([weblate](https://github.com/weblate))
- US1394 invenio circulation [\#1166](https://github.com/rero/rero-ils/pull/1166) ([BadrAly](https://github.com/BadrAly))
- patron: fix missing configuration for patron subscriptions [\#1159](https://github.com/rero/rero-ils/pull/1159) ([BadrAly](https://github.com/BadrAly))
- Translations update from Weblate [\#1154](https://github.com/rero/rero-ils/pull/1154) ([weblate](https://github.com/weblate))
- Translations update from Weblate [\#1153](https://github.com/rero/rero-ils/pull/1153) ([weblate](https://github.com/weblate))
- patron profile: fix for plural translation [\#1148](https://github.com/rero/rero-ils/pull/1148) ([Garfield-fr](https://github.com/Garfield-fr))
- Translations update from Weblate [\#1141](https://github.com/rero/rero-ils/pull/1141) ([weblate](https://github.com/weblate))
- patron: no history returned for deleted items [\#1139](https://github.com/rero/rero-ils/pull/1139) ([BadrAly](https://github.com/BadrAly))
- Translations update from Weblate [\#1138](https://github.com/rero/rero-ils/pull/1138) ([weblate](https://github.com/weblate))
- Translations update from Weblate [\#1131](https://github.com/rero/rero-ils/pull/1131) ([weblate](https://github.com/weblate))
- patron account: add fees tab [\#1124](https://github.com/rero/rero-ils/pull/1124) ([Garfield-fr](https://github.com/Garfield-fr))
- cli: marc21json cli function to use splitted json schemas [\#1120](https://github.com/rero/rero-ils/pull/1120) ([rerowep](https://github.com/rerowep))
- permission: refactoring structure resources permission factory [\#1117](https://github.com/rero/rero-ils/pull/1117) ([zannkukai](https://github.com/zannkukai))
- cypress: test the creation of a simple document [\#1116](https://github.com/rero/rero-ils/pull/1116) ([AoNoOokami](https://github.com/AoNoOokami))

## [v0.11.0](https://github.com/rero/rero-ils/tree/v0.11.0) (2020-08-04)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.10.1...v0.11.0)

**Implemented enhancements:**

- Reduce size of title in document detailed view [\#880](https://github.com/rero/rero-ils/issues/880)
- server: enable options to server script [\#1115](https://github.com/rero/rero-ils/pull/1115) ([blankoworld](https://github.com/blankoworld))

**Fixed bugs:**

- Authors and issuance fields: organisation as author and subtype are not loaded correctly when editing a record with those fields [\#1102](https://github.com/rero/rero-ils/issues/1102)
- Editor: "jump to" not always working [\#1035](https://github.com/rero/rero-ils/issues/1035)
- Autocomplete stays even after the results list is displayed [\#898](https://github.com/rero/rero-ils/issues/898)

**Closed issues:**

- The tab order of the document detailed view \(pro interface\) should be: get / description [\#1078](https://github.com/rero/rero-ils/issues/1078)
- Document type "Other" not translated in document detailed view \(public interface\) [\#917](https://github.com/rero/rero-ils/issues/917)
- Translate content field "Language" in document detailed view of public interface [\#916](https://github.com/rero/rero-ils/issues/916)
- Clear the patron info on top of checkin form when quiting it [\#886](https://github.com/rero/rero-ils/issues/886)
- Translations of actions realised in circulation UI [\#882](https://github.com/rero/rero-ils/issues/882)
- Impossible to save the document editor with field "notes" [\#1036](https://github.com/rero/rero-ils/issues/1036)
- editor : multiple provision activity lost when editing a document [\#1003](https://github.com/rero/rero-ils/issues/1003)
- Saving a document with edition responsibility impossible [\#906](https://github.com/rero/rero-ils/issues/906)
- Improvement needed on the request information when doing a checkin [\#883](https://github.com/rero/rero-ils/issues/883)

**Merged pull requests:**

- permission: refactoring patron linked resources permission factory [\#1123](https://github.com/rero/rero-ils/pull/1123) ([zannkukai](https://github.com/zannkukai))
- release: v0.11.0 [\#1122](https://github.com/rero/rero-ils/pull/1122) ([jma](https://github.com/jma))
- pytest: fix deprecation warnings on version 6.0.0 [\#1121](https://github.com/rero/rero-ils/pull/1121) ([blankoworld](https://github.com/blankoworld))
- documents: improve editor layout [\#1118](https://github.com/rero/rero-ils/pull/1118) ([jma](https://github.com/jma))
- Us1491 item inventory list [\#1114](https://github.com/rero/rero-ils/pull/1114) ([jma](https://github.com/jma))
- permission: refactoring acquisition resources permission factory [\#1113](https://github.com/rero/rero-ils/pull/1113) ([zannkukai](https://github.com/zannkukai))
- permission: refactoring resources permission factory [\#1110](https://github.com/rero/rero-ils/pull/1110) ([zannkukai](https://github.com/zannkukai))
- documentation: fix README weblate badge [\#1109](https://github.com/rero/rero-ils/pull/1109) ([iGormilhit](https://github.com/iGormilhit))
- deployment: node 12 [\#1108](https://github.com/rero/rero-ils/pull/1108) ([rerowep](https://github.com/rerowep))
- cypress: enhance commands to improve tests [\#1104](https://github.com/rero/rero-ils/pull/1104) ([blankoworld](https://github.com/blankoworld))
- permission: refactoring document permission factory [\#1103](https://github.com/rero/rero-ils/pull/1103) ([zannkukai](https://github.com/zannkukai))
- ui: select menu items by Cypress through ids [\#1101](https://github.com/rero/rero-ils/pull/1101) ([blankoworld](https://github.com/blankoworld))
- check_license: accept Triple Slash Directive [\#1098](https://github.com/rero/rero-ils/pull/1098) ([blankoworld](https://github.com/blankoworld))
- bootstrap scripts: fix npm utils installation [\#1088](https://github.com/rero/rero-ils/pull/1088) ([blankoworld](https://github.com/blankoworld))
- poetry: update packages to their last version [\#1087](https://github.com/rero/rero-ils/pull/1087) ([blankoworld](https://github.com/blankoworld))
- permissions: refactoring organisation permissions [\#1051](https://github.com/rero/rero-ils/pull/1051) ([zannkukai](https://github.com/zannkukai))
- documentation: add a weblate badge to the README [\#1106](https://github.com/rero/rero-ils/pull/1106) ([iGormilhit](https://github.com/iGormilhit))
- translations: prepare project for weblate [\#1092](https://github.com/rero/rero-ils/pull/1092) ([iGormilhit](https://github.com/iGormilhit))
- request: sort alphabetically pickup location [\#1090](https://github.com/rero/rero-ils/pull/1090) ([Garfield-fr](https://github.com/Garfield-fr))
- json schema: use the select menu with order [\#1086](https://github.com/rero/rero-ils/pull/1086) ([Garfield-fr](https://github.com/Garfield-fr))
- document: translate document type in detail view [\#1083](https://github.com/rero/rero-ils/pull/1083) ([zannkukai](https://github.com/zannkukai))
- editor: fix edition statement saving problem. [\#1071](https://github.com/rero/rero-ils/pull/1071) ([zannkukai](https://github.com/zannkukai))
- branch for the data model series user story [\#1069](https://github.com/rero/rero-ils/pull/1069) ([AoNoOokami](https://github.com/AoNoOokami))

## [v0.10.1](https://github.com/rero/rero-ils/tree/v0.10.1) (2020-07-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.10.0...v0.10.1)

**Merged pull requests:**

- release: v0.10.1 [\#1077](https://github.com/rero/rero-ils/pull/1077) ([iGormilhit](https://github.com/iGormilhit))
- US1274: Import from BnF [\#1076](https://github.com/rero/rero-ils/pull/1076) ([iGormilhit](https://github.com/iGormilhit))

## [v0.10.0](https://github.com/rero/rero-ils/tree/v0.10.0) (2020-07-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.9.1...v0.10.0)

**Implemented enhancements:**

- Improvement needed on the switch library menu [\#821](https://github.com/rero/rero-ils/issues/821)

**Fixed bugs:**

- Delete disabled button doesn't allow to show reasons not to delete [\#945](https://github.com/rero/rero-ils/issues/945)
- The switch library menu is not dynamically populated [\#822](https://github.com/rero/rero-ils/issues/822)

**Closed issues:**

- Restarting scheduler is disabling entries [\#1033](https://github.com/rero/rero-ils/issues/1033)
- Redirection after item deletion from the item detailed view [\#1024](https://github.com/rero/rero-ils/issues/1024)
- Language switch does not work properly on the professional interface [\#925](https://github.com/rero/rero-ils/issues/925)
- Bigger thumbnails in public view [\#903](https://github.com/rero/rero-ils/issues/903)
- Barcode and callnumber \(at item level\) shoudn't be mandatory [\#648](https://github.com/rero/rero-ils/issues/648)
- Author search in document creation display wrong date. [\#1038](https://github.com/rero/rero-ils/issues/1038)
- Librarian permissions are too large on other librarian records [\#930](https://github.com/rero/rero-ils/issues/930)
- Link to the patron profile not adapted to the concerned instance in the notification message. [\#802](https://github.com/rero/rero-ils/issues/802)
- A librarian can change his/her affiliation library in the editor [\#1039](https://github.com/rero/rero-ils/issues/1039)

**Merged pull requests:**

- Merge US1275 on dev [\#1060](https://github.com/rero/rero-ils/pull/1060) ([zannkukai](https://github.com/zannkukai))
- Zan us1351 items notes [\#1057](https://github.com/rero/rero-ils/pull/1057) ([zannkukai](https://github.com/zannkukai))
- translation: fix string extraction from JSON file [\#1054](https://github.com/rero/rero-ils/pull/1054) ([zannkukai](https://github.com/zannkukai))
- scheduler: use saved enabled state of tasks [\#1034](https://github.com/rero/rero-ils/pull/1034) ([rerowep](https://github.com/rerowep))
- license: update missing info in the license [\#1031](https://github.com/rero/rero-ils/pull/1031) ([iGormilhit](https://github.com/iGormilhit))
- notifications: patron url [\#1029](https://github.com/rero/rero-ils/pull/1029) ([rerowep](https://github.com/rerowep))
- ui: keep selected tab active on reload [\#1025](https://github.com/rero/rero-ils/pull/1025) ([Garfield-fr](https://github.com/Garfield-fr))
- docs: add the missing references to the add_request circulation action. [\#1023](https://github.com/rero/rero-ils/pull/1023) ([BadrAly](https://github.com/BadrAly))
- translations: adds editor translations support [\#1021](https://github.com/rero/rero-ils/pull/1021) ([jma](https://github.com/jma))
- scripts: correct server script [\#1015](https://github.com/rero/rero-ils/pull/1015) ([rerowep](https://github.com/rerowep))
- release: v0.10.0 [\#1074](https://github.com/rero/rero-ils/pull/1074) ([iGormilhit](https://github.com/iGormilhit))
- translations: fetch new translations [\#1072](https://github.com/rero/rero-ils/pull/1072) ([iGormilhit](https://github.com/iGormilhit))
- documentation: add an issue template for dev [\#1064](https://github.com/rero/rero-ils/pull/1064) ([iGormilhit](https://github.com/iGormilhit))
- document: fix edition with notes [\#1062](https://github.com/rero/rero-ils/pull/1062) ([AoNoOokami](https://github.com/AoNoOokami))
- documentation: configure github issue templates [\#1050](https://github.com/rero/rero-ils/pull/1050) ([iGormilhit](https://github.com/iGormilhit))
- authorization: create role management API [\#1043](https://github.com/rero/rero-ils/pull/1043) ([zannkukai](https://github.com/zannkukai))
- merge US1296 to dev \(UX of editor\) [\#1012](https://github.com/rero/rero-ils/pull/1012) ([AoNoOokami](https://github.com/AoNoOokami))
- install: integration of invenio-sip2 module [\#1005](https://github.com/rero/rero-ils/pull/1005) ([lauren-d](https://github.com/lauren-d))

## [v0.9.1](https://github.com/rero/rero-ils/tree/v0.9.1) (2020-06-03)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.9.0...v0.9.1)

**Closed issues:**

- Action realised in circulation must be in the past participle [\#890](https://github.com/rero/rero-ils/issues/890)

**Merged pull requests:**

- release: v0.9.1 [\#1019](https://github.com/rero/rero-ils/pull/1019) ([iGormilhit](https://github.com/iGormilhit))
- Documentation resources: circulation actions, reroils_resources and loan state chart [\#1017](https://github.com/rero/rero-ils/pull/1017) ([blankoworld](https://github.com/blankoworld))
- translation: fix translations API [\#1013](https://github.com/rero/rero-ils/pull/1013) ([zannkukai](https://github.com/zannkukai))
- nginx logging [\#1007](https://github.com/rero/rero-ils/pull/1007) ([rerowep](https://github.com/rerowep))

## [v0.9.0](https://github.com/rero/rero-ils/tree/v0.9.0) (2020-06-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.8.0...v0.9.0)

**Implemented enhancements:**

- Workflow when seizing opening hours [\#675](https://github.com/rero/rero-ils/issues/675)
- Language facet behaviour \(number of results\) [\#91](https://github.com/rero/rero-ils/issues/91)
- An informative README is missing! [\#627](https://github.com/rero/rero-ils/issues/627)

**Closed issues:**

- Permissions for item/patron types and circ policies [\#932](https://github.com/rero/rero-ils/issues/932)
- Cancel button in patron profile [\#929](https://github.com/rero/rero-ils/issues/929)
- Focus not set in many views [\#928](https://github.com/rero/rero-ils/issues/928)
- Suppress the item detailed view of the public interface [\#884](https://github.com/rero/rero-ils/issues/884)
- Persons can be indexed twice resulting in duplicate records [\#834](https://github.com/rero/rero-ils/issues/834)
- Delay for display selector content for item types at item creation [\#819](https://github.com/rero/rero-ils/issues/819)
- search: problem with brackets \[ \] in the query [\#755](https://github.com/rero/rero-ils/issues/755)
- Errors when running run_tests.sh [\#1000](https://github.com/rero/rero-ils/issues/1000)

**Merged pull requests:**

- test: fix run-test and setup [\#1001](https://github.com/rero/rero-ils/pull/1001) ([rerowep](https://github.com/rerowep))
- project: fix keyboard interruption for scripts [\#994](https://github.com/rero/rero-ils/pull/994) ([blankoworld](https://github.com/blankoworld))
- setup: fix old pipenv environment variables [\#992](https://github.com/rero/rero-ils/pull/992) ([blankoworld](https://github.com/blankoworld))
- patrons: check if a patron email is unique [\#990](https://github.com/rero/rero-ils/pull/990) ([jma](https://github.com/jma))
- schemas: fix patron transaction events schema [\#987](https://github.com/rero/rero-ils/pull/987) ([zannkukai](https://github.com/zannkukai))
- dependencies: use poetry [\#986](https://github.com/rero/rero-ils/pull/986) ([jma](https://github.com/jma))
- tests: fix travis trouble with pytest-invenio [\#981](https://github.com/rero/rero-ils/pull/981) ([blankoworld](https://github.com/blankoworld))
- tests: fix units testing for generated item barcodes [\#979](https://github.com/rero/rero-ils/pull/979) ([BadrAly](https://github.com/BadrAly))
- tests: fix travis [\#977](https://github.com/rero/rero-ils/pull/977) ([rerowep](https://github.com/rerowep))
- location: unique pickup location for a library [\#976](https://github.com/rero/rero-ils/pull/976) ([zannkukai](https://github.com/zannkukai))
- rest api: add simple query support [\#973](https://github.com/rero/rero-ils/pull/973) ([jma](https://github.com/jma))
- item: field call number is now optional [\#971](https://github.com/rero/rero-ils/pull/971) ([BadrAly](https://github.com/BadrAly))
- item: multiple inheritance for the item class [\#968](https://github.com/rero/rero-ils/pull/968) ([BadrAly](https://github.com/BadrAly))
- db: separate tables [\#959](https://github.com/rero/rero-ils/pull/959) ([rerowep](https://github.com/rerowep))
- enqueues notifications [\#951](https://github.com/rero/rero-ils/pull/951) ([rerowep](https://github.com/rerowep))
- subscription: adds listener methods to create a subscription if needed [\#868](https://github.com/rero/rero-ils/pull/868) ([zannkukai](https://github.com/zannkukai))
- data: update JSON schema to draft 07 [\#862](https://github.com/rero/rero-ils/pull/862) ([BadrAly](https://github.com/BadrAly))
- api: test existence of pid's [\#853](https://github.com/rero/rero-ils/pull/853) ([rerowep](https://github.com/rerowep))
- Paging \(stack request\) functionnalities [\#708](https://github.com/rero/rero-ils/pull/708) ([zannkukai](https://github.com/zannkukai))
- document: delete link to item detail view [\#1011](https://github.com/rero/rero-ils/pull/1011) ([zannkukai](https://github.com/zannkukai))
- release: v0.9.0 [\#1009](https://github.com/rero/rero-ils/pull/1009) ([iGormilhit](https://github.com/iGormilhit))
- v0.9.0 translations [\#998](https://github.com/rero/rero-ils/pull/998) ([iGormilhit](https://github.com/iGormilhit))
- translations: add translations API [\#997](https://github.com/rero/rero-ils/pull/997) ([jma](https://github.com/jma))
- persons: link persons to source instead of MEF [\#996](https://github.com/rero/rero-ils/pull/996) ([rerowep](https://github.com/rerowep))
- documentation: add an actual README to the project [\#995](https://github.com/rero/rero-ils/pull/995) ([iGormilhit](https://github.com/iGormilhit))
- Permissions : Refactoring permissions usage [\#985](https://github.com/rero/rero-ils/pull/985) ([zannkukai](https://github.com/zannkukai))
- ebooks: fix holdings update when importing ebooks [\#984](https://github.com/rero/rero-ils/pull/984) ([rerowep](https://github.com/rerowep))
- US1305 data model illustrations colors physical details [\#980](https://github.com/rero/rero-ils/pull/980) ([rerowep](https://github.com/rerowep))
- celery: redis scheduler backend [\#974](https://github.com/rero/rero-ils/pull/974) ([rerowep](https://github.com/rerowep))
- patron: add blocking functionnality [\#902](https://github.com/rero/rero-ils/pull/902) ([blankoworld](https://github.com/blankoworld))
- tests: implement first tests with cypress [\#878](https://github.com/rero/rero-ils/pull/878) ([AoNoOokami](https://github.com/AoNoOokami))

## [v0.8.0](https://github.com/rero/rero-ils/tree/v0.8.0) (2020-05-05)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.7.0...v0.8.0)

**Implemented enhancements:**

- Use library email address when sending a notification [\#939](https://github.com/rero/rero-ils/issues/939)

**Closed issues:**

- persons does not appears in the autocomplete search input [\#964](https://github.com/rero/rero-ils/issues/964)
- pickup location is not updated in item detail view using Chrome [\#960](https://github.com/rero/rero-ils/issues/960)
- Ranking of patrons [\#934](https://github.com/rero/rero-ils/issues/934)
- Initial Update [\#923](https://github.com/rero/rero-ils/issues/923)
- Briew view display bug when quickly clicking from tab to tab [\#901](https://github.com/rero/rero-ils/issues/901)
- document : staff can't indicate an eISBN or an eISSN as identifier [\#895](https://github.com/rero/rero-ils/issues/895)
- Pickup name of location must be required [\#794](https://github.com/rero/rero-ils/issues/794)
- Autocomplete results not displayed, click in the input needed [\#788](https://github.com/rero/rero-ils/issues/788)
- Location URI are not filtered by library for a system librarian [\#697](https://github.com/rero/rero-ils/issues/697)
- display of qualifier for persons in RERO ILS [\#657](https://github.com/rero/rero-ils/issues/657)
- Changes of communication language for patrons are effective but not displayed [\#583](https://github.com/rero/rero-ils/issues/583)
- Jean-Paul II \(GND\) not in MEF anymore [\#555](https://github.com/rero/rero-ils/issues/555)
- Journal/giornale appears as "Città" in facet document type [\#529](https://github.com/rero/rero-ils/issues/529)

**Merged pull requests:**

- translation: update translations, improve schema [\#967](https://github.com/rero/rero-ils/pull/967) ([iGormilhit](https://github.com/iGormilhit))
- release: v0.8.0 [\#966](https://github.com/rero/rero-ils/pull/966) ([iGormilhit](https://github.com/iGormilhit))
- documentation: add dependencies in PR template [\#963](https://github.com/rero/rero-ils/pull/963) ([iGormilhit](https://github.com/iGormilhit))
- permission: fix organisation permission [\#957](https://github.com/rero/rero-ils/pull/957) ([zannkukai](https://github.com/zannkukai))
- publication pattern: create a manual prediction [\#952](https://github.com/rero/rero-ils/pull/952) ([jma](https://github.com/jma))
- notification: use pickup location email as sender [\#950](https://github.com/rero/rero-ils/pull/950) ([rerowep](https://github.com/rerowep))
- Us1293 doo invenio32 [\#949](https://github.com/rero/rero-ils/pull/949) ([jma](https://github.com/jma))
- test: fix external ones [\#946](https://github.com/rero/rero-ils/pull/946) ([blankoworld](https://github.com/blankoworld))
- test: fix run-test [\#942](https://github.com/rero/rero-ils/pull/942) ([rerowep](https://github.com/rerowep))
- Merge "Subscription" branch to dev [\#940](https://github.com/rero/rero-ils/pull/940) ([zannkukai](https://github.com/zannkukai))
- setup: fix ref. prob. on responsibilityStatement [\#938](https://github.com/rero/rero-ils/pull/938) ([blankoworld](https://github.com/blankoworld))
- loan: update request pickup location [\#935](https://github.com/rero/rero-ils/pull/935) ([AoNoOokami](https://github.com/AoNoOokami))
- notification: use responsibility statement [\#926](https://github.com/rero/rero-ils/pull/926) ([rerowep](https://github.com/rerowep))
- test: safety check [\#924](https://github.com/rero/rero-ils/pull/924) ([rerowep](https://github.com/rerowep))
- fault save ebook harvesting [\#922](https://github.com/rero/rero-ils/pull/922) ([rerowep](https://github.com/rerowep))
- location: add test to increase code coverage [\#919](https://github.com/rero/rero-ils/pull/919) ([zannkukai](https://github.com/zannkukai))
- Translate '/rero_ils/translations/messages.pot' in 'it' [\#912](https://github.com/rero/rero-ils/pull/912) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- permissions: update permission API and configuration [\#893](https://github.com/rero/rero-ils/pull/893) ([zannkukai](https://github.com/zannkukai))
- document: adapt serializer to filter by org in admin view [\#852](https://github.com/rero/rero-ils/pull/852) ([AoNoOokami](https://github.com/AoNoOokami))
- persons: display idref persons [\#845](https://github.com/rero/rero-ils/pull/845) ([rerowep](https://github.com/rerowep))

## [v0.7.0](https://github.com/rero/rero-ils/tree/v0.7.0) (2020-04-10)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.6.1...v0.7.0)

**Implemented enhancements:**

- Browsing during setup [\#869](https://github.com/rero/rero-ils/issues/869)
- Notification: responsibility statement instead of author [\#406](https://github.com/rero/rero-ils/issues/406)

**Closed issues:**

- Display original alphabet first [\#876](https://github.com/rero/rero-ils/issues/876)
- Action menu for fees [\#871](https://github.com/rero/rero-ils/issues/871)
- Bootstrap: attempt to install TGZ_FILE even if no option in command line [\#856](https://github.com/rero/rero-ils/issues/856)
- Creation of different record with same pid possible [\#850](https://github.com/rero/rero-ils/issues/850)
- Not possible to create some of the loan fixtures [\#838](https://github.com/rero/rero-ils/issues/838)
- Space after pickup location name [\#830](https://github.com/rero/rero-ils/issues/830)
- Flash message for checkin with fees, requests or transit [\#829](https://github.com/rero/rero-ils/issues/829)
- Alignment of checkins and checkouts infos [\#827](https://github.com/rero/rero-ils/issues/827)
- Validation message "Record Created with pid" [\#805](https://github.com/rero/rero-ils/issues/805)
- Focus set in the list of requests to validate [\#803](https://github.com/rero/rero-ils/issues/803)
- Item detailed view: missing circulation info [\#798](https://github.com/rero/rero-ils/issues/798)
- Patron to display in the checkin form [\#793](https://github.com/rero/rero-ils/issues/793)
- Authorisations [\#787](https://github.com/rero/rero-ils/issues/787)
- Location settings aren't explained in the editor and an online pickup location is possible [\#604](https://github.com/rero/rero-ils/issues/604)
- Protect the library custom editor [\#575](https://github.com/rero/rero-ils/issues/575)

**Merged pull requests:**

- Translate '/rero_ils/translations/messages.pot' in 'nl' [\#904](https://github.com/rero/rero-ils/pull/904) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- Translate '/rero_ils/translations/messages.pot' in 'es' [\#900](https://github.com/rero/rero-ils/pull/900) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- Translate '/rero_ils/translations/messages.pot' in 'it' [\#897](https://github.com/rero/rero-ils/pull/897) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- git: integrate US1232 into dev [\#896](https://github.com/rero/rero-ils/pull/896) ([reropag](https://github.com/reropag))
- Translate '/rero_ils/translations/messages.pot' in 'ar' [\#892](https://github.com/rero/rero-ils/pull/892) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- security: fix bleach ReDOS security breach [\#872](https://github.com/rero/rero-ils/pull/872) ([blankoworld](https://github.com/blankoworld))
- acquisition: cleanup useless functions of order lines resource [\#867](https://github.com/rero/rero-ils/pull/867) ([lauren-d](https://github.com/lauren-d))
- vulnerability: fix PyYaml CVE vulnerability [\#866](https://github.com/rero/rero-ils/pull/866) ([blankoworld](https://github.com/blankoworld))
- project: improve test on dates [\#863](https://github.com/rero/rero-ils/pull/863) ([blankoworld](https://github.com/blankoworld))
- serials: new items will not be attached to holdings of type serial [\#860](https://github.com/rero/rero-ils/pull/860) ([BadrAly](https://github.com/BadrAly))
- test: fix library opening timezone due date [\#859](https://github.com/rero/rero-ils/pull/859) ([blankoworld](https://github.com/blankoworld))
- data: fix location data problem [\#858](https://github.com/rero/rero-ils/pull/858) ([zannkukai](https://github.com/zannkukai))
- bootstrap: fix useless tgz file installation [\#857](https://github.com/rero/rero-ils/pull/857) ([blankoworld](https://github.com/blankoworld))
- security: fix bleach XSS security breach [\#854](https://github.com/rero/rero-ils/pull/854) ([blankoworld](https://github.com/blankoworld))
- document: fix cover image in public detailed view [\#848](https://github.com/rero/rero-ils/pull/848) ([AoNoOokami](https://github.com/AoNoOokami))
- tests: fix Zürich timezone problems [\#847](https://github.com/rero/rero-ils/pull/847) ([blankoworld](https://github.com/blankoworld))
- db: fix sequence indentifier [\#846](https://github.com/rero/rero-ils/pull/846) ([rerowep](https://github.com/rerowep))
- request: fix request made by a librarian [\#843](https://github.com/rero/rero-ils/pull/843) ([AoNoOokami](https://github.com/AoNoOokami))
- location: adapt JSON schema for pickup_name required if is_pickup [\#842](https://github.com/rero/rero-ils/pull/842) ([zannkukai](https://github.com/zannkukai))
- installation: fix python packages dependencies [\#841](https://github.com/rero/rero-ils/pull/841) ([jma](https://github.com/jma))
- tests: fix dependencies and security check [\#839](https://github.com/rero/rero-ils/pull/839) ([jma](https://github.com/jma))
- tests: fix problems with daylight saving time [\#836](https://github.com/rero/rero-ils/pull/836) ([blankoworld](https://github.com/blankoworld))
- requests: place a request for a patron by a librarian [\#835](https://github.com/rero/rero-ils/pull/835) ([BadrAly](https://github.com/BadrAly))
- monitoring: monitoring for DB and ES [\#833](https://github.com/rero/rero-ils/pull/833) ([rerowep](https://github.com/rerowep))
- circulation: return all applied actions after a checkin or checkout [\#824](https://github.com/rero/rero-ils/pull/824) ([BadrAly](https://github.com/BadrAly))
- Transform "Fees" to "PatronTransaction" data model [\#820](https://github.com/rero/rero-ils/pull/820) ([zannkukai](https://github.com/zannkukai))
- documentation: update INSTALL.rst [\#818](https://github.com/rero/rero-ils/pull/818) ([AoNoOokami](https://github.com/AoNoOokami))
- patron editor: add placeholders [\#815](https://github.com/rero/rero-ils/pull/815) ([AoNoOokami](https://github.com/AoNoOokami))
- public interface: improve patron request deletion [\#808](https://github.com/rero/rero-ils/pull/808) ([AoNoOokami](https://github.com/AoNoOokami))
- utils: $ref from pid [\#765](https://github.com/rero/rero-ils/pull/765) ([rerowep](https://github.com/rerowep))
- metadata: electronicLocator [\#761](https://github.com/rero/rero-ils/pull/761) ([rerowep](https://github.com/rerowep))
- documentation: Flask-Wiki integration [\#740](https://github.com/rero/rero-ils/pull/740) ([jma](https://github.com/jma))
- patron_transaction : Adapt PatronTransaction resource [\#736](https://github.com/rero/rero-ils/pull/736) ([zannkukai](https://github.com/zannkukai))
- acquisition: create invoice resource [\#729](https://github.com/rero/rero-ils/pull/729) ([lauren-d](https://github.com/lauren-d))
- documentation: update release notes and changelog [\#920](https://github.com/rero/rero-ils/pull/920) ([iGormilhit](https://github.com/iGormilhit))
- ui: move to rero-ils-ui v0.1.0 [\#915](https://github.com/rero/rero-ils/pull/915) ([jma](https://github.com/jma))
- location: correct schema to work well with formly [\#914](https://github.com/rero/rero-ils/pull/914) ([zannkukai](https://github.com/zannkukai))
- project: fix sqlalchemy last releases problems [\#910](https://github.com/rero/rero-ils/pull/910) ([blankoworld](https://github.com/blankoworld))
- translation: fix key source issues [\#909](https://github.com/rero/rero-ils/pull/909) ([iGormilhit](https://github.com/iGormilhit))
- Translate '/rero_ils/translations/messages.pot' in 'en' [\#908](https://github.com/rero/rero-ils/pull/908) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- fixture: recreation of documents for MEF [\#889](https://github.com/rero/rero-ils/pull/889) ([rerowep](https://github.com/rerowep))
- issues: trim item and patron barcodes [\#887](https://github.com/rero/rero-ils/pull/887) ([BadrAly](https://github.com/BadrAly))

## [v0.6.1](https://github.com/rero/rero-ils/tree/v0.6.1) (2020-03-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.6.0...v0.6.1)

**Implemented enhancements:**

- Helping examples to fill in the patron registration form [\#538](https://github.com/rero/rero-ils/issues/538)

**Closed issues:**

- Name of the patron who made the request [\#826](https://github.com/rero/rero-ils/issues/826)
- Adapt request to validate to the library switch [\#817](https://github.com/rero/rero-ils/issues/817)
- Placeholder in patron form [\#804](https://github.com/rero/rero-ils/issues/804)

**Merged pull requests:**

- release: v0.6.1 [\#825](https://github.com/rero/rero-ils/pull/825) ([jma](https://github.com/jma))
- ui: move to rero-ils-ui 0.0.12 [\#823](https://github.com/rero/rero-ils/pull/823) ([jma](https://github.com/jma))
- Translate '/rero_ils/translations/messages.pot' in 'nl' [\#814](https://github.com/rero/rero-ils/pull/814) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- release: update changes & release notes for v0.6.0 and v0.6.1 [\#812](https://github.com/rero/rero-ils/pull/812) ([iGormilhit](https://github.com/iGormilhit))
- cli: fix typo [\#811](https://github.com/rero/rero-ils/pull/811) ([lauren-d](https://github.com/lauren-d))

## [v0.6.0](https://github.com/rero/rero-ils/tree/v0.6.0) (2020-02-26)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.5.2...v0.6.0)

**Implemented enhancements:**

- Display Popup for a checkin operation if item are in transit [\#783](https://github.com/rero/rero-ils/issues/783)
- Better menus [\#483](https://github.com/rero/rero-ils/issues/483)
- Validation of Circulation policy settings [\#213](https://github.com/rero/rero-ils/issues/213)
- global Provider [\#106](https://github.com/rero/rero-ils/issues/106)
- print\(e\) [\#86](https://github.com/rero/rero-ils/issues/86)

**Closed issues:**

- Display of "No loan for the current patron" [\#799](https://github.com/rero/rero-ils/issues/799)
- Display action realised in checkin form [\#792](https://github.com/rero/rero-ils/issues/792)
- Message to be displayed as checking out an item requested by another patron [\#791](https://github.com/rero/rero-ils/issues/791)
- Circulation UI: missing space between first and last name [\#790](https://github.com/rero/rero-ils/issues/790)
- Circulation: trim barcode [\#789](https://github.com/rero/rero-ils/issues/789)
- Short fixture correction Wang \> Wang [\#695](https://github.com/rero/rero-ils/issues/695)
- Facets order should be consistent through global and organisations views [\#688](https://github.com/rero/rero-ils/issues/688)
- Flash messages should always start with a capitalized initial. [\#661](https://github.com/rero/rero-ils/issues/661)
- missing mapping in JSON files [\#649](https://github.com/rero/rero-ils/issues/649)
- Wrong french traduction of "System librarian" on the homepage of ils.test.rero.ch [\#646](https://github.com/rero/rero-ils/issues/646)
- Irma is not able to open the circulation policy editor [\#626](https://github.com/rero/rero-ils/issues/626)
- Circulation policy custom editor do not load patron types and item types settings [\#625](https://github.com/rero/rero-ils/issues/625)
- Item type with name "Standard" [\#624](https://github.com/rero/rero-ils/issues/624)
- Add locations to other libraries [\#622](https://github.com/rero/rero-ils/issues/622)
- Validation messages should be set in the form options [\#605](https://github.com/rero/rero-ils/issues/605)
- Attaching an item to an harvested ebook should not be possible [\#603](https://github.com/rero/rero-ils/issues/603)
- Indexing : Deleting 'mef_persons' cause 'index_not_found' exception [\#601](https://github.com/rero/rero-ils/issues/601)
- A librarian of organisation A is allowed to checkout an item of organisation B [\#600](https://github.com/rero/rero-ils/issues/600)
- Due date according to opening hours not working [\#599](https://github.com/rero/rero-ils/issues/599)
- New/edit patron required field validation [\#584](https://github.com/rero/rero-ils/issues/584)
- Missing translations: patron editor [\#572](https://github.com/rero/rero-ils/issues/572)
- Suppression of a document: no confirmation [\#552](https://github.com/rero/rero-ils/issues/552)
- Persons aren't filtered by views [\#550](https://github.com/rero/rero-ils/issues/550)
- Missing create button for the first record of a given resource [\#541](https://github.com/rero/rero-ils/issues/541)
- Missing space between the check boxes and the titles of the roles in the patron registration form [\#539](https://github.com/rero/rero-ils/issues/539)
- Wrong organisation when adding item or patron types [\#389](https://github.com/rero/rero-ils/issues/389)
- Authors facets does not appear on public search view [\#372](https://github.com/rero/rero-ils/issues/372)
- Search autocomplete in jinja detailed views. [\#242](https://github.com/rero/rero-ils/issues/242)
- Checkin of item with requests: in transit to wrong library [\#780](https://github.com/rero/rero-ils/issues/780)
- Select pickup locations instead of library name [\#777](https://github.com/rero/rero-ils/issues/777)
- Library code displayed in the holding [\#776](https://github.com/rero/rero-ils/issues/776)
- Requests to validate by library switching [\#775](https://github.com/rero/rero-ils/issues/775)
- Wrong locations proposed in the item editor [\#772](https://github.com/rero/rero-ils/issues/772)
- Impossible to create a user with role "librarian" [\#771](https://github.com/rero/rero-ils/issues/771)
- In transit to: destination not displayed [\#770](https://github.com/rero/rero-ils/issues/770)
- In transit to: display library name [\#769](https://github.com/rero/rero-ils/issues/769)

**Merged pull requests:**

- ui: move to rero-ils-ui 0.0.11 [\#809](https://github.com/rero/rero-ils/pull/809) ([jma](https://github.com/jma))
- isort: fix isort problems for two files [\#807](https://github.com/rero/rero-ils/pull/807) ([BadrAly](https://github.com/BadrAly))
- Translate '/rero_ils/translations/messages.pot' in 'es' [\#796](https://github.com/rero/rero-ils/pull/796) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- Translate '/rero_ils/translations/messages.pot' in 'ar' [\#785](https://github.com/rero/rero-ils/pull/785) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- data: correction on users data [\#781](https://github.com/rero/rero-ils/pull/781) ([zannkukai](https://github.com/zannkukai))
- items: fix automatic checkin return informations [\#774](https://github.com/rero/rero-ils/pull/774) ([zannkukai](https://github.com/zannkukai))
- Translate '/rero_ils/translations/messages.pot' in 'de' [\#763](https://github.com/rero/rero-ils/pull/763) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- translation: fix error with translation file [\#762](https://github.com/rero/rero-ils/pull/762) ([BadrAly](https://github.com/BadrAly))
- Translate '/rero_ils/translations/messages.pot' in 'es' [\#759](https://github.com/rero/rero-ils/pull/759) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- Translate '/rero_ils/translations/messages.pot' in 'en' [\#758](https://github.com/rero/rero-ils/pull/758) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- Translate '/rero_ils/translations/messages.pot' in 'fr' [\#757](https://github.com/rero/rero-ils/pull/757) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- public interface: request deletion by patron [\#756](https://github.com/rero/rero-ils/pull/756) ([AoNoOokami](https://github.com/AoNoOokami))
- Translate '/rero_ils/translations/messages.pot' in 'es' [\#750](https://github.com/rero/rero-ils/pull/750) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- Translate '/rero_ils/translations/messages.pot' in 'en' [\#748](https://github.com/rero/rero-ils/pull/748) ([transifex-integration[bot]](https://github.com/apps/transifex-integration))
- tests: fix travis failed with werkzeug==1.0.0 [\#747](https://github.com/rero/rero-ils/pull/747) ([jma](https://github.com/jma))
- documentation: complete authors page [\#745](https://github.com/rero/rero-ils/pull/745) ([blankoworld](https://github.com/blankoworld))
- items: can request api for an item [\#742](https://github.com/rero/rero-ils/pull/742) ([BadrAly](https://github.com/BadrAly))
- acq_account: disable account deletion when it has orders linked to it. [\#737](https://github.com/rero/rero-ils/pull/737) ([BadrAly](https://github.com/BadrAly))
- loans: fix problem when api returns an invalid checkout loan period [\#735](https://github.com/rero/rero-ils/pull/735) ([BadrAly](https://github.com/BadrAly))
- improve bnf import [\#733](https://github.com/rero/rero-ils/pull/733) ([rerowep](https://github.com/rerowep))
- config: add default sort on resources [\#731](https://github.com/rero/rero-ils/pull/731) ([Garfield-fr](https://github.com/Garfield-fr))
- item: add field location on form configuration [\#727](https://github.com/rero/rero-ils/pull/727) ([Garfield-fr](https://github.com/Garfield-fr))
- ui: Search input takes now all the header area [\#724](https://github.com/rero/rero-ils/pull/724) ([blankoworld](https://github.com/blankoworld))
- doc: create reroils resource diagram to show relations [\#722](https://github.com/rero/rero-ils/pull/722) ([BadrAly](https://github.com/BadrAly))
- data: preload persons and export [\#721](https://github.com/rero/rero-ils/pull/721) ([rerowep](https://github.com/rerowep))
- acquisition: link order line to a document [\#719](https://github.com/rero/rero-ils/pull/719) ([lauren-d](https://github.com/lauren-d))
- patron_transaction: create new resource json and mapping. [\#716](https://github.com/rero/rero-ils/pull/716) ([BadrAly](https://github.com/BadrAly))
- person: atomic persons creation and indexation [\#715](https://github.com/rero/rero-ils/pull/715) ([rerowep](https://github.com/rerowep))
- US813 [\#714](https://github.com/rero/rero-ils/pull/714) ([BadrAly](https://github.com/BadrAly))
- indexer: fix person indexing [\#711](https://github.com/rero/rero-ils/pull/711) ([rerowep](https://github.com/rerowep))
- Acquisition [\#709](https://github.com/rero/rero-ils/pull/709) ([iGormilhit](https://github.com/iGormilhit))
- ui: display a different logo/color for each orga. [\#706](https://github.com/rero/rero-ils/pull/706) ([blankoworld](https://github.com/blankoworld))
- ES: fix mapping [\#705](https://github.com/rero/rero-ils/pull/705) ([rerowep](https://github.com/rerowep))
- tests: fix run-test [\#702](https://github.com/rero/rero-ils/pull/702) ([rerowep](https://github.com/rerowep))
- deployment: adaptions for rero-ils-ui [\#700](https://github.com/rero/rero-ils/pull/700) ([rerowep](https://github.com/rerowep))
- setup: speed up and clean improvements [\#699](https://github.com/rero/rero-ils/pull/699) ([blankoworld](https://github.com/blankoworld))
- editor: move to ngx-formly [\#690](https://github.com/rero/rero-ils/pull/690) ([jma](https://github.com/jma))
- loans: improve due date timezone consideration [\#684](https://github.com/rero/rero-ils/pull/684) ([blankoworld](https://github.com/blankoworld))
- libraries: add sort by name configuration [\#681](https://github.com/rero/rero-ils/pull/681) ([Garfield-fr](https://github.com/Garfield-fr))
- cli: fixture pid dependency test with config file [\#679](https://github.com/rero/rero-ils/pull/679) ([rerowep](https://github.com/rerowep))
- scripts: fix objects indexation [\#678](https://github.com/rero/rero-ils/pull/678) ([blankoworld](https://github.com/blankoworld))
- person: filter by view … [\#676](https://github.com/rero/rero-ils/pull/676) ([AoNoOokami](https://github.com/AoNoOokami))
- filter persons view [\#674](https://github.com/rero/rero-ils/pull/674) ([rerowep](https://github.com/rerowep))
- circulation policy: ignore settings when deleting a policy [\#672](https://github.com/rero/rero-ils/pull/672) ([BadrAly](https://github.com/BadrAly))
- cli: pid fixture dependencies [\#667](https://github.com/rero/rero-ils/pull/667) ([rerowep](https://github.com/rerowep))
- translation: fix patron form editor translation problem [\#666](https://github.com/rero/rero-ils/pull/666) ([zannkukai](https://github.com/zannkukai))
- data: rewrite provisionActivity field [\#663](https://github.com/rero/rero-ils/pull/663) ([rerowep](https://github.com/rerowep))
- ui: add switch to professional view [\#662](https://github.com/rero/rero-ils/pull/662) ([AoNoOokami](https://github.com/AoNoOokami))
- serializer: remove \_settings key on aggregations [\#660](https://github.com/rero/rero-ils/pull/660) ([Garfield-fr](https://github.com/Garfield-fr))
- 1182 - improve perf with MEF [\#659](https://github.com/rero/rero-ils/pull/659) ([blankoworld](https://github.com/blankoworld))
- deployment: fix pipenv version [\#658](https://github.com/rero/rero-ils/pull/658) ([rerowep](https://github.com/rerowep))
- translation: edition & responsability [\#656](https://github.com/rero/rero-ils/pull/656) ([rerowep](https://github.com/rerowep))
- travis: fix errors [\#655](https://github.com/rero/rero-ils/pull/655) ([rerowep](https://github.com/rerowep))
- fixtures: change library opening hours for organisation 3 [\#654](https://github.com/rero/rero-ils/pull/654) ([Garfield-fr](https://github.com/Garfield-fr))
- Us986 admin [\#652](https://github.com/rero/rero-ils/pull/652) ([jma](https://github.com/jma))
- data model: implement edition statement transformation [\#651](https://github.com/rero/rero-ils/pull/651) ([rerowep](https://github.com/rerowep))
- ui: correct frontpage typo [\#647](https://github.com/rero/rero-ils/pull/647) ([AoNoOokami](https://github.com/AoNoOokami))
- frontend: remove admin actions [\#645](https://github.com/rero/rero-ils/pull/645) ([Garfield-fr](https://github.com/Garfield-fr))
- cli: add new translate command [\#643](https://github.com/rero/rero-ils/pull/643) ([rerowep](https://github.com/rerowep))
- tests: improve test coverage [\#640](https://github.com/rero/rero-ils/pull/640) ([rerowep](https://github.com/rerowep))
- template: update pr template [\#638](https://github.com/rero/rero-ils/pull/638) ([AoNoOokami](https://github.com/AoNoOokami))
- setup: lazy creation of records [\#635](https://github.com/rero/rero-ils/pull/635) ([rerowep](https://github.com/rerowep))
- items: create items dump functionality [\#634](https://github.com/rero/rero-ils/pull/634) ([BadrAly](https://github.com/BadrAly))
- fix: correct circulation policy [\#633](https://github.com/rero/rero-ils/pull/633) ([AoNoOokami](https://github.com/AoNoOokami))
- permissions: allow read access to holding and items for all users [\#632](https://github.com/rero/rero-ils/pull/632) ([BadrAly](https://github.com/BadrAly))
- documents: fix document suppression problems [\#631](https://github.com/rero/rero-ils/pull/631) ([zannkukai](https://github.com/zannkukai))
- ebooks: fix ebooks dojson [\#628](https://github.com/rero/rero-ils/pull/628) ([rerowep](https://github.com/rerowep))
- data: Adds dump for documents [\#618](https://github.com/rero/rero-ils/pull/618) ([rerowep](https://github.com/rerowep))
- fix: loan and items [\#613](https://github.com/rero/rero-ils/pull/613) ([rerowep](https://github.com/rerowep))
- renewals: add renew buttons for patrons checked-out items [\#610](https://github.com/rero/rero-ils/pull/610) ([BadrAly](https://github.com/BadrAly))
- scripts: add info message coloration [\#564](https://github.com/rero/rero-ils/pull/564) ([blankoworld](https://github.com/blankoworld))
- circulation: fix some loan scenarios [\#806](https://github.com/rero/rero-ils/pull/806) ([BadrAly](https://github.com/BadrAly))
- circulation: fix loan after a checkin of a validated request [\#795](https://github.com/rero/rero-ils/pull/795) ([BadrAly](https://github.com/BadrAly))
- circulation: fix item status after a check-in [\#782](https://github.com/rero/rero-ils/pull/782) ([BadrAly](https://github.com/BadrAly))
- documents: Add pickup location names for the item request button [\#779](https://github.com/rero/rero-ils/pull/779) ([zannkukai](https://github.com/zannkukai))
- ui: display library name instead of code [\#778](https://github.com/rero/rero-ils/pull/778) ([jma](https://github.com/jma))
- security: authorize unsafe-eval param on script-src [\#773](https://github.com/rero/rero-ils/pull/773) ([Garfield-fr](https://github.com/Garfield-fr))
- ebooks: fix ebook import indexing [\#768](https://github.com/rero/rero-ils/pull/768) ([rerowep](https://github.com/rerowep))
- config: allow loading external script [\#767](https://github.com/rero/rero-ils/pull/767) ([Garfield-fr](https://github.com/Garfield-fr))
- config: allow loading inline image in the security configuration [\#766](https://github.com/rero/rero-ils/pull/766) ([Garfield-fr](https://github.com/Garfield-fr))
- release: v0.6.0 [\#764](https://github.com/rero/rero-ils/pull/764) ([iGormilhit](https://github.com/iGormilhit))
- permissions: update and delete permissions api for records [\#760](https://github.com/rero/rero-ils/pull/760) ([BadrAly](https://github.com/BadrAly))
- documents: update schemas about abstract field [\#754](https://github.com/rero/rero-ils/pull/754) ([zannkukai](https://github.com/zannkukai))
- ui: move to rero-ils-ui@0.0.10 [\#752](https://github.com/rero/rero-ils/pull/752) ([jma](https://github.com/jma))
- circulation: correct pickup location for actions [\#749](https://github.com/rero/rero-ils/pull/749) ([AoNoOokami](https://github.com/AoNoOokami))
- data model: fix jsonschema for the editor [\#746](https://github.com/rero/rero-ils/pull/746) ([jma](https://github.com/jma))
- homepage: add homepage informations for pilot instance [\#744](https://github.com/rero/rero-ils/pull/744) ([Garfield-fr](https://github.com/Garfield-fr))
- ES: fix listeners [\#738](https://github.com/rero/rero-ils/pull/738) ([rerowep](https://github.com/rerowep))
- patrons: display checkout history for patron [\#720](https://github.com/rero/rero-ils/pull/720) ([BadrAly](https://github.com/BadrAly))

## [v0.5.2](https://github.com/rero/rero-ils/tree/v0.5.2) (2019-11-13)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.5.1...v0.5.2)

**Closed issues:**

- Requesting an item from another organisation should not be possible [\#619](https://github.com/rero/rero-ils/issues/619)
- Document editor: if all authors are removed from the form, then it's not possible to add an author [\#609](https://github.com/rero/rero-ils/issues/609)
- Patron creation by a librarian: reset password link never works [\#608](https://github.com/rero/rero-ils/issues/608)
- Import document from BnF not working [\#607](https://github.com/rero/rero-ils/issues/607)
- Render a document detailed view with document even if there's a library without pickup location in the organisation [\#598](https://github.com/rero/rero-ils/issues/598)
- "Non extendable" not translated in notification [\#571](https://github.com/rero/rero-ils/issues/571)

**Merged pull requests:**

- dojson: fix provisionActivity unimarc transformation [\#623](https://github.com/rero/rero-ils/pull/623) ([jma](https://github.com/jma))
- Workshop Issues Fixing [\#614](https://github.com/rero/rero-ils/pull/614) ([jma](https://github.com/jma))

## [v0.5.1](https://github.com/rero/rero-ils/tree/v0.5.1) (2019-11-05)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.5.0...v0.5.1)

**Implemented enhancements:**

- Flash message: bring user at top of the page [\#232](https://github.com/rero/rero-ils/issues/232)
- Renewal date [\#231](https://github.com/rero/rero-ils/issues/231)

**Closed issues:**

- Librarian can edit items from other libraries [\#574](https://github.com/rero/rero-ils/issues/574)
- "online" item type in fixture [\#573](https://github.com/rero/rero-ils/issues/573)
- Not possible to add or edit a location if field is_online is not checked [\#562](https://github.com/rero/rero-ils/issues/562)
- Fees: API returns 0 records [\#560](https://github.com/rero/rero-ils/issues/560)
- Editor: qualifier vs. note [\#557](https://github.com/rero/rero-ils/issues/557)
- Document editor: save button disabled [\#556](https://github.com/rero/rero-ils/issues/556)
- Facet author not always displayed \(in Firefox\) [\#554](https://github.com/rero/rero-ils/issues/554)
- Person page: no links to documents in organisation views [\#553](https://github.com/rero/rero-ils/issues/553)
- Increase size of result set during API calls [\#405](https://github.com/rero/rero-ils/issues/405)
- Translation "The item has been requested" [\#404](https://github.com/rero/rero-ils/issues/404)

**Merged pull requests:**

- documentation: update changes and release notes [\#596](https://github.com/rero/rero-ils/pull/596) ([iGormilhit](https://github.com/iGormilhit))
- translations: update missing translations [\#594](https://github.com/rero/rero-ils/pull/594) ([jma](https://github.com/jma))
- ui: fix typeahead unexpected behaviour [\#593](https://github.com/rero/rero-ils/pull/593) ([jma](https://github.com/jma))
- editor: fix location editor button validation [\#592](https://github.com/rero/rero-ils/pull/592) ([lauren-d](https://github.com/lauren-d))
- translation: fix user message when an item is requested [\#591](https://github.com/rero/rero-ils/pull/591) ([zannkukai](https://github.com/zannkukai))
- editor: fix editor button validation [\#590](https://github.com/rero/rero-ils/pull/590) ([lauren-d](https://github.com/lauren-d))
- persons: fix filter to get documents in organisation views [\#589](https://github.com/rero/rero-ils/pull/589) ([benerken](https://github.com/benerken))
- fees: add organisation search filter [\#588](https://github.com/rero/rero-ils/pull/588) ([lauren-d](https://github.com/lauren-d))
- ui: fix flash messages position [\#587](https://github.com/rero/rero-ils/pull/587) ([zannkukai](https://github.com/zannkukai))
- fixtures: update third organisation circulation policy [\#586](https://github.com/rero/rero-ils/pull/586) ([iGormilhit](https://github.com/iGormilhit))
- ui: adapt frontpage for mobile devices [\#585](https://github.com/rero/rero-ils/pull/585) ([AoNoOokami](https://github.com/AoNoOokami))
- github: add new info on github issue template [\#581](https://github.com/rero/rero-ils/pull/581) ([blankoworld](https://github.com/blankoworld))
- items: fix online locations status [\#580](https://github.com/rero/rero-ils/pull/580) ([zannkukai](https://github.com/zannkukai))
- translation: correct organisation translation [\#578](https://github.com/rero/rero-ils/pull/578) ([AoNoOokami](https://github.com/AoNoOokami))
- ui: fix global homepage [\#570](https://github.com/rero/rero-ils/pull/570) ([AoNoOokami](https://github.com/AoNoOokami))
- ui: add a new URL to change the language [\#569](https://github.com/rero/rero-ils/pull/569) ([jma](https://github.com/jma))
- permissions: disable edit and delete buttons for librarians [\#566](https://github.com/rero/rero-ils/pull/566) ([BadrAly](https://github.com/BadrAly))
- fixtures: reset sequence to correct value after loading records [\#561](https://github.com/rero/rero-ils/pull/561) ([BadrAly](https://github.com/BadrAly))

## [v0.5.0](https://github.com/rero/rero-ils/tree/v0.5.0) (2019-10-23)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.4.0...v0.5.0)

**Closed issues:**

- database sequences are not updated after executing script/setup [\#563](https://github.com/rero/rero-ils/issues/563)
- JSON export not working [\#547](https://github.com/rero/rero-ils/issues/547)
- Wrong orgnisation translation in the item type editor [\#540](https://github.com/rero/rero-ils/issues/540)
- Internal server error when displaying record [\#501](https://github.com/rero/rero-ils/issues/501)
- A librarian should not be able to edit libraries he/she's not affiliated to. [\#488](https://github.com/rero/rero-ils/issues/488)
- 2 homepages for global view [\#475](https://github.com/rero/rero-ils/issues/475)
- Links to items and documents from circulation UI [\#446](https://github.com/rero/rero-ils/issues/446)
- Check the responsiveness of the front page [\#381](https://github.com/rero/rero-ils/issues/381)
- Wrong availability for item_type "no checkout" [\#209](https://github.com/rero/rero-ils/issues/209)
- Removing the barcode from a patron leads to an error after "Submit" action [\#37](https://github.com/rero/rero-ils/issues/37)

**Merged pull requests:**

- ils: translates v0.5.0 strings [\#567](https://github.com/rero/rero-ils/pull/567) ([iGormilhit](https://github.com/iGormilhit))
- documentation: fill in changes and release files [\#565](https://github.com/rero/rero-ils/pull/565) ([iGormilhit](https://github.com/iGormilhit))
- document: fix json export [\#548](https://github.com/rero/rero-ils/pull/548) ([Garfield-fr](https://github.com/Garfield-fr))
- fixtures: add data for a third organisation [\#543](https://github.com/rero/rero-ils/pull/543) ([iGormilhit](https://github.com/iGormilhit))
- US965: Holdings/items for ebooks [\#537](https://github.com/rero/rero-ils/pull/537) ([Garfield-fr](https://github.com/Garfield-fr))
- \#1021 - refactoring: delete unused imports [\#536](https://github.com/rero/rero-ils/pull/536) ([blankoworld](https://github.com/blankoworld))
- docker: update elasticsearch and kibana to version 6.6.2 [\#534](https://github.com/rero/rero-ils/pull/534) ([Garfield-fr](https://github.com/Garfield-fr))
- circulation : fix checkin of item that should go in transit [\#533](https://github.com/rero/rero-ils/pull/533) ([lauren-d](https://github.com/lauren-d))
- US696: overdue fees [\#530](https://github.com/rero/rero-ils/pull/530) ([BadrAly](https://github.com/BadrAly))
- \#971 - ui: display git commit hash on frontpage [\#524](https://github.com/rero/rero-ils/pull/524) ([blankoworld](https://github.com/blankoworld))
- \#1027 - item availability instead of status [\#523](https://github.com/rero/rero-ils/pull/523) ([blankoworld](https://github.com/blankoworld))
- circ_policies ui: increase API size limit [\#509](https://github.com/rero/rero-ils/pull/509) ([zannkukai](https://github.com/zannkukai))
- \#1019 - Refactoring units testing api calls [\#497](https://github.com/rero/rero-ils/pull/497) ([blankoworld](https://github.com/blankoworld))
- Publication statement view [\#494](https://github.com/rero/rero-ils/pull/494) ([AoNoOokami](https://github.com/AoNoOokami))

## [v0.4.0](https://github.com/rero/rero-ils/tree/v0.4.0) (2019-09-30)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.3.1...v0.4.0)

**Implemented enhancements:**

- Checkin/checkout tab top text [\#366](https://github.com/rero/rero-ils/issues/366)

**Closed issues:**

- Thumbnails detail view [\#495](https://github.com/rero/rero-ils/issues/495)
- Two loans instead of one [\#484](https://github.com/rero/rero-ils/issues/484)
- Checkin of item that should go in transit [\#462](https://github.com/rero/rero-ils/issues/462)
- Mousehover on "Delete", when the item cannot be deleted [\#447](https://github.com/rero/rero-ils/issues/447)
- Availability light in views [\#445](https://github.com/rero/rero-ils/issues/445)
- Detailed view: field "Notes" is displayed with no content [\#437](https://github.com/rero/rero-ils/issues/437)
- Checkout for the end of a day \(23h59\) [\#417](https://github.com/rero/rero-ils/issues/417)
- Merge public and professional document search views. [\#383](https://github.com/rero/rero-ils/issues/383)
- Improve test and test coverage [\#380](https://github.com/rero/rero-ils/issues/380)
- Upgrade to the latest version of invenio-circulation [\#379](https://github.com/rero/rero-ils/issues/379)
- Circulation UI: items & patrons of other organisation [\#377](https://github.com/rero/rero-ils/issues/377)
- Change license headers [\#374](https://github.com/rero/rero-ils/issues/374)
- Fix circ policies editor [\#363](https://github.com/rero/rero-ils/issues/363)
- Display of "My account" [\#225](https://github.com/rero/rero-ils/issues/225)
- UX of date exceptions [\#223](https://github.com/rero/rero-ils/issues/223)
- \[angular\] Handle Error if http client doesn't response [\#167](https://github.com/rero/rero-ils/issues/167)

**Merged pull requests:**

- data: new data files for MEF [\#535](https://github.com/rero/rero-ils/pull/535) ([rerowep](https://github.com/rerowep))
- form options \(for ebook\): item type and location for online status [\#532](https://github.com/rero/rero-ils/pull/532) ([Garfield-fr](https://github.com/Garfield-fr))
- editor: fix submit button with async validator [\#528](https://github.com/rero/rero-ils/pull/528) ([jma](https://github.com/jma))
- US931 data model publication statement [\#526](https://github.com/rero/rero-ils/pull/526) ([rerowep](https://github.com/rerowep))
- documents: fix language [\#522](https://github.com/rero/rero-ils/pull/522) ([Garfield-fr](https://github.com/Garfield-fr))
- ui: fix front page responsiveness \#381 [\#520](https://github.com/rero/rero-ils/pull/520) ([AoNoOokami](https://github.com/AoNoOokami))
- schema: make the name for publisher optional [\#518](https://github.com/rero/rero-ils/pull/518) ([jma](https://github.com/jma))
- documentation: add a default issue template [\#516](https://github.com/rero/rero-ils/pull/516) ([iGormilhit](https://github.com/iGormilhit))
- tests: fix external tests after availability implementation [\#515](https://github.com/rero/rero-ils/pull/515) ([BadrAly](https://github.com/BadrAly))
- circulation : fix checkin of item that should go in transit [\#512](https://github.com/rero/rero-ils/pull/512) ([benerken](https://github.com/benerken))
- document: fix default icon thumbnail on fullview [\#510](https://github.com/rero/rero-ils/pull/510) ([Garfield-fr](https://github.com/Garfield-fr))
- scripts: wrong command in server script [\#508](https://github.com/rero/rero-ils/pull/508) ([blankoworld](https://github.com/blankoworld))
- libraries: fix start date of reroils fixtures [\#507](https://github.com/rero/rero-ils/pull/507) ([BadrAly](https://github.com/BadrAly))
- \#1036 - bootstrap: delete useless virtualenv [\#506](https://github.com/rero/rero-ils/pull/506) ([blankoworld](https://github.com/blankoworld))
- US911 cataloging [\#504](https://github.com/rero/rero-ils/pull/504) ([jma](https://github.com/jma))
- holdings: display holdings records [\#499](https://github.com/rero/rero-ils/pull/499) ([BadrAly](https://github.com/BadrAly))
- circulation : fix issue two loans instead of one [\#496](https://github.com/rero/rero-ils/pull/496) ([benerken](https://github.com/benerken))
- validate json file with schema [\#493](https://github.com/rero/rero-ils/pull/493) ([rerowep](https://github.com/rerowep))
- US838: display record availability [\#491](https://github.com/rero/rero-ils/pull/491) ([BadrAly](https://github.com/BadrAly))
- \#1011 fix unittest fixtures [\#487](https://github.com/rero/rero-ils/pull/487) ([blankoworld](https://github.com/blankoworld))
- installation: fix bootstrap script to use npm 6 instead of local one [\#481](https://github.com/rero/rero-ils/pull/481) ([blankoworld](https://github.com/blankoworld))
- circulation_ui: add error logs for item API [\#479](https://github.com/rero/rero-ils/pull/479) ([zannkukai](https://github.com/zannkukai))
- document detailed view: fix missing message on item delete button [\#477](https://github.com/rero/rero-ils/pull/477) ([zannkukai](https://github.com/zannkukai))
- fix user initials view [\#476](https://github.com/rero/rero-ils/pull/476) ([rerowep](https://github.com/rerowep))
- fixtures: generate new files [\#472](https://github.com/rero/rero-ils/pull/472) ([BadrAly](https://github.com/BadrAly))
- global: standardize timezone [\#471](https://github.com/rero/rero-ils/pull/471) ([BadrAly](https://github.com/BadrAly))
- data_model: implement copyright date transformation [\#470](https://github.com/rero/rero-ils/pull/470) ([reropag](https://github.com/reropag))
- circulation ui: check if item or patron is in same organisation [\#469](https://github.com/rero/rero-ils/pull/469) ([jma](https://github.com/jma))
- circulation ui: enhancement on the text of tab \(checkin/checkout\) [\#465](https://github.com/rero/rero-ils/pull/465) ([Garfield-fr](https://github.com/Garfield-fr))
- libraries date exceptions: fix bug on repeat button [\#463](https://github.com/rero/rero-ils/pull/463) ([Garfield-fr](https://github.com/Garfield-fr))
- circulation: holdings level adaptation [\#461](https://github.com/rero/rero-ils/pull/461) ([BadrAly](https://github.com/BadrAly))
- US716 holdings level [\#458](https://github.com/rero/rero-ils/pull/458) ([BadrAly](https://github.com/BadrAly))
- oaiharvesting: bulk indexing of oai records [\#456](https://github.com/rero/rero-ils/pull/456) ([rerowep](https://github.com/rerowep))
- tests: test correct licenses in files [\#451](https://github.com/rero/rero-ils/pull/451) ([rerowep](https://github.com/rerowep))
- admin: Wrong organisation on select menu [\#448](https://github.com/rero/rero-ils/pull/448) ([Garfield-fr](https://github.com/Garfield-fr))
- item: fix display of the buttons [\#444](https://github.com/rero/rero-ils/pull/444) ([Garfield-fr](https://github.com/Garfield-fr))
- document: fix notes field [\#441](https://github.com/rero/rero-ils/pull/441) ([Garfield-fr](https://github.com/Garfield-fr))

## [v0.3.1](https://github.com/rero/rero-ils/tree/v0.3.1) (2019-08-26)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.3.0...v0.3.1)

**Merged pull requests:**

- translation: fix missing translated strings [\#459](https://github.com/rero/rero-ils/pull/459) ([iGormilhit](https://github.com/iGormilhit))

## [v0.3.0](https://github.com/rero/rero-ils/tree/v0.3.0) (2019-08-22)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.2.3...v0.3.0)

**Implemented enhancements:**

- Should ebooks records be editable ? [\#89](https://github.com/rero/rero-ils/issues/89)

**Closed issues:**

- Layout of confirmation message when deleting an item [\#407](https://github.com/rero/rero-ils/issues/407)
- Edit item button in professional document search view always visible [\#390](https://github.com/rero/rero-ils/issues/390)
- Search with AND operator does not work as expected. [\#384](https://github.com/rero/rero-ils/issues/384)
- Transaction library instead of item library [\#378](https://github.com/rero/rero-ils/issues/378)
- Search in various fields [\#369](https://github.com/rero/rero-ils/issues/369)
- gnd_pid / pid [\#352](https://github.com/rero/rero-ils/issues/352)
- \[editor\] location name selector in the item editor [\#348](https://github.com/rero/rero-ils/issues/348)
- Due date in a check-out does not consider closed days introduced in exceptions [\#263](https://github.com/rero/rero-ils/issues/263)

**Merged pull requests:**

- translations: translate v0.3.0 release strings [\#453](https://github.com/rero/rero-ils/pull/453) ([iGormilhit](https://github.com/iGormilhit))
- circulation ui: view code on document and item link [\#452](https://github.com/rero/rero-ils/pull/452) ([Garfield-fr](https://github.com/Garfield-fr))
- tests: fix dependencies on travis [\#450](https://github.com/rero/rero-ils/pull/450) ([jma](https://github.com/jma))
- circulation: due date hours set to end of day [\#449](https://github.com/rero/rero-ils/pull/449) ([Garfield-fr](https://github.com/Garfield-fr))
- notifications: url of the account of the notified patron [\#439](https://github.com/rero/rero-ils/pull/439) ([BadrAly](https://github.com/BadrAly))
- ui: facet language translation [\#438](https://github.com/rero/rero-ils/pull/438) ([Garfield-fr](https://github.com/Garfield-fr))
- circulation: upgrade to invenio-circulation v1.0.0a16 [\#436](https://github.com/rero/rero-ils/pull/436) ([reropag](https://github.com/reropag))
- license: move from GPLv2 to AGPLv3 [\#433](https://github.com/rero/rero-ils/pull/433) ([iGormilhit](https://github.com/iGormilhit))
- data model: language, identifiedBy [\#430](https://github.com/rero/rero-ils/pull/430) ([BadrAly](https://github.com/BadrAly))
- cli: replaces invenio records by invenio fixtures [\#421](https://github.com/rero/rero-ils/pull/421) ([BadrAly](https://github.com/BadrAly))
- ui: Implement global and organisations view [\#419](https://github.com/rero/rero-ils/pull/419) ([Garfield-fr](https://github.com/Garfield-fr))
- ui: fix bad alignment in delete item modal header [\#413](https://github.com/rero/rero-ils/pull/413) ([jma](https://github.com/jma))
- security: update to invenio version 3.1.1 [\#412](https://github.com/rero/rero-ils/pull/412) ([rerowep](https://github.com/rerowep))
- circulation: upgrade to invenio circulation v1.0.0a14 [\#410](https://github.com/rero/rero-ils/pull/410) ([BadrAly](https://github.com/BadrAly))
- indexation class: add indexation property to IlsRecord [\#409](https://github.com/rero/rero-ils/pull/409) ([rerowep](https://github.com/rerowep))
- tests: workaround when bnf service is down [\#403](https://github.com/rero/rero-ils/pull/403) ([BadrAly](https://github.com/BadrAly))
- documentation: update INSTALL.rst [\#402](https://github.com/rero/rero-ils/pull/402) ([vrabe](https://github.com/vrabe))
- search: Replace AND default operator by OR. [\#401](https://github.com/rero/rero-ils/pull/401) ([Garfield-fr](https://github.com/Garfield-fr))
- documentation: add an issue template [\#386](https://github.com/rero/rero-ils/pull/386) ([iGormilhit](https://github.com/iGormilhit))
- documentation: rewrite bad syntax in docstrings [\#382](https://github.com/rero/rero-ils/pull/382) ([iGormilhit](https://github.com/iGormilhit))
- circulation: improve circulation dates [\#375](https://github.com/rero/rero-ils/pull/375) ([BadrAly](https://github.com/BadrAly))
- facets: expand facet items by link [\#364](https://github.com/rero/rero-ils/pull/364) ([Garfield-fr](https://github.com/Garfield-fr))
- notification: create notification templates [\#350](https://github.com/rero/rero-ils/pull/350) ([BadrAly](https://github.com/BadrAly))
- notifications: split notifications es and creations tests. [\#346](https://github.com/rero/rero-ils/pull/346) ([BadrAly](https://github.com/BadrAly))

## [v0.2.3](https://github.com/rero/rero-ils/tree/v0.2.3) (2019-07-03)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.2.2...v0.2.3)

**Closed issues:**

- TypeError: 'NoneType' object is not iterable [\#367](https://github.com/rero/rero-ils/issues/367)
- Fixtures: write a better and faster way to create circulation transactions [\#254](https://github.com/rero/rero-ils/issues/254)

**Merged pull requests:**

- fixtures: fix dojson publishers conversion \(3rd time\) [\#373](https://github.com/rero/rero-ils/pull/373) ([iGormilhit](https://github.com/iGormilhit))

## [v0.2.2](https://github.com/rero/rero-ils/tree/v0.2.2) (2019-07-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.2.1...v0.2.2)

**Closed issues:**

- Wrong patron displayed when checking in a requested item [\#357](https://github.com/rero/rero-ils/issues/357)
- MultipleLoansOnItemError [\#355](https://github.com/rero/rero-ils/issues/355)

**Merged pull requests:**

- document: Publisher format [\#371](https://github.com/rero/rero-ils/pull/371) ([sebdeleze](https://github.com/sebdeleze))

## [v0.2.1](https://github.com/rero/rero-ils/tree/v0.2.1) (2019-07-01)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.2.0...v0.2.1)

**Implemented enhancements:**

- Facets: add a "more" link or button. [\#87](https://github.com/rero/rero-ils/issues/87)

**Closed issues:**

- Unnecessary links on ebooks frontpage [\#353](https://github.com/rero/rero-ils/issues/353)
- Space missing in toast message \(only IT and DE\) [\#273](https://github.com/rero/rero-ils/issues/273)
- Patron search doesn't work as expected [\#229](https://github.com/rero/rero-ils/issues/229)

**Merged pull requests:**

- fixture: fix transformation with no publishers [\#368](https://github.com/rero/rero-ils/pull/368) ([iGormilhit](https://github.com/iGormilhit))

## [v0.2.0](https://github.com/rero/rero-ils/tree/v0.2.0) (2019-06-27)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a22...v0.2.0)

**Implemented enhancements:**

- Number of occurrences is wrong in facet "status" [\#10](https://github.com/rero/rero-ils/issues/10)

**Security fixes:**

- Delete on record: check during delete [\#145](https://github.com/rero/rero-ils/issues/145)

**Closed issues:**

- \[UI\] Languages selector [\#349](https://github.com/rero/rero-ils/issues/349)
- Opening hours editor page has to be refreshed to display changes [\#337](https://github.com/rero/rero-ils/issues/337)
- Item location not populated in item editor [\#217](https://github.com/rero/rero-ils/issues/217)
- Upper and lower case, singular and plural forms [\#119](https://github.com/rero/rero-ils/issues/119)
- Title missing in e-mail sent to patron [\#52](https://github.com/rero/rero-ils/issues/52)

**Merged pull requests:**

- release v0.2.0 [\#362](https://github.com/rero/rero-ils/pull/362) ([iGormilhit](https://github.com/iGormilhit))

## [v0.1.0a22](https://github.com/rero/rero-ils/tree/v0.1.0a22) (2019-05-28)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a21...v0.1.0a22)

**Implemented enhancements:**

- OAI config file loding YAMLLoadWarning [\#304](https://github.com/rero/rero-ils/issues/304)
- Field "Description" [\#224](https://github.com/rero/rero-ils/issues/224)
- Overlap of opening hours [\#222](https://github.com/rero/rero-ils/issues/222)
- Date exceptions : repeat [\#155](https://github.com/rero/rero-ils/issues/155)
- Header not auto-hide sticky for circulation pages [\#144](https://github.com/rero/rero-ils/issues/144)
- Action delete on record [\#142](https://github.com/rero/rero-ils/issues/142)

**Closed issues:**

- Link from person detailed page to document [\#295](https://github.com/rero/rero-ils/issues/295)
- Socket closed in worker [\#82](https://github.com/rero/rero-ils/issues/82)
- Missing message to the librarian when a requested item is checked in [\#58](https://github.com/rero/rero-ils/issues/58)
- Wrong circulation status after checkin [\#51](https://github.com/rero/rero-ils/issues/51)
- A request should block the renewal [\#38](https://github.com/rero/rero-ils/issues/38)

**Merged pull requests:**

- US717 and 778 [\#313](https://github.com/rero/rero-ils/pull/313) ([jma](https://github.com/jma))
- config: Sentry support [\#310](https://github.com/rero/rero-ils/pull/310) ([jma](https://github.com/jma))
- US737: Two organisations for the minimal consortial model [\#308](https://github.com/rero/rero-ils/pull/308) ([jma](https://github.com/jma))
- tasks: celery version constraint addition [\#307](https://github.com/rero/rero-ils/pull/307) ([jma](https://github.com/jma))
- global: test coverage and docs for non modules [\#294](https://github.com/rero/rero-ils/pull/294) ([BadrAly](https://github.com/BadrAly))
- global: test coverage and docs for documents [\#293](https://github.com/rero/rero-ils/pull/293) ([BadrAly](https://github.com/BadrAly))
- global: test coverage and docs for loans [\#292](https://github.com/rero/rero-ils/pull/292) ([BadrAly](https://github.com/BadrAly))
- global: test coverage and docs for patrons [\#290](https://github.com/rero/rero-ils/pull/290) ([BadrAly](https://github.com/BadrAly))
- global: test coverage and docs for items [\#289](https://github.com/rero/rero-ils/pull/289) ([BadrAly](https://github.com/BadrAly))
- global: test coverage and docs for libraries [\#288](https://github.com/rero/rero-ils/pull/288) ([BadrAly](https://github.com/BadrAly))
- consortium: metada for two organisations [\#287](https://github.com/rero/rero-ils/pull/287) ([jma](https://github.com/jma))
- global: test coverage and docs for organisations [\#283](https://github.com/rero/rero-ils/pull/283) ([BadrAly](https://github.com/BadrAly))
- global: test coverage and docs for locations [\#282](https://github.com/rero/rero-ils/pull/282) ([BadrAly](https://github.com/BadrAly))
- circulation: correct item status after checkin a requested item [\#281](https://github.com/rero/rero-ils/pull/281) ([BadrAly](https://github.com/BadrAly))
- user interface: patron type name and library name [\#280](https://github.com/rero/rero-ils/pull/280) ([jma](https://github.com/jma))
- global: test coverage and docs for patron types [\#279](https://github.com/rero/rero-ils/pull/279) ([BadrAly](https://github.com/BadrAly))
- user interface: pickup library instead of pickup location [\#278](https://github.com/rero/rero-ils/pull/278) ([jma](https://github.com/jma))
- global: test coverage and docs for item types [\#277](https://github.com/rero/rero-ils/pull/277) ([BadrAly](https://github.com/BadrAly))
- global: test coverage and docs for cipo [\#276](https://github.com/rero/rero-ils/pull/276) ([BadrAly](https://github.com/BadrAly))
- circulation: patron request blocks item renewals [\#274](https://github.com/rero/rero-ils/pull/274) ([BadrAly](https://github.com/BadrAly))
- fix: a fix for loan extension assert problem [\#272](https://github.com/rero/rero-ils/pull/272) ([BadrAly](https://github.com/BadrAly))
- Delete add item button in the document search view [\#268](https://github.com/rero/rero-ils/pull/268) ([Garfield-fr](https://github.com/Garfield-fr))
- circulation: possibility to check-out in-transit items [\#267](https://github.com/rero/rero-ils/pull/267) ([BadrAly](https://github.com/BadrAly))
- circulation: renewal due date from current_date [\#265](https://github.com/rero/rero-ils/pull/265) ([BadrAly](https://github.com/BadrAly))
- ui: library exception button [\#261](https://github.com/rero/rero-ils/pull/261) ([Garfield-fr](https://github.com/Garfield-fr))
- ui: notification [\#258](https://github.com/rero/rero-ils/pull/258) ([Garfield-fr](https://github.com/Garfield-fr))
- library exceptions date: improvement [\#257](https://github.com/rero/rero-ils/pull/257) ([Garfield-fr](https://github.com/Garfield-fr))
- ALL: invenio 3.1 support [\#255](https://github.com/rero/rero-ils/pull/255) ([jma](https://github.com/jma))
- admin: field description not mandatory [\#253](https://github.com/rero/rero-ils/pull/253) ([Garfield-fr](https://github.com/Garfield-fr))
- library admin: improvement [\#251](https://github.com/rero/rero-ils/pull/251) ([Garfield-fr](https://github.com/Garfield-fr))

## [v0.1.0a21](https://github.com/rero/rero-ils/tree/v0.1.0a21) (2019-03-28)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a20...v0.1.0a21)

**Implemented enhancements:**

- Check-out of an item "in transit" [\#230](https://github.com/rero/rero-ils/issues/230)
- Redirect to document detailed view after document or item edition. [\#226](https://github.com/rero/rero-ils/issues/226)
- Identify the two separate displays in the person detailed view [\#137](https://github.com/rero/rero-ils/issues/137)
- Pager not to display if only 1 page of results [\#123](https://github.com/rero/rero-ils/issues/123)
- pytest Elasticsearch [\#114](https://github.com/rero/rero-ils/issues/114)
- Years facet behaviour [\#92](https://github.com/rero/rero-ils/issues/92)
- Status "Not available" when item is missing [\#47](https://github.com/rero/rero-ils/issues/47)
- No button to return to the view we come from \(like "Back to the results" for example\) [\#36](https://github.com/rero/rero-ils/issues/36)
- Items with active transactions can be deleted without any warning [\#34](https://github.com/rero/rero-ils/issues/34)
- Record deletion without checking the attached records [\#12](https://github.com/rero/rero-ils/issues/12)

**Closed issues:**

- Request on an item which is checked out [\#235](https://github.com/rero/rero-ils/issues/235)
- Link from item view to patron check-in/check-out broken [\#234](https://github.com/rero/rero-ils/issues/234)
- Circulation UI: "an error occurs on the server: \[object Object\]" [\#233](https://github.com/rero/rero-ils/issues/233)
- No check when deleting ptty and itty, resulting in broken cipo. [\#227](https://github.com/rero/rero-ils/issues/227)
- Creation of a library: fields already completed [\#221](https://github.com/rero/rero-ils/issues/221)
- Admin resources menu : harmonize editor headings texts [\#215](https://github.com/rero/rero-ils/issues/215)
- Request menu don't display the pickup_name field [\#170](https://github.com/rero/rero-ils/issues/170)
- After signing up, all pages respond with an internal server error. [\#164](https://github.com/rero/rero-ils/issues/164)
- Date exception: not translated [\#163](https://github.com/rero/rero-ils/issues/163)
- Saved item type [\#143](https://github.com/rero/rero-ils/issues/143)
- brief view for logged user not reliable [\#129](https://github.com/rero/rero-ils/issues/129)
- Item and Patron fixtures to reflect the new item/patron types [\#126](https://github.com/rero/rero-ils/issues/126)
- Layouts issues and remarks [\#121](https://github.com/rero/rero-ils/issues/121)
- Covers not displaying [\#120](https://github.com/rero/rero-ils/issues/120)
- Person search brief view: some information missing [\#118](https://github.com/rero/rero-ils/issues/118)
- Result list, page browse [\#117](https://github.com/rero/rero-ils/issues/117)
- Simple search does not return some results [\#93](https://github.com/rero/rero-ils/issues/93)
- A new search should remove all filters [\#88](https://github.com/rero/rero-ils/issues/88)
- deduplication of uri [\#84](https://github.com/rero/rero-ils/issues/84)
- Edit buttons \(translations\) [\#76](https://github.com/rero/rero-ils/issues/76)
- location validation for items [\#70](https://github.com/rero/rero-ils/issues/70)
- Change the color of the "circulation transaction creation" print confirmation message [\#64](https://github.com/rero/rero-ils/issues/64)
- Missing translation of "requested items" [\#56](https://github.com/rero/rero-ils/issues/56)
- Availabilty information message not translated on the search results page [\#54](https://github.com/rero/rero-ils/issues/54)
- Broken link in circulation table [\#50](https://github.com/rero/rero-ils/issues/50)
- Flash notification for "in transit" at checkin [\#49](https://github.com/rero/rero-ils/issues/49)
- Patron without barcode [\#48](https://github.com/rero/rero-ils/issues/48)
- Default sort of demand list [\#45](https://github.com/rero/rero-ils/issues/45)
- Links to library/member or location detailed view as a patron [\#43](https://github.com/rero/rero-ils/issues/43)
- Confirmation message after record creation [\#40](https://github.com/rero/rero-ils/issues/40)
- Scope of search bar not always visible [\#39](https://github.com/rero/rero-ils/issues/39)
- Search by patron_full_name does not check the role "patrons" [\#29](https://github.com/rero/rero-ils/issues/29)
- renewal counts [\#28](https://github.com/rero/rero-ils/issues/28)
- Lost password workflow only in English [\#3](https://github.com/rero/rero-ils/issues/3)

**Merged pull requests:**

- API: subject facet resolution [\#250](https://github.com/rero/rero-ils/pull/250) ([jma](https://github.com/jma))
- translations: version v.0.1.0a21 [\#249](https://github.com/rero/rero-ils/pull/249) ([iGormilhit](https://github.com/iGormilhit))
- DEPLOY: autocomplete resolution for deployement [\#248](https://github.com/rero/rero-ils/pull/248) ([jma](https://github.com/jma))
- TRANSLATIONS: translations command line resolution [\#247](https://github.com/rero/rero-ils/pull/247) ([jma](https://github.com/jma))
- UI: editor previous page redirection [\#246](https://github.com/rero/rero-ils/pull/246) ([jma](https://github.com/jma))
- UI: clear library form after edit [\#245](https://github.com/rero/rero-ils/pull/245) ([jma](https://github.com/jma))
- UI: links to authorities in the document editor [\#244](https://github.com/rero/rero-ils/pull/244) ([jma](https://github.com/jma))
- Circulation UI: Checkout possible according to circ policy [\#243](https://github.com/rero/rero-ils/pull/243) ([BadrAly](https://github.com/BadrAly))
- CIRCULATION: link from item details to circ UI [\#241](https://github.com/rero/rero-ils/pull/241) ([BadrAly](https://github.com/BadrAly))
- user interface: front page and header [\#240](https://github.com/rero/rero-ils/pull/240) ([iGormilhit](https://github.com/iGormilhit))
- RECORDS: can_delete fix for item and patron types [\#239](https://github.com/rero/rero-ils/pull/239) ([BadrAly](https://github.com/BadrAly))
- ES: person language mapping [\#238](https://github.com/rero/rero-ils/pull/238) ([rerowep](https://github.com/rerowep))
- UI: persons and documents public search view [\#236](https://github.com/rero/rero-ils/pull/236) ([jma](https://github.com/jma))
- user interface: menus structure [\#228](https://github.com/rero/rero-ils/pull/228) ([iGormilhit](https://github.com/iGormilhit))
- ES: loan mapping [\#220](https://github.com/rero/rero-ils/pull/220) ([rerowep](https://github.com/rerowep))
- Circulation: Policy adapting for CIRC UI [\#219](https://github.com/rero/rero-ils/pull/219) ([BadrAly](https://github.com/BadrAly))
- Circulation: nested mapping for cipo settings [\#218](https://github.com/rero/rero-ils/pull/218) ([BadrAly](https://github.com/BadrAly))
- UI: typeahead support for document search [\#216](https://github.com/rero/rero-ils/pull/216) ([jma](https://github.com/jma))
- Circulation Policies: Locate policy using item/patorn types pair [\#214](https://github.com/rero/rero-ils/pull/214) ([BadrAly](https://github.com/BadrAly))
- SERIALIZER: Fix resolve [\#212](https://github.com/rero/rero-ils/pull/212) ([Garfield-fr](https://github.com/Garfield-fr))
- user interface: translations [\#211](https://github.com/rero/rero-ils/pull/211) ([iGormilhit](https://github.com/iGormilhit))
- Circulation: Circ policies backend [\#210](https://github.com/rero/rero-ils/pull/210) ([Garfield-fr](https://github.com/Garfield-fr))
- admin UI: fix and translations [\#208](https://github.com/rero/rero-ils/pull/208) ([iGormilhit](https://github.com/iGormilhit))
- repository: commit template [\#207](https://github.com/rero/rero-ils/pull/207) ([iGormilhit](https://github.com/iGormilhit))
- all: several fixes [\#206](https://github.com/rero/rero-ils/pull/206) ([jma](https://github.com/jma))
- DATA: $ref for mef persons [\#205](https://github.com/rero/rero-ils/pull/205) ([rerowep](https://github.com/rerowep))
- Circulation: Circ policies backend [\#204](https://github.com/rero/rero-ils/pull/204) ([BadrAly](https://github.com/BadrAly))
- ADMIN UI: URL parameters and facets [\#202](https://github.com/rero/rero-ils/pull/202) ([jma](https://github.com/jma))
- Admin: Modal dialog [\#201](https://github.com/rero/rero-ils/pull/201) ([Garfield-fr](https://github.com/Garfield-fr))
- User interface: admin pages and jinja templates [\#200](https://github.com/rero/rero-ils/pull/200) ([jma](https://github.com/jma))
- DEPLOYMENT: docker [\#198](https://github.com/rero/rero-ils/pull/198) ([rerowep](https://github.com/rerowep))
- Patron: Add communication channel [\#197](https://github.com/rero/rero-ils/pull/197) ([Garfield-fr](https://github.com/Garfield-fr))
- RECORDS: can_delete [\#195](https://github.com/rero/rero-ils/pull/195) ([BadrAly](https://github.com/BadrAly))
- Angular lint [\#194](https://github.com/rero/rero-ils/pull/194) ([Garfield-fr](https://github.com/Garfield-fr))
- API: resolvers [\#192](https://github.com/rero/rero-ils/pull/192) ([rerowep](https://github.com/rerowep))
- Admin: Circulation policy [\#191](https://github.com/rero/rero-ils/pull/191) ([Garfield-fr](https://github.com/Garfield-fr))
- ALL: $ref as link mecanism [\#188](https://github.com/rero/rero-ils/pull/188) ([jma](https://github.com/jma))
- Layout: refactoring [\#186](https://github.com/rero/rero-ils/pull/186) ([iGormilhit](https://github.com/iGormilhit))
- Scripts: MEF harvesting [\#185](https://github.com/rero/rero-ils/pull/185) ([BadrAly](https://github.com/BadrAly))
- Layout: item detailed view [\#172](https://github.com/rero/rero-ils/pull/172) ([iGormilhit](https://github.com/iGormilhit))
- Circulation policies settings [\#171](https://github.com/rero/rero-ils/pull/171) ([BadrAly](https://github.com/BadrAly))
- ADMIN: Fix translation [\#166](https://github.com/rero/rero-ils/pull/166) ([Garfield-fr](https://github.com/Garfield-fr))
- User: critical bug at menu initialization [\#165](https://github.com/rero/rero-ils/pull/165) ([iGormilhit](https://github.com/iGormilhit))
- ADMIN: Switch translation on the fly [\#162](https://github.com/rero/rero-ils/pull/162) ([Garfield-fr](https://github.com/Garfield-fr))
- Admin interface: checkin/checkout implementation [\#161](https://github.com/rero/rero-ils/pull/161) ([jma](https://github.com/jma))
- Library translation [\#160](https://github.com/rero/rero-ils/pull/160) ([Garfield-fr](https://github.com/Garfield-fr))
- Basic circulation policies [\#158](https://github.com/rero/rero-ils/pull/158) ([BadrAly](https://github.com/BadrAly))
- FIXTURE: libraries opening hours and exception dates [\#157](https://github.com/rero/rero-ils/pull/157) ([NicolasLabat](https://github.com/NicolasLabat))
- Library creation [\#156](https://github.com/rero/rero-ils/pull/156) ([Garfield-fr](https://github.com/Garfield-fr))
- API: library is open [\#154](https://github.com/rero/rero-ils/pull/154) ([rerowep](https://github.com/rerowep))
- Maj circulation ui \#724 [\#153](https://github.com/rero/rero-ils/pull/153) ([jma](https://github.com/jma))
- Libraries: Form Validation [\#152](https://github.com/rero/rero-ils/pull/152) ([Garfield-fr](https://github.com/Garfield-fr))
- Library: date exceptions [\#151](https://github.com/rero/rero-ils/pull/151) ([rerowep](https://github.com/rerowep))
- Admin interface: menu refactoring [\#150](https://github.com/rero/rero-ils/pull/150) ([iGormilhit](https://github.com/iGormilhit))
- replace function [\#149](https://github.com/rero/rero-ils/pull/149) ([rerowep](https://github.com/rerowep))
- Circulation: configuration [\#148](https://github.com/rero/rero-ils/pull/148) ([iGormilhit](https://github.com/iGormilhit))
- Libraries: add options opening_hours + new library editor [\#147](https://github.com/rero/rero-ils/pull/147) ([Garfield-fr](https://github.com/Garfield-fr))
- Circulation: invenio-circulation integration [\#146](https://github.com/rero/rero-ils/pull/146) ([BadrAly](https://github.com/BadrAly))
- Issue: Identify the two separate displays in the person detailed view [\#141](https://github.com/rero/rero-ils/pull/141) ([Garfield-fr](https://github.com/Garfield-fr))
- ISSUSES: patron parcode [\#140](https://github.com/rero/rero-ils/pull/140) ([rerowep](https://github.com/rerowep))
- User interface: menu list [\#139](https://github.com/rero/rero-ils/pull/139) ([rerowep](https://github.com/rerowep))
- admin ui: angular skeleton [\#138](https://github.com/rero/rero-ils/pull/138) ([jma](https://github.com/jma))
- Circulation: integration of invenio-circulation APIs [\#136](https://github.com/rero/rero-ils/pull/136) ([BadrAly](https://github.com/BadrAly))
- Package: requests upgrade [\#135](https://github.com/rero/rero-ils/pull/135) ([BadrAly](https://github.com/BadrAly))

## [v0.1.0a20](https://github.com/rero/rero-ils/tree/v0.1.0a20) (2018-10-31)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a19...v0.1.0a20)

**Implemented enhancements:**

- Circulation policy: Display the unit "days" units [\#127](https://github.com/rero/rero-ils/issues/127)

**Closed issues:**

- Circulation policy form allows negative values [\#125](https://github.com/rero/rero-ils/issues/125)
- api harvester size [\#111](https://github.com/rero/rero-ils/issues/111)
- CSV export not working [\#103](https://github.com/rero/rero-ils/issues/103)

**Merged pull requests:**

- User interface: header menu [\#134](https://github.com/rero/rero-ils/pull/134) ([iGormilhit](https://github.com/iGormilhit))
- circulation ui: member to library [\#133](https://github.com/rero/rero-ils/pull/133) ([iGormilhit](https://github.com/iGormilhit))
- Member to library [\#132](https://github.com/rero/rero-ils/pull/132) ([rerowep](https://github.com/rerowep))
- frontend: translations [\#130](https://github.com/rero/rero-ils/pull/130) ([iGormilhit](https://github.com/iGormilhit))
- Circulation policy: issues [\#128](https://github.com/rero/rero-ils/pull/128) ([BadrAly](https://github.com/BadrAly))
- Circulation: Policy configuration [\#124](https://github.com/rero/rero-ils/pull/124) ([BadrAly](https://github.com/BadrAly))
- frontend: cleaning [\#122](https://github.com/rero/rero-ils/pull/122) ([iGormilhit](https://github.com/iGormilhit))
- Item Types: Add resource [\#116](https://github.com/rero/rero-ils/pull/116) ([Garfield-fr](https://github.com/Garfield-fr))
- Patron Types: Add resource [\#115](https://github.com/rero/rero-ils/pull/115) ([Garfield-fr](https://github.com/Garfield-fr))
- apiharvester: fix size [\#113](https://github.com/rero/rero-ils/pull/113) ([rerowep](https://github.com/rerowep))
- frontend: refactoring [\#110](https://github.com/rero/rero-ils/pull/110) ([Garfield-fr](https://github.com/Garfield-fr))
- frontend: refactor layout [\#107](https://github.com/rero/rero-ils/pull/107) ([jma](https://github.com/jma))

## [v0.1.0a19](https://github.com/rero/rero-ils/tree/v0.1.0a19) (2018-10-11)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a18...v0.1.0a19)

**Implemented enhancements:**

- Item status isn't automatically updated in the item brief view [\#20](https://github.com/rero/rero-ils/issues/20)

**Closed issues:**

- Jinja error after creating a document without identifiers \(ISBN\) [\#109](https://github.com/rero/rero-ils/issues/109)
- Angularjs: Remove invenioSearchConfig \(thumbnail.js\) [\#94](https://github.com/rero/rero-ils/issues/94)
- Too many `electronic\_location` values for ebooks [\#71](https://github.com/rero/rero-ils/issues/71)
- User roles display [\#53](https://github.com/rero/rero-ils/issues/53)
- Uppercase in the facets [\#44](https://github.com/rero/rero-ils/issues/44)

**Merged pull requests:**

- can delete [\#105](https://github.com/rero/rero-ils/pull/105) ([rerowep](https://github.com/rerowep))
- missing format_date_filter in items/view [\#104](https://github.com/rero/rero-ils/pull/104) ([rerowep](https://github.com/rerowep))
- git: gitignore extension [\#102](https://github.com/rero/rero-ils/pull/102) ([iGormilhit](https://github.com/iGormilhit))
- oaiharvest port 8443 [\#100](https://github.com/rero/rero-ils/pull/100) ([rerowep](https://github.com/rerowep))
- feat: Remove invenioSearchConfig and replace with invenioConfig [\#99](https://github.com/rero/rero-ils/pull/99) ([Garfield-fr](https://github.com/Garfield-fr))
- fixtures: users following personas templates [\#98](https://github.com/rero/rero-ils/pull/98) ([iGormilhit](https://github.com/iGormilhit))
- identifier for person link [\#97](https://github.com/rero/rero-ils/pull/97) ([rerowep](https://github.com/rerowep))
- feat: add source facet and source badge on briew view person [\#96](https://github.com/rero/rero-ils/pull/96) ([Garfield-fr](https://github.com/Garfield-fr))
- Person: Brief view [\#95](https://github.com/rero/rero-ils/pull/95) ([Garfield-fr](https://github.com/Garfield-fr))
- person detailed view [\#90](https://github.com/rero/rero-ils/pull/90) ([rerowep](https://github.com/rerowep))
- harvest mef [\#85](https://github.com/rero/rero-ils/pull/85) ([rerowep](https://github.com/rerowep))
- facets [\#78](https://github.com/rero/rero-ils/pull/78) ([rerowep](https://github.com/rerowep))
- fix: add exception on pipenv check [\#77](https://github.com/rero/rero-ils/pull/77) ([Garfield-fr](https://github.com/Garfield-fr))
- feat: add cover render services to brief and full view [\#75](https://github.com/rero/rero-ils/pull/75) ([jma](https://github.com/jma))
- documentation: installation and contributing [\#74](https://github.com/rero/rero-ils/pull/74) ([iGormilhit](https://github.com/iGormilhit))
- fix: link on assets with invenio collect [\#73](https://github.com/rero/rero-ils/pull/73) ([jma](https://github.com/jma))
- App data merge [\#72](https://github.com/rero/rero-ils/pull/72) ([jma](https://github.com/jma))

## [v0.1.0a18](https://github.com/rero/rero-ils/tree/v0.1.0a18) (2018-08-23)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a17...v0.1.0a18)

**Merged pull requests:**

- feat: ebooks harvesting [\#69](https://github.com/rero/rero-ils/pull/69) ([jma](https://github.com/jma))
- search: AND by default [\#68](https://github.com/rero/rero-ils/pull/68) ([jma](https://github.com/jma))

## [v0.1.0a17](https://github.com/rero/rero-ils/tree/v0.1.0a17) (2018-08-20)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a16...v0.1.0a17)

**Closed issues:**

- Due date format should not display hours, minutes and seconds [\#66](https://github.com/rero/rero-ils/issues/66)
- Creation of item fails because of misspelled key label in the form options file [\#61](https://github.com/rero/rero-ils/issues/61)
- Translation of general status of documents [\#60](https://github.com/rero/rero-ils/issues/60)
- Barcode not displayed on the request tab of the circulation UI [\#59](https://github.com/rero/rero-ils/issues/59)
- The patron profile is displaying the loan start date instead of the loan due date [\#57](https://github.com/rero/rero-ils/issues/57)
- Display item status on item detailed view [\#46](https://github.com/rero/rero-ils/issues/46)
- Internal server error when adding a new item [\#42](https://github.com/rero/rero-ils/issues/42)
- Error not specified at patron creation [\#9](https://github.com/rero/rero-ils/issues/9)

**Merged pull requests:**

- feat: new shuffled export [\#67](https://github.com/rero/rero-ils/pull/67) ([rerowep](https://github.com/rerowep))
- feat: add icons by doc type [\#65](https://github.com/rero/rero-ils/pull/65) ([BadrAly](https://github.com/BadrAly))
- add new document types [\#63](https://github.com/rero/rero-ils/pull/63) ([rerowep](https://github.com/rerowep))

## [v0.1.0a16](https://github.com/rero/rero-ils/tree/v0.1.0a16) (2018-07-04)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a15...v0.1.0a16)

**Implemented enhancements:**

- A confirmation message should be displayed after the "Delete" action \(item or bib record for example\) [\#35](https://github.com/rero/rero-ils/issues/35)

**Closed issues:**

- Translation of languages item selection no coherent [\#33](https://github.com/rero/rero-ils/issues/33)

## [v0.1.0a15](https://github.com/rero/rero-ils/tree/v0.1.0a15) (2018-06-26)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a14...v0.1.0a15)

## [v0.1.0a14](https://github.com/rero/rero-ils/tree/v0.1.0a14) (2018-06-26)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a13...v0.1.0a14)

**Implemented enhancements:**

- No Cancel button in record edition view [\#11](https://github.com/rero/rero-ils/issues/11)

**Closed issues:**

- Prettyfy the export JSON output. [\#32](https://github.com/rero/rero-ils/issues/32)
- Typo on the homepage in French [\#31](https://github.com/rero/rero-ils/issues/31)
- Not possible to save patrons after removing the phone number [\#27](https://github.com/rero/rero-ils/issues/27)
- Error when trying to edit items [\#26](https://github.com/rero/rero-ils/issues/26)
- Item barcode uniqueness not recognised [\#19](https://github.com/rero/rero-ils/issues/19)

## [v0.1.0a13](https://github.com/rero/rero-ils/tree/v0.1.0a13) (2018-06-06)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a12...v0.1.0a13)

**Implemented enhancements:**

- Column pickup location empty [\#25](https://github.com/rero/rero-ils/issues/25)
- Updating views at logout [\#21](https://github.com/rero/rero-ils/issues/21)
- Item's location PID is checked only after pressing the submit button [\#14](https://github.com/rero/rero-ils/issues/14)

**Closed issues:**

- Fix Location names facet [\#30](https://github.com/rero/rero-ils/issues/30)
- Translations & wording [\#24](https://github.com/rero/rero-ils/issues/24)
- Invalid return due date in the "pending" tab of the patron profile [\#23](https://github.com/rero/rero-ils/issues/23)
- Wrong call number in the "on loan" tab of the patron profile [\#22](https://github.com/rero/rero-ils/issues/22)

## [v0.1.0a12](https://github.com/rero/rero-ils/tree/v0.1.0a12) (2018-05-03)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a11...v0.1.0a12)

**Implemented enhancements:**

- Item brief view status display is misleading [\#18](https://github.com/rero/rero-ils/issues/18)
- Patron's barcode uniqueness isn't checked [\#17](https://github.com/rero/rero-ils/issues/17)
- Missing patron transaction information for the librarian [\#16](https://github.com/rero/rero-ils/issues/16)
- Item's location selection [\#15](https://github.com/rero/rero-ils/issues/15)
- Uniqueness of the member's code isn't checked [\#13](https://github.com/rero/rero-ils/issues/13)
- No barcode check at patron creation [\#8](https://github.com/rero/rero-ils/issues/8)

**Closed issues:**

- Executing "docker-compose run web ./populate.sh" reveals $VIRTUAL_ENV not set [\#7](https://github.com/rero/rero-ils/issues/7)

## [v0.1.0a11](https://github.com/rero/rero-ils/tree/v0.1.0a11) (2018-04-12)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a9...v0.1.0a11)

**Closed issues:**

- Copyright headers to be cleaned [\#6](https://github.com/rero/rero-ils/issues/6)
- Page d'aide \(FR\) : corrections dans le texte [\#5](https://github.com/rero/rero-ils/issues/5)

## [v0.1.0a9](https://github.com/rero/rero-ils/tree/v0.1.0a9) (2018-03-08)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a10...v0.1.0a9)

## [v0.1.0a10](https://github.com/rero/rero-ils/tree/v0.1.0a10) (2018-03-08)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a8...v0.1.0a10)

## [v0.1.0a8](https://github.com/rero/rero-ils/tree/v0.1.0a8) (2018-01-17)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a7...v0.1.0a8)

## [v0.1.0a7](https://github.com/rero/rero-ils/tree/v0.1.0a7) (2017-11-30)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a6...v0.1.0a7)

**Closed issues:**

- Wrong frontpage prompt placeholder. [\#1](https://github.com/rero/rero-ils/issues/1)

## [v0.1.0a6](https://github.com/rero/rero-ils/tree/v0.1.0a6) (2017-11-21)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a5...v0.1.0a6)

## [v0.1.0a5](https://github.com/rero/rero-ils/tree/v0.1.0a5) (2017-11-20)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a4...v0.1.0a5)

## [v0.1.0a4](https://github.com/rero/rero-ils/tree/v0.1.0a4) (2017-11-02)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0a3...v0.1.0a4)

## [v0.1.0a3](https://github.com/rero/rero-ils/tree/v0.1.0a3) (2017-10-12)

[Full Changelog](https://github.com/rero/rero-ils/compare/v0.1.0.a2...v0.1.0a3)

## [v0.1.0.a2](https://github.com/rero/rero-ils/tree/v0.1.0.a2) (2017-10-11)

[Full Changelog](https://github.com/rero/rero-ils/compare/bf9816e607eb96635c7fdb9edbd6aa4ea82bef1a...v0.1.0.a2)
