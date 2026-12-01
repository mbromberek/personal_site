CREATE SCHEMA COMINGUP;

GRANT SELECT,INSERT,UPDATE,DELETE ON ALL TABLES IN SCHEMA comingup TO app_role;
GRANT USAGE on SCHEMA comingup to app_role;
GRANT USAGE, SELECT ON ALL SEQUENCES in SCHEMA comingup TO app_role;

CREATE SEQUENCE comingup.event_id_seq START 1;
CREATE SEQUENCE comingup.tag_id_seq START 1;


CREATE TABLE comingup.event(
    id integer DEFAULT nextval('comingup.event_id_seq'::regclass) PRIMARY KEY,
    user_id integer NOT NULL REFERENCES fitness."user"(id),
    dateTime timestamp,
    name varchar(255) NOT NULL,
    archived boolean not null default false,
    eventTz varchar(255),
    remaining_unit varchar(255),
    is_full_day boolean not null default true,
    isrt_ts timestamp without time zone DEFAULT now() NOT NULL
);
--CREATE UNIQUE INDEX event_pkey ON comingup.event(id int4_ops);

CREATE TABLE comingup.tag (
    id integer DEFAULT nextval('comingup.tag_id_seq'::regclass) PRIMARY KEY,
    user_id integer NOT NULL REFERENCES fitness."user"(id),
    name varchar(255) NOT NULL,
    sortOrder integer ,
    isrt_ts timestamp without time zone DEFAULT now() NOT NULL
);
--CREATE UNIQUE INDEX tag_pkey ON comingup.tag(id int4_ops);
CREATE UNIQUE INDEX tag_nm_idx ON comingup.tag(user_id int4_ops, name text_ops);

CREATE TABLE comingup.event_tag(
    tag_id integer NOT NULL REFERENCES comingup.tag(id),
    event_id integer NOT NULL REFERENCES comingup.event(id),
    user_id integer NOT NULL REFERENCES fitness."user"(id),
    isrt_ts timestamp without time zone DEFAULT now() NOT NULL
);

CREATE UNIQUE INDEX event_tag_unique ON comingup.event_tag(event_id int4_ops, tag_id int4_ops);
