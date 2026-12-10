# dragon-rider-store-dragon-hoard

Maven module `dragon-rider-store-dragon-hoard`. Its production packages include `org.dragonrider.dragonhoard`, `org.dragonrider.dragonhoard.document`, `org.dragonrider.dragonhoard.store`; representative types include `DragonHoardConnection`, `DragonHoardConstants`, `DragonHoardEventView`, `DragonHoardFeatureView`, `DragonHoardPropertyView`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-dragon-hoard -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

