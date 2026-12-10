# dragon-rider-store-goblin-vault

Maven module `dragon-rider-store-goblin-vault`. Its production packages include `org.dragonrider.goblinvault`, `org.dragonrider.goblinvault.mapper`, `org.dragonrider.goblinvault.store`; representative types include `GoblinVaultConnection`, `GoblinVaultConstants`, `GoblinVaultEventMapper`, `GoblinVaultFeatureMapper`, `GoblinVaultPropertyMapper`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-goblin-vault -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

