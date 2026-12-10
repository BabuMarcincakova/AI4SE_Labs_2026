# dragon-rider-store-sorceress-chronicle

Maven module `dragon-rider-store-sorceress-chronicle`. Its production packages include `org.dragonrider.sorceresschronicle`, `org.dragonrider.sorceresschronicle.store`; representative types include `SorceressChronicleConnection`, `SorceressChronicleConstants`, `SorceressChronicleMapper`, `SorceressChronicleQueryBuilder`, `EventRepositorySorceressChronicle`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-sorceress-chronicle -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Production configuration and assets are under `src/main/resources`; keep referenced resource paths stable.
Child directories: `src`.

