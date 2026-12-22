-- MySQL 8. Run in a fresh session on a stable V35 snapshot before upgrading.
-- One row per legacy grant and candidate business. Totals repeat on each row.
-- A null grant_id means no detail. Use totals only when report_status = READY.
-- V36 archives every listed grant without copying it to any membership.
-- REVIEW_BUSINESS means confirm need and destination before explicit assignment.
-- KEEP_DENIED takes priority. HOLD_INACTIVE and ROLE_COVERED need no new grant now.
-- Save the result securely for comparison with V36_GRANT_REVIEW.sql.
START TRANSACTION READ ONLY;

WITH history AS (
    SELECT MAX(CASE WHEN success = 1 THEN CAST(version AS UNSIGNED) END) AS schema_version,
           COUNT(CASE WHEN success = 0 THEN 1 END) AS failures
    FROM flyway_schema_history
    WHERE version IS NOT NULL
),
multi AS (
    -- V36 counts every membership, including suspended and inactive ones.
    -- V15 enforces one membership per user and business.
    SELECT user_id, COUNT(*) AS membership_count
    FROM membership
    GROUP BY user_id
    HAVING COUNT(*) > 1
),
candidates AS (
    SELECT g.id AS grant_id, g.user_id, g.permission_id, p.name AS permission_name,
           u.membership_count, m.business_id, b.business_name,
           m.id AS membership_id, m.status AS membership_status,
           EXISTS (
               SELECT 1 FROM user_denied_permissions d
               WHERE d.user_id = g.user_id AND d.permission_id = g.permission_id
           ) AS denied,
           EXISTS (
               SELECT 1 FROM membership_role mr
               JOIN role_permission rp ON rp.role_id = mr.role_id
               WHERE mr.membership_id = m.id AND rp.permission_id = g.permission_id
           ) AS membership_role_grant,
           EXISTS (
               SELECT 1 FROM user_roles ur
               JOIN role_permission rp ON rp.role_id = ur.role_id
               WHERE ur.user_id = g.user_id AND rp.permission_id = g.permission_id
           ) AS account_role_grant,
           b.id IS NULL OR p.id IS NULL AS missing_reference
    FROM multi u
    JOIN user_allowed_permissions g ON g.user_id = u.user_id
    JOIN membership m ON m.user_id = u.user_id
    LEFT JOIN business b ON b.id = m.business_id
    LEFT JOIN permission p ON p.id = g.permission_id
    JOIN history h ON h.schema_version = 35 AND h.failures = 0
),
decisions AS (
    SELECT c.*,
           CASE
               WHEN denied THEN 'KEEP_DENIED'
               WHEN missing_reference THEN 'CHECK_REFERENCE'
               WHEN membership_status <> 'ACTIVE' THEN 'HOLD_INACTIVE'
               WHEN membership_role_grant OR account_role_grant THEN 'ROLE_COVERED'
               ELSE 'REVIEW_BUSINESS'
           END AS review_action
    FROM candidates c
),
totals AS (
    SELECT COUNT(DISTINCT user_id) AS affected_users,
           COUNT(DISTINCT grant_id) AS grants_without_auto_copy,
           COUNT(DISTINCT CASE WHEN review_action = 'REVIEW_BUSINESS' THEN grant_id END)
               AS grants_needing_decision
    FROM decisions
)
SELECT CASE WHEN h.schema_version = 35 AND h.failures = 0 THEN 'READY'
            ELSE 'STOP_CHECK_FLYWAY' END AS report_status,
       h.schema_version, t.*, d.*
FROM history h
CROSS JOIN totals t
LEFT JOIN decisions d ON TRUE
ORDER BY d.user_id, d.grant_id, d.business_id;

COMMIT;
