# Cross-platform cloud synchronization reference

**Status:** Required shared contract; consumer adoption is incomplete and requires device-level verification.  
**Scope:** Cash Memer Android/iOS and FileWall Android/iOS/Web. BrowserAS, PixistoryAS, and the retired Google AI Studio apps are out of scope.  
**Last reviewed:** 2026-11-30

## 1. Purpose and acceptance standard

This document defines what "sync" means for the supported Cash Memer and FileWall clients. Google sign-in, a successful Firebase authentication result, a changed sync timestamp, or a metadata-only response is not proof that user data has synchronized.

Sync is complete only when a change made on one client is durably available on the other supported clients, can be read and used there, and can travel back in the opposite direction without data loss or duplication.

Required directionality:

- Cash Memer: Android ↔ iOS.
- FileWall: Android ↔ iOS ↔ Web.

Use the same authenticated account identity across clients. Never mix data belonging to different Firebase UIDs or app namespaces.

## 2. Shared sync lifecycle

Every client must implement the same observable lifecycle:

1. **Authenticate:** Sign in with Google and establish/restore the Firebase identity. Do not mark an account connected before Firebase authentication succeeds.
2. **Bootstrap:** On first connection, enumerate the remote manifest and local records, then reconcile both directions. Do not assume an empty local database means the cloud should be overwritten.
3. **Detect changes:** Track creates, edits, moves, archive/restore, and deletes. A local change must enter the sync queue.
4. **Transfer:** Upload or download the actual record payload and, for FileWall, the actual encrypted file bytes.
5. **Verify:** Check schema, identity, size, checksum/integrity, and successful local persistence before marking an item synchronized.
6. **Commit state:** Advance the per-item sync cursor/version only after the local transaction and remote operation succeed.
7. **Retry:** Retry transient network, rate-limit, and service errors with bounded exponential backoff and jitter. Preserve queued work across process termination/restart.
8. **Report:** Distinguish synced, syncing, offline/pending, metadata-only, conflict, and failed states. Surface actionable errors; never report success for metadata-only file sync.

Manual sync, automatic sync after a local change, and startup/resume reconciliation must use the same reconciliation engine. Background scheduling is best-effort and must respect platform execution limits; foreground sync remains available.

## 3. Identity, ownership, and document contract

- Every entity has an immutable, globally unique cross-platform ID. Prefer UUID strings generated once and retained by every client.
- Keep legacy Android numeric IDs and existing iOS Core Data UUIDs as migration aliases. Do not reinterpret a numeric ID as a UUID or silently regenerate IDs during import.
- Maintain a stable mapping from legacy IDs to canonical IDs, and migrate references in the same transaction.
- Every remote record is scoped by authenticated UID and the product namespace. A Cash Memer record must never appear in FileWall or another app.
- Include `schemaVersion`, `id`, `ownerUid`, `createdAt`, `updatedAt`, `deletedAt` (or an explicit tombstone), and a monotonic revision/change token where supported.
- Use UTC timestamps and server-confirmed ordering metadata. Device clocks alone are not a reliable conflict authority.
- Writes must be idempotent. Replaying the same operation must not create a duplicate.
- Unknown optional fields must be preserved where feasible. Older clients must not erase fields they do not understand.
- Validate all remote fields before applying them to local storage. Never trust a remote document's owner UID without checking it against the active session.

The exact Firestore collection names and legacy field aliases must be captured in a versioned mapping table before implementation. Do not create a second "current" collection merely to avoid reconciling the existing canonical collection.

## 4. Cash Memer: complete business-data sync

### 4.1 Required entity coverage

| Entity | Required fields / relationships | Required operations |
|---|---|---|
| Receipts | Stable receipt ID; shop/place; address; customer/member reference; phone/email; currency; category; payment type; line items; quantities; prices; subtotal; discount; taxes and tax breakdown; fees; total; cash given/change; notes; signature; split details; annotations; pinned state; timestamps | Create, read, update, pin/unpin, annotate, delete/restore |
| Members | Stable member ID; name; phone; email; address; photo reference; created/updated timestamps | Create, read, update, delete/restore |
| Products / inventory | Stable product ID; name; barcode; brand; category; purchase and sale price; tax; stock; unit; archive state; price-list state; updated timestamp | Create, read, update, stock changes, archive/restore, delete |
| Price-list entries | Stable product reference and price-list membership; preserve product fields and ordering where applicable | Add/remove, update, sync |
| Receipt relationships | Receipt-to-member reference and receipt line-item product references where the app stores them | Resolve after import; do not leave broken numeric/UUID references |

All business data must synchronize in both directions. A feature is not complete if receipts move but members or products remain local-only.

### 4.2 Identifier migration and referential integrity

