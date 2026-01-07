from xml.dom import minidom

# Tai va phan tich file XML
# Luu y: Ban can tao file sample.xml voi noi dung o Bai 2.3 truoc khi chay
doc = minidom.parse("sample.xml")

# In ra ten cua node goc de kiem tra
print("Node goc:", doc.documentElement.nodeName)