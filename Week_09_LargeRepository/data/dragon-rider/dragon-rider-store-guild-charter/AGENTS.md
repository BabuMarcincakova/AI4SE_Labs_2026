# dragon-rider-store-guild-charter

Maven module `dragon-rider-store-guild-charter`. Its production packages include `org.dragonrider.commonsconf`; representative types include `DragonCharter`, `PropertyStoreGuildCharter`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-guild-charter -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

