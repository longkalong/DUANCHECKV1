/**
 * CẤU HÌNH CƠ SỞ DỮ LIỆU MÔ PHỎNG & THUẬT TOÁN MÃ HÓA
 */

// Danh sách 6 cán bộ chiến sĩ Công an (Số hiệu CAND 6 chữ số)
const POLICE_OFFICERS = {
  "111111": "Nguyễn Văn A",
  "222222": "Trần Thị B",
  "333333": "Lê Văn C",
  "444444": "Phạm Văn D",
  "555555": "Hoàng Thị E",
  "666666": "Ngô Văn F"
};

// Ánh xạ người quản lý và SĐT chịu trách nhiệm cho từng khoang xe cụ thể
// Khóa dạng: [BKS_XE]-[VỊ_TRÍ]-[KHOANG]
const COMPARTMENT_MANAGERS = {
  // --- XE 1 (14A01582) ---
  "14A01582-LL-1": { name: "Đ/c Nguyễn Văn A", phone: "0912.345.678" },
  "14A01582-LL-2": { name: "Đ/c Trần Thị B", phone: "0987.654.321" },
  "14A01582-LL-3": { name: "Đ/c Lê Văn C", phone: "0901.234.567" },
  "14A01582-LL-4": { name: "Đ/c Phạm Văn D", phone: "0934.567.890" },
  "14A01582-RR-1": { name: "Đ/c Hoàng Thị E", phone: "0945.678.901" },
  "14A01582-RR-2": { name: "Đ/c Ngô Văn F", phone: "0956.789.012" },
  "14A01582-RR-3": { name: "Đ/c Nguyễn Văn A", phone: "0912.345.678" },
  "14A01582-RR-4": { name: "Đ/c Trần Thị B", phone: "0987.654.321" },
  "14A01582-BS-10": { name: "Đ/c Lê Văn C", phone: "0901.234.567" }, // Khoang sau 10

  // --- XE 2 (14A99999) ---
  "14A99999-LL-1": { name: "Đ/c Phạm Văn D", phone: "0934.567.890" },
  "14A99999-LL-2": { name: "Đ/c Hoàng Thị E", phone: "0945.678.901" },
  "14A99999-LL-3": { name: "Đ/c Ngô Văn F", phone: "0956.789.012" },
  "14A99999-LL-4": { name: "Đ/c Nguyễn Văn A", phone: "0912.345.678" },
  "14A99999-RR-1": { name: "Đ/c Trần Thị B", phone: "0987.654.321" },
  "14A99999-RR-2": { name: "Đ/c Lê Văn C", phone: "0901.234.567" },
  "14A99999-RR-3": { name: "Đ/c Phạm Văn D", phone: "0934.567.890" },
  "14A99999-RR-4": { name: "Đ/c Hoàng Thị E", phone: "0945.678.901" },
  "14A99999-BS-10": { name: "Đ/c Ngô Văn F", phone: "0956.789.012" }
};

// Ánh xạ ảnh mẫu chụp thực tế của từng khoang xe để nhân viên tự so sánh đối chiếu
const COMPARTMENT_PHOTOS = {
  // --- XE 1 (14A01582) ---
  "14A01582-LL-1": "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=600",
  "14A01582-LL-2": "https://images.unsplash.com/photo-1582139329536-e7284fece509?w=600",
  "14A01582-LL-3": "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=600",
  "14A01582-LL-4": "https://images.unsplash.com/photo-1516550893923-42d28e5677af?w=600",
  "14A01582-RR-1": "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?w=600",
  "14A01582-RR-2": "https://images.unsplash.com/photo-1504224498597-051545c308ad?w=600",
  "14A01582-RR-3": "https://images.unsplash.com/photo-1504224498597-051545c308ad?w=600",
  "14A01582-RR-4": "https://images.unsplash.com/photo-1516550893923-42d28e5677af?w=600",
  "14A01582-BS-10": "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?w=600",

  // --- XE 2 (14A99999) ---
  "14A99999-LL-1": "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=600",
  "14A99999-LL-2": "https://images.unsplash.com/photo-1582139329536-e7284fece509?w=600",
  "14A99999-LL-3": "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=600",
  "14A99999-LL-4": "https://images.unsplash.com/photo-1516550893923-42d28e5677af?w=600",
  "14A99999-RR-1": "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?w=600",
  "14A99999-RR-2": "https://images.unsplash.com/photo-1504224498597-051545c308ad?w=600",
  "14A99999-RR-3": "https://images.unsplash.com/photo-1504224498597-051545c308ad?w=600",
  "14A99999-RR-4": "https://images.unsplash.com/photo-1516550893923-42d28e5677af?w=600",
  "14A99999-BS-10": "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?w=600"
};

