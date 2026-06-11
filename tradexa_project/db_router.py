"""
Database Router for Tradexa Project.

This router directs database queries to the correct database:
  - products_app models  --> 'products_db'  (products_db.sqlite3)
  - everything else      --> 'default'      (users_db.sqlite3)
"""


class AppDatabaseRouter:
    """
    A simple database router that routes:
      - All models from 'products_app' to the 'products_db' database.
      - All other models (users_app, admin, auth, etc.) to the 'default' database.
    """

    # The app whose models should go to the secondary database
    PRODUCTS_APP = 'products_app'

    def db_for_read(self, model, **hints):
        """Point read queries to the right database."""
        if model._meta.app_label == self.PRODUCTS_APP:
            return 'products_db'
        return 'default'

    def db_for_write(self, model, **hints):
        """Point write queries to the right database."""
        if model._meta.app_label == self.PRODUCTS_APP:
            return 'products_db'
        return 'default'

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow relations only if both models are on the same database.
        Since User→Post foreign key is model-level only (no DB constraint),
        this is fine — Django won't try to enforce it at the DB layer.
        """
        db_set = {'default', 'products_db'}
        if obj1._state.db in db_set and obj2._state.db in db_set:
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Ensure that products_app migrations run on 'products_db',
        and all other migrations run on 'default'.
        """
        if app_label == self.PRODUCTS_APP:
            return db == 'products_db'
        return db == 'default'
