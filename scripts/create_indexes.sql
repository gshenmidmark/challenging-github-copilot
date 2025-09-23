-- Optional index to support partition/order access patterns.
-- Because wine_year is derived, we index on name along with region/variety.
CREATE INDEX IF NOT EXISTS idx_wines_region_variety_name ON wines(region, variety, name);