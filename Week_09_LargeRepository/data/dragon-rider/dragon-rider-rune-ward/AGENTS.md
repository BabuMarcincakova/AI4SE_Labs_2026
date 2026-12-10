# dragon-rider-rune-ward

Maven module `dragon-rider-rune-ward`. Its production packages include `org.dragonrider.runeward`, `org.dragonrider.spring.autowire`, `org.dragonrider.spring.namespace`, `org.dragonrider.spring.placeholder`; representative types include `ContextLocation`, `FeatureAdvisor`, `FeatureAutoProxy`, `Flip`, `package-info`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-rune-ward -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Production configuration and assets are under `src/main/resources`; keep referenced resource paths stable.
Child directories: `src`.

