def create_prescription(user_role: str):
    if user_role != "doctor":
        return None, "Không đủ quyền hạn"
    return {"message": "Đơn thuốc đã được ký thành công"}, None

def view_prescriptions(user_role: str):
    if user_role not in ["doctor", "pharmacist"]:
        return None, "Không đủ quyền hạn"
    return {"message": "Danh sách đơn thuốc"}, None