The current Android data model uses auto-generated numeric IDs for receipts, products, and members, while iOS uses Core Data UUID identities. This is a migration risk.

Implement a canonical cross-platform ID and a persisted mapping such as:

- `legacyAndroidId` → canonical UUID;
- `legacyIOSId` → canonical UUID;
- entity type + owner UID + canonical UUID → remote document.

Migration requirements:

- Preserve existing local IDs and remote document IDs as aliases until migration is verified.
- Import a remote entity using its canonical ID and update the local alias map in one database transaction.
- Remap receipt.memberId and any product references to the local database key without changing the canonical remote ID.
- Reconcile duplicates by matching known remote IDs/aliases first. Do not deduplicate solely by name, phone, barcode, or timestamp.
- A product's barcode is a useful secondary diagnostic, not a globally unique primary key.
- Keep member photo and receipt signature/image assets available using authenticated, integrity-checked asset references; do not sync a device-only file URI as if it were portable.

### 4.3 Conflict and deletion policy

- Use deterministic per-entity conflict resolution. Prefer a server-issued revision/change token; use a documented timestamp tie-breaker only as a fallback.
- Do not use last-write-wins on device timestamps without clock-skew handling.
- Preserve concurrent edits for review when an automatic merge could discard meaningful business data.
- Represent deletes as tombstones with entity ID, revision, and deletion time. Propagate tombstones to every client.
- Do not physically purge tombstones until all supported clients have had a defined retention window to observe them.
- Never resurrect a deleted member/product/receipt merely because an offline device uploads an older copy.

### 4.4 Cash Memer acceptance tests

1. Create a member on iOS; sync Android; verify all fields and photo behavior; edit it on Android; verify iOS receives the edit.
2. Create a product on iOS; verify it appears in Android inventory and price list with correct barcode, prices, tax, stock, unit, and archive/list flags; edit on Android and verify iOS.
3. Create a receipt on iOS linked to that member and product; verify Android receives the complete receipt, line items, totals, signature, notes, and relationships.
4. Repeat all three flows Android → iOS.
5. Edit, archive, pin, annotate, and delete records on each side; verify changes and tombstones propagate.
6. Test first-time sign-in with data already present on both devices, offline edits, retries, duplicate delivery, app restart, and clock skew.
7. Verify that no records cross Firebase UID boundaries.

## 5. FileWall: all file formats and complete vault sync

### 5.1 File-type requirement

FileWall sync must be **content-type agnostic**. It must not depend on a hard-coded extension allowlist or only support images/documents.

Examples include, but are not limited to:

- Text and documents: TXT, MD, RTF, DOC/DOCX, ODT, PDF.
- Spreadsheets and presentations: XLS/XLSX, ODS, CSV, PPT/PPTX, ODP.
- Images and graphics: JPEG, PNG, HEIC/HEIF, GIF, WebP, TIFF, SVG, RAW formats.
- Audio: MP3, M4A, AAC, WAV, FLAC, OGG, OPUS.
- Video: MP4, MOV, MKV, WebM, AVI and other platform-supported media containers.
- Archives and packages: ZIP, 7z, RAR, TAR, GZ and other opaque binary files.
- Code, data, databases, design assets, and unknown/binary extensions.

This list is illustrative, not an allowlist. Preserve original filename, extension, MIME type (including unknown or generic MIME types), byte size, and content bytes. Do not transform or recompress an opaque file during sync.

A client may be unable to preview a particular format. That must not prevent it from storing, syncing, downloading, exporting, or preserving the original bytes. Preview capability and sync capability are separate concerns.

### 5.2 File payload transfer

- Transfer arbitrary binary content safely; never assume UTF-8 text.
- Encrypt before upload using a documented, versioned, interoperable encryption envelope shared by Kotlin and Swift implementations.
- Specify KDF, salt, iteration count, cipher, nonce/IV, authentication tag, associated data, and envelope version in one canonical contract. Do not rely on matching defaults in two separate libraries.
- Verify authentication tag and checksum before exposing the downloaded file to the vault.
- Use streaming or bounded-memory chunked transfer for large files. Do not load an entire large video/archive into RAM just to encrypt or upload it.
- Support resumable/retryable uploads and downloads. Chunk identity, ordering, nonce uniqueness, and final assembly must be specified and tested.
- Do not impose an arbitrary 200 MiB product limit. Define practical server/provider limits, chunk sizes, and quota errors explicitly; support files larger than a single in-memory buffer and report any unavoidable provider maximum accurately.
- Upload to a temporary/staging object, verify the completed payload, then publish the ready manifest record. A partially uploaded object must never be presented as a complete file.
- Use a stable storage object key based on UID and canonical file ID, not the local path or filename.
- Preserve file bytes exactly. Verify the final plaintext byte count and cryptographic digest against the expected manifest before committing the local file.

