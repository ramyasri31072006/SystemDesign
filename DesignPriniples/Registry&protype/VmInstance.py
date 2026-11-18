from Prototype import Prototype


# Implementing Prototype Pattern
class VmInstance(Prototype):

    def __init__(self, os, runtime, monitoringagent, hostname, ipaddress):
        self.os = os
        self.runtime = runtime
        self.monitoringagent = monitoringagent
        self.hostname = hostname
        self.ipaddress = ipaddress

    def clone(self):
        return VmInstance(
            os=self.os,
            runtime=self.runtime,
            monitoringagent=self.monitoringagent,
            hostname=self.hostname,
            ipaddress=self.ipaddress
        )

    @property
    def os(self):
        return self._os

    @os.setter
    def os(self, os):
        self._os = os

    @property
    def runtime(self):
        return self._runtime

    @runtime.setter
    def runtime(self, runtime):
        self._runtime = runtime

    @property
    def monitoringagent(self):
        return self._monitoringagent

    @monitoringagent.setter
    def monitoringagent(self, monitoringagent):
        self._monitoringagent = monitoringagent

    @property
    def hostname(self):
        return self._hostname

    @hostname.setter
    def hostname(self, hostname):
        self._hostname = hostname

    @property
    def ipaddress(self):
        return self._ipaddress

    @ipaddress.setter
    def ipaddress(self, ipaddress):
        self._ipaddress = ipaddress
    def __str__(self):
        return (
            f"OS: {self.os}, "
            f"Runtime: {self.runtime}, "
            f"Monitoring: {self.monitoringagent}, "
            f"Hostname: {self.hostname}, "
            f"IP: {self.ipaddress}"
        )