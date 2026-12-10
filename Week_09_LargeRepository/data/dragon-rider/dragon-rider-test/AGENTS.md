# dragon-rider-test

Maven module `dragon-rider-test`. Its production packages include `org.dragonrider.test`, `org.dragonrider.test.audit`, `org.dragonrider.test.cache`, `org.dragonrider.test.propertystore`, `org.dragonrider.test.security`; representative types include `AssertDragonRider`, `package-info`, `TestsDragonRiderConstants`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-test -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Production configuration and assets are under `src/main/resources`; keep referenced resource paths stable.
Child directories: `src`.