### 5.3 Required vault metadata and operations

Synchronize:

- File ID, original name, extension, MIME type, byte size, checksum, created/modified timestamps.
- Folder ID, parent relationship, folder name, folder metadata, and moves/renames.
- Hidden, archived, pinned/favorite, and other user-visible organization state.
- Deleted/trash state and tombstones.
- Thumbnail/preview references only as optional derived assets; they must never replace the original file.
- Vault settings that are explicitly part of the sync contract, without overwriting unrelated device-specific settings.

Required operations: import, upload, download, decrypt, verify, rename, move, archive/unarchive, hide/unhide, delete/restore, and conflict resolution.

A metadata-only state is a partial result, not a successful file backup. The UI must say clearly when a passphrase is missing, the content is not uploaded, a transfer is incomplete, or decryption failed.

### 5.4 FileWall acceptance tests

Run the following in both directions (Android → iOS and iOS → Android); include Web as a source and destination where the Web app supports the operation:

1. Transfer at least one sample from every format family above, including unknown extensions and generic MIME types.
2. Include zero-byte files, small files, files larger than 200 MiB, and files near the configured provider limit.
3. Compare source and destination plaintext SHA-256, byte count, filename, extension, and MIME type.
4. Decrypt and open/preview where the receiving platform has a viewer. For unsupported previews, verify download/export preserves identical bytes.
5. Interrupt network during upload and download; restart app; verify safe resume without duplicate/corrupt files.
6. Test wrong passphrase, missing passphrase, corrupt ciphertext, missing storage object, expired auth, quota exceeded, and permission denied.
7. Verify folders, nested organization (if supported), rename/move, archive, trash, restore, and deletion propagation.
8. Verify large-file transfer uses bounded memory and does not read the entire plaintext file into RAM.
9. Verify no file or metadata crosses account boundaries.

## 6. Security and privacy

- Firebase Auth UID is the ownership boundary. Firestore and Storage security rules must enforce it server-side.
- Never place service-account credentials, OAuth client secrets, or private keys in this repository or client apps.
- Use least-privilege Firebase rules and test denied cross-user reads/writes.
- Do not log file contents, encryption keys, access tokens, passphrases, or sensitive receipt/member data.
- Store sync passphrases in platform secure storage (Android Keystore-backed storage / Apple Keychain). Never upload the passphrase or derived key.
- Use authenticated encryption and unique nonces. Never reuse a nonce with the same key.
- Avoid leaking filenames or other metadata where the threat model requires it; document which metadata remains visible to the cloud service.
- Sign-out must stop pending work safely and clear in-memory credentials. Local user data deletion and cloud deletion must be distinct, explicit actions.
- Do not silently overwrite local data after account switching.

## 7. Observability and user-facing states

Every client should expose consistent semantic states:

- **Connected:** Firebase identity is authenticated; this alone does not mean data is synced.
- **Syncing:** Transfer/reconciliation is in progress.
- **Synced:** All eligible queued data and file contents are verified and committed.
- **Pending/offline:** Changes are safely queued locally.
- **Partial:** Some metadata or records synced, but one or more payloads remain outstanding.
- **Conflict:** A conflict requires deterministic resolution or user attention.
- **Failed:** A specific operation failed; preserve retryability and show a useful error.

Report counts separately for records uploaded/downloaded, file payloads uploaded/downloaded, metadata-only items, conflicts, and failures. Never collapse partial success into a generic green success state.

## 8. Implementation sequence

1. Inventory current Android/iOS/Web Firestore collections, Storage paths, document field names, ID types, encryption formats, and deletion behavior. Export fixtures from each existing schema.
2. Define and version the canonical entity IDs, document schemas, migration aliases, tombstones, and conflict rules.
3. Implement Cash Memer member/product/receipt bidirectional reconciliation and relationship migration; retain backward compatibility with existing user data.
4. Implement FileWall versioned encryption envelope and streaming/resumable binary transfer across Kotlin, Swift, and Web.
5. Add automatic change queues, startup reconciliation, manual sync, retries, and accurate partial/failure states.
6. Migrate existing cloud documents and encrypted blobs without deleting originals. Keep rollback capability until cross-platform validation passes.
7. Run the acceptance tests on physical devices and supported browsers, then update the Referrepo parity matrix with evidence.
8. Only after verification, mark consumer adoption as implemented. A green shared-kit validator does not prove app-level sync.

## 9. Current audit notes (2026-11-30)

These are observations from source inspection, not claims that the listed work is complete:

### Logout and repeat-sync behavior

