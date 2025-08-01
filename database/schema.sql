-- Smart Response Generator Database Schema

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Users table to store customer information
CREATE TABLE IF NOT EXISTS users (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    preferred_language VARCHAR(10) DEFAULT 'en',
    account_type VARCHAR(20) DEFAULT 'standard',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Orders table to store customer order information
CREATE TABLE IF NOT EXISTS orders (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id VARCHAR(50) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'processing',
    total_amount DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    estimated_delivery TIMESTAMP WITH TIME ZONE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Interactions table to log all AI interactions
CREATE TABLE IF NOT EXISTS interactions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id VARCHAR(50) NOT NULL,
    query TEXT NOT NULL,
    response TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Index for faster queries
CREATE INDEX IF NOT EXISTS idx_interactions_user_id ON interactions(user_id);
CREATE INDEX IF NOT EXISTS idx_orders_user_id ON orders(user_id);
CREATE INDEX IF NOT EXISTS idx_orders_status ON orders(status);

-- Sample data for testing
INSERT INTO users (id, name, email, preferred_language, account_type)
VALUES 
    ('cust_123', 'John Doe', 'john.doe@example.com', 'en', 'premium'),
    ('cust_456', 'Jane Smith', 'jane.smith@example.com', 'en', 'standard'),
    ('cust_789', 'Carlos Rodriguez', 'carlos.rodriguez@example.com', 'es', 'premium')
ON CONFLICT (id) DO NOTHING;

INSERT INTO orders (user_id, status, total_amount, estimated_delivery)
VALUES 
    ('cust_123', 'processing', 129.99, CURRENT_TIMESTAMP + INTERVAL '2 days'),
    ('cust_123', 'delivered', 79.50, CURRENT_TIMESTAMP - INTERVAL '5 days'),
    ('cust_456', 'shipped', 199.99, CURRENT_TIMESTAMP + INTERVAL '1 day'),
    ('cust_789', 'processing', 349.75, CURRENT_TIMESTAMP + INTERVAL '3 days')
ON CONFLICT DO NOTHING;