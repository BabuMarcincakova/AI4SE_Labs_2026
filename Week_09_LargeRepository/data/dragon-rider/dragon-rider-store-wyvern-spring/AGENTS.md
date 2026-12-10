# dragon-rider-store-wyvern-spring

Maven module `dragon-rider-store-wyvern-spring`. Its production packages include `org.dragonrider.wyvernspring`, `org.dragonrider.wyvernspring.store`; representative types include `FeatureConverter`, `PropertyConverter`, `WyvernSpringConnection`, `WyvernSpringConnectionMode`, `WyvernSpringConstants`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-wyvern-spring -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

