from VmInstance import VmInstance
from gpuinstance import GpuInstance
from vminstanceRegistry import vminstanceRegistry

class Client:

#   vm1 = VmInstance("Linux", "Python", "Prometheus", "vm1", "192.168.1.100")
#   vm2 = vm1.clone()

#  gm1 = GpuInstance("Linux", "Python", "Prometheus", "gpu1", "192.168.1.101", "NVIDIA GeForce RTX 3080")
#  gm2 = gm1.clone()

#   def  createcopy(self, vm_instance):
#     if isinstance(vm_instance, VmInstance):
#             return vm_instance.clone()
#     elif isinstance(vm_instance, GpuInstance):
#             return vm_instance.clone()
 @staticmethod
 def fillregistry(registry):
  ubuntuinstance = VmInstance("Linux", "Python", "Prometheus", "vm1", "192.168.1.100")
  registry.register_instance("backend-server-v1",ubuntuinstance)
  gpuinstance =  GpuInstance("Linux", "Python", "Prometheus", "gpu1", "192.168.1.101", "NVIDIA GeForce RTX 3080")
  registry.register_instance("gpu-instance-v2",gpuinstance)

registry = vminstanceRegistry()
Client.fillregistry(registry)

instance = registry.getVmInstance("backend-server-v1")
print(instance)
  