// Danh sách 2 xe chuyên dụng (BKS)
const VEHICLES = {
  "14A01582": {
    name: "Xe chữa cháy số 1",
    model: "Hino Ranger",
    teamCode: "KV4",
    teamName: "Đội CC & CNCH KV4"
  },
  "14A99999": {
    name: "Xe cứu hộ số 2",
    model: "Isuzu Forward",
    teamCode: "KV1",
    teamName: "Đội CC & CNCH KV1"
  }
};

// Danh sách tên đầy đủ của loại thiết bị viết tắt
const EQUIPMENT_TYPES = {
  "MB01": "Máy bơm số 01",
  "LA001": "Lăng A số 001",
  "VA001": "Vòi A số 001",
  "RDN003": "Rìu đa năng số 003",
  "SCBA010": "Bộ mặt nạ phòng độc cách ly số 10"
};

// Danh sách 10 thiết bị phân bổ trên 2 xe (mỗi thiết bị chỉ ở trên 1 xe)
// Mã code dạng: [BKS_8_KÝ_TỰ][VỊ_TRÍ_2_KÝ_TỰ][KHOANG_1_KÝ_TỰ][LOẠI_THIẾT_BỊ]
// Vị trí: LL (Trái), RR (Phải), BS (Đằng sau). Khoang sau (10) ký hiệu là 0 ở vị trí thứ 11.
const EQUIPMENT_DB = {
  // --- THIẾT BỊ TRÊN XE 1 (14A01582) ---
  "14A01582LL3MB01": {
    name: "Máy bơm số 01",
    type: "MB01",
    vehicle: "14A01582",
    position: "LL", // Trái
    compartment: "3", // Khoang 3
    status: "Hoạt động tốt",
    lastMaintenance: "12/06/2026",
    lastInspector: "111111", // Cán bộ kiểm tra gần nhất
    fuel: "85%",
    image: "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=300" // Ảnh mẫu bơm nước
  },
  "14A01582LL1LA001": {
    name: "Lăng A số 001",
    type: "LA001",
    vehicle: "14A01582",
    position: "LL", // Trái
    compartment: "1", // Khoang 1
    status: "Hoạt động tốt",
    lastMaintenance: "10/06/2026",
    lastInspector: "222222",
    fuel: "Không áp dụng",
    image: "https://images.unsplash.com/photo-1516550893923-42d28e5677af?w=300" // Ảnh vòi rồng cứu hỏa
  },
  "14A01582RR2VA001": {
    name: "Vòi A số 001",
    type: "VA001",
    vehicle: "14A01582",
    position: "RR", // Phải
    compartment: "2", // Khoang 2
    status: "Hoạt động tốt",
    lastMaintenance: "08/06/2026",
    lastInspector: "333333",
    fuel: "Không áp dụng",
    image: "https://images.unsplash.com/photo-1582139329536-e7284fece509?w=300"
  },
  "14A01582BS0RDN003": {
    name: "Rìu đa năng số 003",
    type: "RDN003",
    vehicle: "14A01582",
    position: "BS", // Đằng sau
    compartment: "10", // Khoang 10 (ký hiệu 0 ở vị trí thứ 11)
    status: "Có vết xước nhẹ trên cán",
    lastMaintenance: "05/06/2026",
    lastInspector: "444444",
    fuel: "Không áp dụng",
    image: "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?w=300"
  },
  "14A01582RR3SCBA010": {
    name: "Bộ mặt nạ phòng độc cách ly số 10",
    type: "SCBA010",
    vehicle: "14A01582",
    position: "RR", // Phải
    compartment: "3", // Khoang 3
    status: "Hoạt động tốt",
    lastMaintenance: "15/06/2026",
    lastInspector: "111111",
    fuel: "Bình khí 92%",
    image: "https://images.unsplash.com/photo-1504224498597-051545c308ad?w=300"
  },

  // --- THIẾT BỊ TRÊN XE 2 (14A99999) ---
  "14A99999LL2MB01": {
    name: "Máy bơm số 01",
    type: "MB01",
    vehicle: "14A99999",
    position: "LL",
    compartment: "2",
    status: "Hoạt động tốt",
    lastMaintenance: "11/06/2026",
    lastInspector: "555555",
    fuel: "90%",
    image: "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=300"
  },
  "14A99999LL4LA001": {
    name: "Lăng A số 001",
    type: "LA001",
    vehicle: "14A99999",
    position: "LL",
    compartment: "4",
    status: "Bị bám bẩn nhẹ đầu phun",
    lastMaintenance: "09/06/2026",
    lastInspector: "666666",
    fuel: "Không áp dụng",
    image: "https://images.unsplash.com/photo-1516550893923-42d28e5677af?w=300"
  },
  "14A99999RR1VA001": {
    name: "Vòi A số 001",
    type: "VA001",
    vehicle: "14A99999",
    position: "RR",
    compartment: "1",
    status: "Hoạt động tốt",
    lastMaintenance: "07/06/2026",
    lastInspector: "222222",
    fuel: "Không áp dụng",
    image: "https://images.unsplash.com/photo-1582139329536-e7284fece509?w=300"
  },
  "14A99999BS0RDN003": {
    name: "Rìu đa năng số 003",
    type: "RDN003",
    vehicle: "14A99999",
    position: "BS",
    compartment: "10",
    status: "Hoạt động tốt",
    lastMaintenance: "04/06/2026",
    lastInspector: "333333",
    fuel: "Không áp dụng",
    image: "https://images.unsplash.com/photo-1508739773434-c26b3d09e071?w=300"
  },
  "14A99999RR4SCBA010": {
    name: "Bộ mặt nạ phòng độc cách ly số 10",
    type: "SCBA010",
    vehicle: "14A99999",
    position: "RR",
    compartment: "4",
    status: "Hoạt động tốt",
    lastMaintenance: "14/06/2026",
    lastInspector: "111111",
    fuel: "Bình khí 95%",
    image: "https://images.unsplash.com/photo-1504224498597-051545c308ad?w=300"
  }
};

