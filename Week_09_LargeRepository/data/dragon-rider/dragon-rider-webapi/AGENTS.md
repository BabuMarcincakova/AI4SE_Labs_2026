# dragon-rider-webapi

Maven module `dragon-rider-webapi`. Its production packages include `org.dragonrider.web.api`, `org.dragonrider.web.api.resources`, `org.dragonrider.web.api.resources.domain`, `org.dragonrider.web.api.security`; representative types include `DragonRiderJacksonMapper`, `DragonRiderSwaggerConfiguration`, `package-info`, `AbstractResource`, `DragonRiderResource`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-webapi -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Child directories: `src`.

