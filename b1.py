"""
 Lỗi về import
from math import *: Import toàn bộ gây ô nhiễm namespace, dễ trùng tên với biến/hàm khác.
 Nên import cụ thể: from math import sqrt.

 Lỗi về tính khoảng cách
Công thức tính khoảng cách chỉ lấy chênh lệch lat/lon rồi nhân hệ số 111km/độ.
Sai số lớn vì không tính độ cong Trái Đất.
 Nên dùng công thức Haversine.

 Lỗi về tạo thư mục
os.mkdir("logs"): Nếu thư mục đã tồn tại sẽ văng lỗi FileExistsError.
 Nên dùng os.makedirs("logs", exist_ok=True).

 Lỗi về đặt tên biến
Biến x, y, d quá chung chung, khó hiểu.
 Nên đặt tên rõ ràng: delta_lat, delta_lon, distance_km.

 Lỗi về giả định tốc độ
Giả định tốc độ cố định 60km/h cho mọi tuyến là quá đơn giản, không thực tế.
 Nên cho phép cấu hình tốc độ hoặc thêm buffer thời gian.

 Lỗi về kiểm tra deadline
Code chỉ tính ETA nhưng không kiểm tra xem ETA có vượt quá deadline hay không.
 Nên thêm logic cảnh báo chuyến trễ.
"""
from math import radians, sin, cos, sqrt, atan2
import os
import datetime

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c

shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"},
    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"},
]

os.makedirs("logs", exist_ok=True)

for s in shipments:
    distance_km = haversine(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
    dep_time = datetime.datetime.strptime(s["depart"], "%Y-%m-%d %H:%M:%S")
    hours_needed = distance_km / 60
    eta = dep_time + datetime.timedelta(hours=hours_needed)
    print(f"Xe {s['id']} - KC: {distance_km:.2f}km - ETA: {eta}")