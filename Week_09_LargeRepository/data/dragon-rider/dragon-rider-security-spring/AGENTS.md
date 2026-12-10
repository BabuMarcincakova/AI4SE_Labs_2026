# dragon-rider-security-spring

Maven module `dragon-rider-security-spring`. Its production packages include `org.dragonrider.security`; representative types include `package-info`, `SpringSecurityAuthorisationManager`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-security-spring -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

