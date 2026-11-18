class vminstanceRegistry:

    def __init__(self):
        self.vmInstanceRegistry = {}

    def register_instance(self, instance_id, instance):
        self.vmInstanceRegistry[instance_id] = instance

    def getVmInstance(self, instance_id):
        return self.vmInstanceRegistry.get(instance_id).clone()

    def unregister_instance(self, instance_id):
        if instance_id in self.vmInstanceRegistry:
            del self.vmInstanceRegistry[instance_id]