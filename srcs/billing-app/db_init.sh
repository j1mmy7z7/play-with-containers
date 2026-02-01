#!/usr/bin/env bash


# this are the environment variables which need to be set
PGDATA=$PGDATA
PGDATABASENAME=$PGDATABASENAME
PGUSERNAME=$PGUSERNAME
PGPASSWD=$PGPASSWD


export PATH=/usr/lib/postgresql/${PG_MAJOR}/bin:$PATH
# enure remote connection and authentication
_pg_adjut_config()
{
    echo "listen_addresses='*'" >> ${PGDATA}/postgresql.conf
    echo "host all all 0.0.0.0/0 md5" >> ${PGDATA}/pg_hba.conf
}


# create the database and the user
_pg_create_database_and_user()
{
    psql -c "create user ${PGUSERNAME} with login password '${PGPASSWD}'" postgres
    psql -c "create database ${PGDATABASENAME} with owner = ${PGUSERNAME}" postgres
    psql -c "grant all on schema public to ${PGUSERNAME}" postgres
}

# start the PostgreSQL instance
_pg_prestart()
{
    pg_ctl -D ${PGDATA} -w start
}

# start postgres and do not disconnect
# required for docker
_pg_start()
{
    postgres "-D" "${PGDATA}"
}


# initdb a new cluster
_pg_initdb()
{
    initdb -D ${PGDATA} --data-checksums
}

_pg_stop()
{
     pg_ctl -D ${PGDATA} -w stop
}


_pg_init_and_start()
{
    # initialize a new cluster
    _pg_initdb
    _pg_adjut_config
   # start the new cluster
    _pg_prestart
    # set username and password
    _pg_create_database_and_user

}

# check if $PGDATA exists
if [ -e ${PGDATA} ]; then
    # when $PGDATA exists we need to check if there are files
    # because when there are files we do not want to initdb
    if [ -e "${PGDATA}/base" ]; then
        # when there is the base directory this
        # probably is a valid PostgreSQL cluster
        # so we just start it
        _pg_prestart
    else
        # when there is no base directory then we
        # should be able to initialize a new cluster
        # and then start it
        _pg_init_and_start
    fi
else
    # initialze and start the new cluster
    _pg_init_and_start
    # create PGDATA
    mkdir -p ${PGDATA}
fi

_pg_stop
_pg_start
