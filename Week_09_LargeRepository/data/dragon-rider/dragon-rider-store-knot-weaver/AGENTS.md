# dragon-rider-store-knot-weaver

Maven module `dragon-rider-store-knot-weaver`. Its production packages include `org.dragonrider.knotweaver`, `org.dragonrider.knotweaver.mapper`, `org.dragonrider.knotweaver.store`; representative types include `DragonRiderKnotWeaverConstants`, `DragonRiderKnotWeaverLabels`, `DragonRiderKnotWeaverRelationShips`, `package-info`, `KnotWeaverMapper`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-knot-weaver -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