// Hàm chuyển đổi mã QR vật lý sang mã chuẩn hệ thống (BKS + vị trí)
// Hỗ trợ cả mã xe (13 ký tự) và mã thiết bị (20 ký tự)
// Ví dụ: SFIWJG865NSI7 -> 14A01582
// Ví dụ: SFIWJG865NSI7LL3MB01 -> 14A01582LL3MB01
function parsePhysicalQrCode(qrCode) {
  if (!qrCode) return "";
  const upperCode = qrCode.toUpperCase().trim();
  
  // Trích xuất mã xe vật lý (13 ký tự đầu)
  const vehicleToken = upperCode.substring(0, 13);
  const realBks = QR_TOKEN_MAP[vehicleToken];
  
  if (!realBks) return ""; // Không tìm thấy xe tương ứng
  
  if (upperCode.length > 13) {
    // Trả về mã thiết bị chuẩn hệ thống (BKS + hậu tố vị trí)
    return realBks + upperCode.substring(13);
  }
  
  return realBks;
}

// Thuật toán mã hóa & giải mã chuỗi ký tự (Base36 Custom Cipher)
const ALPHABET_36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";

function obfuscateCode(text) {
  if (!text) return "";
  let result = "";
  const uppercaseText = text.toUpperCase();
  for (let i = 0; i < uppercaseText.length; i++) {
    let val = (uppercaseText.charCodeAt(i) * 31 + i * 7) % 1296; // 1296 = 36 * 36
    let q = Math.floor(val / 36);
    let r = val % 36;
    result += ALPHABET_36[q] + ALPHABET_36[r];
  }
  return result;
}

function deobfuscateCode(hash) {
  if (!hash || hash.length % 2 !== 0) return "";
  let result = "";
  const uppercaseHash = hash.toUpperCase();
  for (let i = 0; i < uppercaseHash.length; i += 2) {
    let q = ALPHABET_36.indexOf(uppercaseHash[i]);
    let r = ALPHABET_36.indexOf(uppercaseHash[i + 1]);
    if (q === -1 || r === -1) return "";
    let val = q * 36 + r;
    let charIndex = i / 2;
    
    // Tìm mã ASCII tương ứng thỏa mãn phương trình
    let found = false;
    for (let code = 32; code <= 126; code++) {
      if ((code * 31 + charIndex * 7) % 1296 === val) {
        result += String.fromCharCode(code);
        found = true;
        break;
      }
    }
    if (!found) return ""; // Không tìm thấy ký tự hợp lệ
  }
  return result;
}
