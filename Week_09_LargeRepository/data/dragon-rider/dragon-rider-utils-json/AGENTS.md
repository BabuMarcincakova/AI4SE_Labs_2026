# dragon-rider-utils-json

Maven module `dragon-rider-utils-json`. Its production packages include `org.dragonrider.utils.json`, `org.dragonrider.utils.mapping`; representative types include `DragonRiderCustomObjectMapper`, `EventJsonParser`, `FeatureJsonParser`, `package-info`, `PropertyJsonParser`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-utils-json -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

