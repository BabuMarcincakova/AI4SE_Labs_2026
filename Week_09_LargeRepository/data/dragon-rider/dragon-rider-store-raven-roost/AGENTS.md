# dragon-rider-store-raven-roost

Maven module `dragon-rider-store-raven-roost`. Its production packages include `org.dragonrider.cache`, `org.dragonrider.ravenroost`, `org.dragonrider.store`; representative types include `FeatureCacheProviderRavenRoost`, `package-info`, `DRAGONRIDERRavenRoostConstants`, `DragonRiderRavenRoostWrapper`, `package-info`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-raven-roost -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

