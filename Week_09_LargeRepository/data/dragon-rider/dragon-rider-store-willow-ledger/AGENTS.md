# dragon-rider-store-willow-ledger

Maven module `dragon-rider-store-willow-ledger`. Its production packages include `org.dragonrider.willowledger.store`, `org.dragonrider.willowledger.store.dto`, `org.dragonrider.willowledger.store.rowmapper`; representative types include `AuditLedger`, `CustodyLedger`, `package-info`, `TreasuryLedger`, `HitCountDto`. Keep new code within these package boundaries and preserve this module's contracts with sibling modules.
Use the reactor-level command `mvn -pl dragon-rider-store-willow-ledger -am test`; the parent POM manages Java 8 compilation and shared dependency versions.
Tests live under `src/test/java`; update the matching module tests when behavior changes.
Child directories: `src`.

