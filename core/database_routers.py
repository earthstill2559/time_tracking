
class MonitoringRouter:

    def db_for_read(self, model, **hints):
        if model._meta.app_label == "monitoring":
            return "timescale"

        return "default"

    def db_for_write(self, model, **hints):
        if model._meta.app_label == "monitoring":
            return "timescale"

        return "default"

    def allow_relation(self, obj1, obj2, **hints):
        db_set = {"default", "timescale"}

        if obj1._state.db in db_set and obj2._state.db in db_set:
            return obj1._state.db == obj2._state.db

        return None

    def allow_migrate(self, db, app_label, **hints):
        if app_label == "monitoring":
            return db == "timescale"

        return db == "default"