Signing out is a **local-device reset**, not a cloud-account deletion. Android and iOS stop sync listeners/authentication first, then clear local receipts and line items/history, members, products, currency-rate cache, and in-progress receipt drafts. Android also clears locally saved AI chat history and resets local preferences; iOS resets its local preferences and Core Data store. The Firestore account data and exported backup files are not deleted by sign-out. Signing back into the same account can therefore restore cloud-backed records through normal sync.

Repeated sync must be idempotent: stable record IDs map to the same Firestore document, unchanged records do not get a new modification timestamp during a full push, overlapping Android sync operations are serialized, and one Core Data save batches/deduplicates receipt uploads so a receipt with multiple changed line items is sent only once.

### 2026-11-30 follow-up implementation

Cash Memer Android now persists a UUID `syncId` on products and members while retaining the existing numeric Room primary keys (Room v10 → v11 migration backfills UUIDs). Firestore product/member documents use those stable UUIDs, and iOS recognises the shared UUID fields and no longer suppresses product/member writes merely because a record originated on Android. Receipt sync also carries the member UUID alongside Android's local numeric member ID, and restore imports members before receipts so those links can be resolved on the receiving device.

FileWall cloud blobs now use a versioned authenticated chunk container across Android, iOS and Web: `FWIOS002` + a per-file 16-byte salt, followed by ordered AES-256-GCM records with authenticated record type/index and an authenticated final record. Each data chunk is at most 1 MiB. PBKDF2-HMAC-SHA256 remains at 210,000 iterations. Old single-envelope Android/iOS/Web blobs remain readable through legacy decrypt paths. Android and iOS native cloud transfers operate on files rather than whole-file byte arrays; Web encrypts/decrypts Blob slices and uses resumable Storage uploads. Web relies on per-chunk GCM authentication rather than computing a second whole-file digest in memory.

These changes establish stable product/member identity and a common streaming cipher format, but do not by themselves prove live Firebase/device interoperability. Deletion/tombstone parity, migration testing against real pre-existing databases, and end-to-end transfers across all three platforms still require verification.

### Cash Memer implementation update (2026-11-30)

A follow-up Android change now pulls and merges remote product and member documents when they have a valid positive Android numeric ID, compares their update stamps, and pushes only local product/member rows newer than the remote version. Android member rows now have an `updatedAt` field with a Room v9 → v10 migration; existing rows initialize it from `createdAt`. The Android importer intentionally skips UUID-only documents rather than assigning unsafe local IDs. This is an incremental Android-side improvement, not full cross-platform entity identity or deletion parity.

### Cash Memer
- Android's current Firebase sync path has receipt, product, and member serializers and local Room DAOs for all three entity types.
- The inspected Android sync implementation includes receipt import/merge, but member and product cloud reconciliation is not yet demonstrated as complete in both directions.
- iOS has Core Data push paths for receipts, members, and products. The inspected member/product push paths skip records recognized as Android mirrors; the iOS bulk push and Android collection mapping therefore need a single, explicit interoperable contract.
- Android models use numeric local IDs while iOS models use UUIDs. A canonical ID/alias migration is required before safely merging all entities and preserving receipt-to-member references.
- Receipt interoperability work was committed in the consumer repositories, but this does not prove complete member/product parity or successful device-to-device operation.

### FileWall
- Android and iOS already use a shared cloud-manifest/storage concept and an interoperable encrypted payload approach.
- The inspected iOS implementation has a 200 MiB limit and materializes plaintext file data before encryption/upload. That does not satisfy the large-file streaming requirement.
- File type handling should remain generic: metadata category labels may classify a file for UI, but must not gate content transfer by extension.
- FileWall Web must be included in the same versioned schema and binary payload tests; Android/iOS parity alone is insufficient.

### Verification boundary
- Source changes and CI builds must be cited by commit and workflow when the status is updated.
- Real Google authentication, Firebase security rules, cross-device import, decryption, and end-to-end data integrity require testing with the actual configured project and physical clients.
- Until the full acceptance matrix passes, Cash Memer full-data sync and FileWall all-format sync remain partial / needs-verification.

## 10. Definition of done

The work is complete only when all of the following are true:

- Cash Memer receipts, members, products, price-list state, relationships, edits, and deletions sync Android ↔ iOS.
- FileWall arbitrary file bytes and metadata sync Android ↔ iOS ↔ Web, including files larger than 200 MiB within documented provider limits.
- Transfers are encrypted, integrity-checked, resumable, idempotent, and bounded-memory.
- Offline edits, retries, conflicts, account switching, and tombstones behave consistently.
- No existing user data is silently discarded during migration.
- Native builds, unit/integration tests, Firebase rules tests, and real-device end-to-end acceptance tests pass.
- The parity matrix reflects actual evidence, not intended behavior.
