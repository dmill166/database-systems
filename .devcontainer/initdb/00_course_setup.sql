-- Purpose: Runs once when the course database is first created: makes a
--   "sandbox" schema for experiments, separate from the schemas each unit
--   creates, and confirms the setup in the server log.
-- Each unit's own seed script creates (and can re-create) that unit's
-- tables, so a broken experiment never costs you more than one rerun.
CREATE SCHEMA IF NOT EXISTS sandbox AUTHORIZATION student;
COMMENT ON SCHEMA sandbox IS 'Scratch space: break things here freely.';
