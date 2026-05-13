from jinja2 import Environment, FileSystemLoader

# Create Jinja environment
ENV = Environment(loader=FileSystemLoader('.'))

# Load the Task 4 template
template = ENV.get_template("template-task4.j2")

# Define a class for interface data
class NetworkInterface(object):

    def __init__(self, description, vlan):
        self.description = description
        self.vlan = vlan

# Create object with interface settings
interface_obj = NetworkInterface(
    "Switch Port",
    10
)

# Render template
output = template.render(interface=interface_obj)

# Print rendered configuration
print(output)
