import xml.etree.ElementTree as ET

# 1. Tạo node gốc <company>
root = ET.Element("company")

# 2. Thêm node <name> cho công ty
company_name = ET.SubElement(root, "name")
company_name.text = "GeeksForGeeks Company"

# 3. Tạo danh sách nhân viên (staff) lồng nhau
# Nhân viên 1
staff1 = ET.SubElement(root, "staff", id="1")
ET.SubElement(staff1, "name").text = "Amar Pandey"
ET.SubElement(staff1, "salary").text = "8.5 LPA"

# Nhân viên 2
staff2 = ET.SubElement(root, "staff", id="2")
ET.SubElement(staff2, "name").text = "Akbhar Khan"
ET.SubElement(staff2, "salary").text = "6.5 LPA"

# Nhân viên 3
staff3 = ET.SubElement(root, "staff", id="3")
ET.SubElement(staff3, "name").text = "Anthony Walter"
ET.SubElement(staff3, "salary").text = "3.2 LPA"

# 4. Ghi cấu trúc này ra file .xml
tree = ET.ElementTree(root)
with open("cong_ty.xml", "wb") as f:
    tree.write(f, encoding="utf-8", xml_declaration=True)

print("Đã hoàn thành bài 2.5: Đã tạo file cong_ty.xml thành công!")