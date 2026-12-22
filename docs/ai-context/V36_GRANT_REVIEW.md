# V36 permission reassignment report

## Before V36

Run [V35_GRANT_PREFLIGHT.sql](V35_GRANT_PREFLIGHT.sql) in a fresh MySQL 8 session on a stable V35 snapshot using read-only access. Save the results securely outside Git. Use the results only if report_status is READY. STOP_CHECK_FLYWAY means the version or migration history needs checking. A READY row with a null grant ID means there are no qualifying grants.

The three totals repeat on each row. Read them once. Filter review_action to REVIEW_BUSINESS for the decision list. Group by grant_id and choose only approved membership IDs. A grant with two eligible businesses counts once. The report covers all membership statuses and excludes users with fewer than two memberships. It predicts direct grant migration, not complete access to an endpoint.

KEEP_DENIED preserves an explicit denial. HOLD_INACTIVE defers review until reactivation. ROLE_COVERED indicates that an account or membership role already supplies the permission. CHECK_REFERENCE flags missing business or permission data. Reconcile the saved grant and membership IDs with the post-upgrade query below before applying any decisions.

**Production review remains open.** No verified production snapshot or export was available. Production counts and intended businesses are unknown. No permissions were changed.

| Source | Legacy grants | Archived | Multi-business grants | Decisions |
| --- | ---: | ---: | ---: | --- |
| Local development, V36 | 1 | 0 | 0 | None |
| Synthetic upgrade fixture, V36 | 10 | 8 | 4 | Review two inventory grants and retain two booking denials |
| Production | Unknown | Unknown | Unknown | Obtain a current snapshot or query results |

## Synthetic decision list

These IDs belong only to the isolated upgrade fixture. Alpha is business 101 and Beta is business 202. Each row represents one legacy grant. Neither account has a direct membership grant or membership role granting either permission.

| Grant ID | User ID | Permission | Alpha membership | Beta membership | Recommended action |
| ---: | ---: | --- | --- | --- | --- |
| 3 | 2 | inventory.read | 21 active | 22 active | Confirm whether Alpha, Beta, both or neither need access. Assign only to confirmed memberships. |
| 5 | 3 | inventory.read | 31 active | 32 suspended | Review Alpha independently. Leave Beta unassigned pending a separate decision if reactivated. |
| 4 | 2 | booking.read | 21 denied | 22 denied | Keep both denials. No reassignment. |
| 6 | 3 | booking.read | 31 denied | 32 suspended and denied | Keep both denials, including after reactivation. No reassignment. |

The two inventory grants produce three active candidates and one suspended candidate. The legacy records do not identify an intended business. The earlier temporary Alpha assignment was a test and was removed. Neither active status nor that test establishes entitlement.

## Production review procedure

1. Use an isolated production copy upgraded through V36, or a read-only V36 snapshot. Run [V36_GRANT_REVIEW.sql](V36_GRANT_REVIEW.sql) in MySQL 8. Confirm V36 succeeded. The query returns one row per grant and current membership. Count distinct grant IDs, not joined rows.
2. Compare with membership records at migration time. V36 archived **all** member grants, including those automatically copied for single memberships. A later addition, transfer or removal can change the apparent candidate list. Investigate CHECK_HISTORY and any discrepancy with the original snapshot.
3. For REVIEW_BUSINESS, check the original reason and business owner confirmation. If the role already provides access, avoid an extra override unless independently justified. Keep HOLD_INACTIVE unassigned. Preserve KEEP_DENIED because denial wins. For ALREADY_ASSIGNED confirm the existing scope before closing the row.
4. Record grant ID, user ID, permission, business and membership IDs, decision, reviewer and rationale. Leave unresolved grants archived. Verify approved access in the selected business, denial in other unapproved businesses and no combined permissions without selection for users with multiple active memberships.

## Evidence

The [populated upgrade](TESTING.md#populated-v35-upgrade) covered active and suspended memberships. The report query returned zero development candidates and 12 synthetic rows for eight archived grants, including eight rows for the four multi-business grants. The March dump lacks membership data and contains no grant inserts. V36__membership_permission_overrides.sql counts suspended memberships and copies denials to every existing membership. UserScopeResolver applies denials after grants.
