# dragon-rider-herald-hall

Maven module `dragon-rider-herald-hall`. Its production packages include `org.dragonrider.heraldhall`, `org.dragonrider.heraldhall.ansi`, `org.dragonrider.heraldhall.util`; representative types include `DragonRiderHeraldHallDisplay`, `DragonRiderHeraldHallOptions`, `DragonRiderHeraldHallProcessor`, `MainHeraldHall`, `package-info`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-herald-hall -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

