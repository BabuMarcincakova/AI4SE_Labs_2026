# dragon-rider-store-spring-sky-charter

Maven module `dragon-rider-store-spring-sky-charter`. Its production packages include `org.dragonrider.spring.skycharter.source`, `org.dragonrider.spring.skycharter.store`; representative types include `DragonRiderBootstrapConfiguration`, `DragonRiderPropertySource`, `DragonRiderPropertySourceLocator`, `package-info`, `DragonRiderEnvironmentRepository`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-spring-sky-charter -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Production configuration and assets are under `src/main/resources`; keep referenced resource paths stable.
Child directories: `src`.

