-- MySQL 8, V36. Run on a trusted snapshot. Keep all membership statuses.
-- One row per archived grant and CURRENT candidate membership.
-- Include accounts with fewer than two memberships to detect changes since migration.
START TRANSACTION READ ONLY;
SELECT version, success FROM flyway_schema_history
ORDER BY installed_rank DESC LIMIT 1;

SELECT COUNT(*) AS legacy_rows,
       COALESCE(SUM(archived), 0) AS archived_rows
FROM user_allowed_permissions;

WITH candidates AS (
  SELECT id, business_id, user_id, status,
         COUNT(*) OVER (PARTITION BY user_id) AS memberships
  FROM membership
)
SELECT g.id AS grant_id, g.user_id, g.permission_id, p.name AS permission_name,
       COALESCE(m.memberships, 0) AS current_memberships,
       m.business_id, m.id AS membership_id, m.status,
       a.membership_id IS NOT NULL AS direct_grant,
       d.membership_id IS NOT NULL AS denied,
       EXISTS (
         SELECT 1 FROM membership_role mr
         JOIN role_permission rp ON rp.role_id = mr.role_id
         WHERE mr.membership_id = m.id AND rp.permission_id = g.permission_id
       ) AS granted_by_membership_role,
       CASE
         WHEN m.id IS NULL THEN 'CHECK_HISTORY'
         WHEN d.membership_id IS NOT NULL THEN 'KEEP_DENIED'
         WHEN a.membership_id IS NOT NULL THEN 'ALREADY_ASSIGNED'
         WHEN m.memberships = 1 THEN 'CHECK_HISTORY'
         WHEN m.status <> 'ACTIVE' THEN 'HOLD_INACTIVE'
         ELSE 'REVIEW_BUSINESS'
       END AS review_action
FROM user_allowed_permissions g
LEFT JOIN permission p ON p.id = g.permission_id
LEFT JOIN candidates m ON m.user_id = g.user_id
LEFT JOIN membership_allowed_permissions a
  ON a.membership_id = m.id AND a.permission_id = g.permission_id
LEFT JOIN membership_denied_permissions d
  ON d.membership_id = m.id AND d.permission_id = g.permission_id
WHERE g.archived = TRUE
ORDER BY g.user_id, g.id, m.business_id, m.id;
COMMIT;
