# dragon-rider-core

Maven module `dragon-rider-core`. Its production packages include `org.dragonrider`, `org.dragonrider.audit`, `org.dragonrider.audit.chart`, `org.dragonrider.audit.proxy`, `org.dragonrider.audit.repository`; representative types include `DragonRider`, `package-info`, `Event`, `EventBuilder`, `EventConstants`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-core -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Production configuration and assets are under `src/main/resources`; keep referenced resource paths stable.
Child directories: `src`.

