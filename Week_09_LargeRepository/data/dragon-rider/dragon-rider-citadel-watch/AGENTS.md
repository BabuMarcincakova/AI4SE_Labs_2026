# dragon-rider-citadel-watch

Maven module `dragon-rider-citadel-watch`. Its production packages include `org.dragonrider.citadelwatch`, `org.dragonrider.citadelwatch.client`; representative types include `DRAGONRIDERMBean`, `package-info`, `RelicVaultMBean`, `RelicVaultMBeanSpring`, `EventRepositoryCitadelWatchClient`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-citadel-watch -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

