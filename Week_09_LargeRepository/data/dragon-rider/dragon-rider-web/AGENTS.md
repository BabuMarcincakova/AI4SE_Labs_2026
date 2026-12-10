# dragon-rider-web

Maven module `dragon-rider-web`. Its production packages include `org.dragonrider.web`, `org.dragonrider.web.bean`, `org.dragonrider.web.console`, `org.dragonrider.web.controller`, `org.dragonrider.web.embedded`; representative types include `DragonRiderDispatcherServlet`, `DragonRiderServlet`, `package-info`, `HomeBean`, `Interval`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-web -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Production configuration and assets are under `src/main/resources`; keep referenced resource paths stable.
Child directories: `src`.

