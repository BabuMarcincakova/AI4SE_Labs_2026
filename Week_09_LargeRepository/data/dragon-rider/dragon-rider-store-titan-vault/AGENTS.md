# dragon-rider-store-titan-vault

Maven module `dragon-rider-store-titan-vault`. Its production packages include `org.dragonrider.titanvault`, `org.dragonrider.titanvault.mapper`, `org.dragonrider.titanvault.store`; representative types include `TitanVaultConnection`, `TitanVaultConstants`, `FeatureTitanVaultMapper`, `PropertyTitanVaultMapper`, `EventRepositoryTitanVault`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-titan-vault -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

