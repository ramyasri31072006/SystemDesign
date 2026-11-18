
from VmInstance import VmInstance


class GpuInstance(VmInstance):
  def __init__(self, os, language, monitoring_tool, name, ip_address, gpu_type):
    super().__init__(os, language, monitoring_tool, name, ip_address)
    self.gpu_type = gpu_type

  @property
  def gpu_type(self):
        return self._gpu_type

  @gpu_type.setter
  def gpu_type(self, gpu_type):
        self._gpu_type = gpu_type

  def clone(self):
    return GpuInstance(
        os=self.os,
        language=self.runtime,
        monitoring_tool=self.monitoringagent,
        name=self.hostname,
        ip_address=self.ipaddress,
        gpu_type=self.gpu_type
    )