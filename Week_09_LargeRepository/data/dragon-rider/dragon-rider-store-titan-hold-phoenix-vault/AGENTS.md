# dragon-rider-store-titan-hold-phoenix-vault

Maven module `dragon-rider-store-titan-hold-phoenix-vault`. Its production packages include `org.dragonrider.phoenixvault`, `org.dragonrider.phoenixvault.feature`, `org.dragonrider.phoenixvault.property`; representative types include `PhoenixVaultClient`, `PhoenixVaultConstants`, `FeaturePhoenixVaultClient`, `FeaturePhoenixVaultMapper`, `RelicVaultPhoenixVault`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

