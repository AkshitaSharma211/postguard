INSERT INTO posts (title, content, status, flagged_reasons) VALUES
('My first draft', 'This is a draft post that has not been submitted for review yet.', 'draft', NULL),
('Short note', 'Too short', 'flagged', '["Content must be at least 50 characters"]'),
('Ready to go', 'This post passed all the moderation checks and is waiting to be published.', 'approved', NULL),
('Hello readers', 'This post was reviewed, approved and published, so it can only be read.', 'published', NULL);
