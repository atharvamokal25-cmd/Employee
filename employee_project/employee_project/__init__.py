try:
    import MySQLdb  # noqa: F401
except ImportError:
    import pymysql

    # Django 6.x requires mysqlclient >= 2.2.1; advertise compatible version info.
    pymysql.version_info = (2, 2, 1, "final", 0)
    pymysql.__version__ = "2.2.1"
    pymysql.install_as_MySQLdb()
