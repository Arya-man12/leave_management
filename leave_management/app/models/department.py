class DepartmentModel:
    collection_name = "departments"

    @staticmethod
    def schema():
        return {
            "id": str,
            "name": str,
            "manager_id": str,
        }
