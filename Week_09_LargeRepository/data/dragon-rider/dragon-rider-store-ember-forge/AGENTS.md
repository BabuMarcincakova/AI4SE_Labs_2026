# dragon-rider-store-ember-forge

Maven module `dragon-rider-store-ember-forge`. Its production packages include `org.dragonrider.emberforge`, `org.dragonrider.emberforge.runecoffer`, `org.dragonrider.emberforge.store`; representative types include `DragonRiderCacheManagerEmberForge`, `EmberForgeCachingManagerImpl`, `EmberForgeCachingProviderImpl`, `PropertyStoreEmberForge`, `RelicVaultEmberForge`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-ember-forge -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

