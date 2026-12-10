# dragon-rider-webapi-gryphon-codex

Maven module `dragon-rider-webapi-gryphon-codex`. Its production packages include `org.dragonrider.web.api`, `org.dragonrider.web.api.filter`, `org.dragonrider.web.api.security`, `org.dragonrider.web.api.utils`, `org.dragonrider.web.jersey2.store`; representative types include `DragonRiderApiApplicationGryphonCodex`, `package-info`, `ApiKey`, `ApiKeyValidatorFilter`, `JerseyApplicationEventListener`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-webapi-gryphon-codex -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

