-- Initialize Row-Level Security for multi-tenant isolation
-- This script runs automatically when PostgreSQL container starts

-- Enable RLS on all multi-tenant tables

ALTER TABLE advertisers ENABLE ROW LEVEL SECURITY;
ALTER TABLE publishers ENABLE ROW LEVEL SECURITY;
ALTER TABLE users ENABLE ROW LEVEL SECURITY;

-- Create RLS policies for advertisers
CREATE POLICY advertiser_isolation ON advertisers
    USING (seat_id = current_setting('app.seat_id', true));

-- Create RLS policies for publishers
CREATE POLICY publisher_isolation ON publishers
    USING (seat_id = current_setting('app.seat_id', true));

-- Create RLS policies for users
CREATE POLICY user_isolation ON users
    USING (
        seat_id = current_setting('app.seat_id', true)
        OR role = 'super_admin'
    );

-- Grant necessary permissions
GRANT ALL ON ALL TABLES IN SCHEMA public TO nexus;
GRANT ALL ON ALL SEQUENCES IN SCHEMA public TO nexus;

-- Note: Campaigns, Adsets, Ads will be isolated through advertiser_id foreign key
-- The application layer enforces this by filtering through advertiser ownership
