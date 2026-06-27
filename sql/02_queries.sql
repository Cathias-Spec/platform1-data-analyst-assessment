-- 1. How many cameras are currently online vs offline in each suburb?
SELECT 
    s.suburb_name,
    SUM(c.is_online) AS online_cameras,
    SUM(c.is_offline) AS offline_cameras,
    COUNT(*) AS total_cameras
FROM cameras c
JOIN suburbs s ON c.suburb_id = s.suburb_id
GROUP BY s.suburb_name
ORDER BY s.suburb_name;


-- 2. Which cameras currently have more than one issue logged against them?
SELECT 
    c.camera_ref,
    c.camera_name,
    COUNT(i.issue_id) AS issue_count
FROM cameras c
JOIN camera_issues i ON c.camera_id = i.camera_id
GROUP BY c.camera_id, c.camera_ref, c.camera_name
HAVING COUNT(i.issue_id) > 1
ORDER BY issue_count DESC;


-- 3. Which suburbs have more than 3 offline cameras?
SELECT 
    s.suburb_name,
    COUNT(*) AS offline_camera_count
FROM cameras c
JOIN suburbs s ON c.suburb_id = s.suburb_id
WHERE c.is_offline = 1
GROUP BY s.suburb_name
HAVING COUNT(*) > 3
ORDER BY offline_camera_count DESC;


-- 4. List all cameras, including those with no issues recorded.
SELECT 
    c.camera_ref,
    c.camera_name,
    s.suburb_name,
    c.calculated_status,
    i.issue_type,
    i.issue_notes,
    i.issue_status,
    i.priority
FROM cameras c
JOIN suburbs s ON c.suburb_id = s.suburb_id
LEFT JOIN camera_issues i ON c.camera_id = i.camera_id
ORDER BY s.suburb_name, c.camera_ref;
