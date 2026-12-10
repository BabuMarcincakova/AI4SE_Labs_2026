# dragon-rider-store-shaman-scroll-v3

Maven module `dragon-rider-store-shaman-scroll-v3`. Its production packages include `org.dragonrider.mongo`, `org.dragonrider.mongo.mapper`, `org.dragonrider.mongo.store`; representative types include `ShamanScrollConstants`, `FeatureDocumentBuilder`, `MongoEventMapper`, `MongoFeatureMapper`, `MongoPropertyMapper`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-shaman-scroll-v3 -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

