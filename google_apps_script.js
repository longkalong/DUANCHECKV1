/**
 * GOOGLE APPS SCRIPT - BỘ NÃO KẾT NỐI GOOGLE SHEETS VỚI WEB VÀ DISCORD
 * (MÃ NGUỒN SẠCH - NẠP DỮ LIỆU ĐỘNG TỪ GOOGLE SHEET CỦA BẠN)
 * 
 * HƯỚNG DẪN SAO CHÉP:
 * 1. Mở file Google Sheet chính chứa 3 tab: "danh_muc_xe", "danh_muc_thiet_bi", "anh_khoang".
 * 2. Chọn Tiện ích mở rộng (Extensions) > Apps Script.
 * 3. Xóa hết code trong file "Mã.gs" mặc định của Google Sheet.
 * 4. Copy (Sao chép) toàn bộ nội dung của file này và dán vào đó.
 * 5. Cập nhật biến DISCORD_WEBHOOK_URL ở dòng dưới bằng link Webhook Discord của bạn.
 * 6. Lưu lại (phím tắt Ctrl+S hoặc Cmd+S).
 * 7. Bấm nút "Triển khai" (Deploy) > "Triển khai mới" (New deployment) > Chọn loại "Ứng dụng khách Web" (Web app):
 *    - Cấu hình: Thực thi dưới tên của bạn (Me), Người có quyền truy cập: Bất kỳ ai (Anyone).
 *    - Copy URL của Web App nhận được và dán vào biến `GOOGLE_SCRIPT_API_URL` ở tệp `trang2.html` và bot Discord.
 */

// CẤU HÌNH WEBHOOK DISCORD CỦA BẠN TẠI ĐÂY
const DISCORD_WEBHOOK_URL = "YOUR_DISCORD_WEBHOOK_URL_HERE";

// Định dạng cột trong tab Chi tiết ngày (Chi tiết dd-MM-yyyy)
const DET_COL_CODE = 1;       // Cột A: Mã thiết bị
const DET_COL_NAME = 2;       // Cột B: Tên thiết bị
const DET_COL_TASK1 = 3;      // Cột C: Việc 1 (Sẵn sàng)
const DET_COL_TASK2 = 4;      // Cột D: Việc 2 (Hỏng)
const DET_COL_TASK3 = 5;      // Cột E: Việc 3 (Năng lượng)
const DET_COL_NOTE = 6;       // Cột F: Ghi chú
const DET_COL_STATUS = 7;     // Cột G: Trạng thái
const DET_COL_TIME = 8;       // Cột H: Cập nhật cuối
const DET_COL_INSPECTOR = 9;  // Cột I: Người kiểm tra
const DET_COL_ENERGY = 10;    // Cột J: Giá trị năng lượng cụ thể

// Định dạng cột trong tab Thống kê ngày (Thống kê dd-MM-yyyy)
const STAT_COL_STT = 1;
const STAT_COL_VEHICLE = 2;   // Cột B: Mã xe (BKS)
const STAT_COL_NAME = 3;      // Cột C: Tên xe
const STAT_COL_PROGRESS = 4;  // Cột D: Tiến độ (VD: 3/5)
const STAT_COL_STATUS = 5;    // Cột E: Trạng thái (Hoàn thành / Chưa hoàn thành)
const STAT_COL_INSPECTOR = 6; // Cột F: Cán bộ kiểm tra cuối
const STAT_COL_TIME = 7;      // Cột G: Thời gian hoàn tất
const STAT_COL_TEAM = 8;      // Cột H: Đội khu vực
const STAT_COL_FUEL = 9;      // Cột I: Nhiên liệu xe
const STAT_COL_WATER = 10;    // Cột J: Lượng nước
const STAT_COL_FOAM = 11;     // Cột K: Lượng bọt

// =========================================================================
// 0. TỰ KHỞI TẠO CÁC TAB DANH MỤC CẤU HÌNH TRỐNG NẾU CHƯA CÓ
// =========================================================================
function initializeCatalogSheets() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  
  // A. Tạo tab danh_muc_xe trống kèm header
  let vehSheet = getSheetByNameRobust(ss, "danh_muc_xe");
  if (!vehSheet) {
    vehSheet = ss.insertSheet("danh_muc_xe");
    vehSheet.appendRow(["BKS Xe", "Tên Phương Tiện", "Model Xe", "Mã Đội", "Tên Đội Khu Vực"]);
    vehSheet.autoResizeColumns(1, 5);
  }
  
  // B. Tạo tab danh_muc_thiet_bi trống kèm header
  let equipSheet = getSheetByNameRobust(ss, "danh_muc_thiet_bi");
  if (!equipSheet) {
    equipSheet = ss.insertSheet("danh_muc_thiet_bi");
    equipSheet.appendRow(["Mã Thiết Bị", "Tên Thiết Bị", "BKS Xe", "Vị Trí", "Khoang", "Cán Bộ Quản Lý", "SĐT Quản Lý", "Ảnh Thiết Bị", "Tài Liệu Hướng Dẫn"]);
    equipSheet.autoResizeColumns(1, 9);
  }
  
  // C. Tạo tab anh_khoang trống kèm header
  let photoSheet = getSheetByNameRobust(ss, "anh_khoang");
  if (!photoSheet) {
    photoSheet = ss.insertSheet("anh_khoang");
    photoSheet.appendRow(["BKS Xe", "Vị Trí", "Khoang", "Ảnh Mẫu Khoang"]);
    photoSheet.autoResizeColumns(1, 4);
  }
  
  // D. Tạo tab cán_bộ trống kèm header nếu chưa có
  let officerSheet = getSheetByNameRobust(ss, "cán_bộ");
  if (!officerSheet) {
    officerSheet = ss.insertSheet("cán_bộ");
    officerSheet.appendRow(["Số Hiệu CAND (6 chữ số)", "Họ Và Tên"]);
    officerSheet.autoResizeColumns(1, 2);
  }
}

// =========================================================================
// TỰ ĐỘNG CHẠY KHI MỞ FILE GOOGLE SHEET (SAU 7H30 SÁNG)
// =========================================================================
function onOpen() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const todayStr = getTodayString(); // Tự động áp dụng logic 7h30 sáng
  
  const detTabName = "Chi tiết " + todayStr;
  let detSheet = getSheetByNameRobust(ss, detTabName);
  
  if (!detSheet) {
    createNewSheetDaily();
    SpreadsheetApp.getUi().alert("Hệ thống đã tự động khởi tạo bảng kiểm tra ngày hôm nay (" + todayStr + ")!");
  }
}

// =========================================================================
// 1. TỰ ĐỘNG TẠO HAI TAB SHEET MỚI HÀNG NGÀY (CHẠY SAU 7H30 SÁNG)
// =========================================================================
function createNewSheetDaily() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const todayStr = getTodayString();
  
  // Đảm bảo các sheet danh mục đã được khởi tạo
  initializeCatalogSheets();
  
  const vehSheet = getSheetByNameRobust(ss, "danh_muc_xe");
  const equipSheet = getSheetByNameRobust(ss, "danh_muc_thiet_bi");
  
  // A. TẠO TRANG THỐNG KÊ HÀNG NGÀY
  const statTabName = "Thống kê " + todayStr;
  let statSheet = getSheetByNameRobust(ss, statTabName);
  if (!statSheet) {
    statSheet = ss.insertSheet(statTabName, 0); // Đưa lên đầu tiên
    
    // Ghi tiêu đề thống kê
    const statHeaders = ["STT", "Mã Xe (BKS)", "Tên Phương Tiện", "Tiến Độ Kiểm Tra", "Trạng Thái", "Cán Bộ Kiểm Tra Cuối", "Thời Gian Cập Nhật", "Đội Khu Vực", "Nhiên Liệu Xe", "Lượng Nước", "Lượng Bọt"];
    statSheet.appendRow(statHeaders);
    
    // Định dạng header
    const headerRange = statSheet.getRange(1, 1, 1, statHeaders.length);
    headerRange.setFontWeight("bold");
    headerRange.setBackground("#0f172a");
    headerRange.setFontColor("#ffffff");
    headerRange.setHorizontalAlignment("center");
    
    // Đọc danh mục xe để điền động
    const lastRowVeh = vehSheet.getLastRow();
    if (lastRowVeh > 1) {
      const vehs = vehSheet.getRange(2, 1, lastRowVeh - 1, 5).getValues();
      for (let i = 0; i < vehs.length; i++) {
        const bks = vehs[i][0].toString();
        const name = vehs[i][1].toString();
        const model = vehs[i][2].toString();
        const teamCode = vehs[i][3] ? vehs[i][3].toString() : "";
        const teamName = vehs[i][4] ? vehs[i][4].toString() : "";
        const teamDisplay = teamCode ? `${teamName} (${teamCode})` : "";
        
        // Tính tổng thiết bị của xe này
        const totalEquipCount = getEquipCountForVehicle(bks);
        
        statSheet.appendRow([
          i + 1,
          bks,
          name + " (" + model + ")",
          "0/" + totalEquipCount,
          "Chưa hoàn thành",
          "",
          "",
          teamDisplay,
          "--", // Nhiên Liệu Xe
          "--", // Lượng Nước
          "--"  // Lượng Bọt
        ]);
      }
    }
    
    const rowCount = statSheet.getLastRow();
    statSheet.autoResizeColumns(1, statHeaders.length);
    statSheet.getRange("D:D").setNumberFormat("@");
    statSheet.setFrozenRows(1);
    
    if (rowCount > 1) {
      statSheet.getRange(2, 1, rowCount - 1, 1).setHorizontalAlignment("center");
      statSheet.getRange(2, 4, rowCount - 1, 2).setHorizontalAlignment("center");
    }
  }
  
  // B. TẠO TRANG CHI TIẾT HÀNG NGÀY
  const detTabName = "Chi tiết " + todayStr;
  let detSheet = getSheetByNameRobust(ss, detTabName);
  if (!detSheet) {
    detSheet = ss.insertSheet(detTabName, 1); // Đưa ở vị trí số 2
    
    // Ghi tiêu đề chi tiết
    const detHeaders = [
      "Mã Code Thiết Bị", "Tên Thiết Bị / Vị Trí", 
      "Sẵn Sàng Sử Dụng", "Hỏng", "Mức Năng Lượng (Checkbox)", 
      "Ghi Chú Chi Tiết", "Trạng Thái", "Thời Gian Nộp", "Cán Bộ Kiểm Tra",
      "Giá Trị Năng Lượng"
    ];
    detSheet.appendRow(detHeaders);
    
    // Định dạng header
    const headerRange = detSheet.getRange(1, 1, 1, detHeaders.length);
    headerRange.setFontWeight("bold");
    headerRange.setBackground("#0284c7");
    headerRange.setFontColor("#ffffff");
    headerRange.setHorizontalAlignment("center");
    
    // Đọc danh mục thiết bị để điền động
    const lastRowEquip = equipSheet.getLastRow();
    if (lastRowEquip > 1) {
      const equips = equipSheet.getRange(2, 1, lastRowEquip - 1, 3).getValues();
      for (let i = 0; i < equips.length; i++) {
        const code = equips[i][0].toString();
        const name = equips[i][1].toString();
        const bks = equips[i][2].toString();
        
        detSheet.appendRow([
          code,
          name + " (" + bks + ")",
          false, false, false, // 3 Checkboxes
          "",
          "Chưa gửi",
          "",
          "",
          "Không áp dụng" // Mức năng lượng mặc định là Không áp dụng
        ]);
      }
    }
    
    // Thêm định dạng Checkbox
    const lastRow = detSheet.getLastRow();
    if (lastRow > 1) {
      const checkboxRange = detSheet.getRange(2, 3, lastRow - 1, 3);
      checkboxRange.insertCheckboxes();
      detSheet.getRange(2, 7, lastRow - 1, 1).setHorizontalAlignment("center");
    }
    
    detSheet.autoResizeColumns(1, detHeaders.length);
    detSheet.setFrozenRows(1);
  }
}

// Hàm bổ trợ: Đếm số lượng thiết bị của một xe từ danh mục
function getEquipCountForVehicle(vehicleBks) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const equipSheet = getSheetByNameRobust(ss, "danh_muc_thiet_bi");
  if (!equipSheet) return 0;
  
  const lastRow = equipSheet.getLastRow();
  if (lastRow <= 1) return 0;
  
  const data = equipSheet.getRange(2, 3, lastRow - 1, 1).getValues();
  let count = 0;
  for (let i = 0; i < data.length; i++) {
    if (data[i][0].toString().toUpperCase() === vehicleBks.toUpperCase()) {
      count++;
    }
  }
  return count;
}

// =========================================================================
// 2. API PHỤC VỤ WEB & BOT DISCORD: XỬ LÝ YÊU CẦU GET (LẤY DỮ LIỆU)
// =========================================================================
function doGet(e) {
  try {
    const action = e.parameter.action;
    const vehicle = e.parameter.vehicle;
    
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const todayStr = getTodayString();
    
    // Đảm bảo bảng tính đã được nạp cấu hình danh mục
    initializeCatalogSheets();
    
    // Lấy cấu hình hệ thống động từ Google Sheets (Xe, Cán bộ)
    if (action === "getSystemConfig") {
      const vehSheet = getSheetByNameRobust(ss, "danh_muc_xe");
      const officerSheet = getSheetByNameRobust(ss, "cán_bộ");
      
      const vehicles = {};
      if (vehSheet) {
        const lastRow = vehSheet.getLastRow();
        if (lastRow > 1) {
          const data = vehSheet.getRange(2, 1, lastRow - 1, 5).getValues();
          for (let i = 0; i < data.length; i++) {
            const bks = data[i][0].toString().toUpperCase();
            vehicles[bks] = {
              name: data[i][1].toString(),
              model: data[i][2].toString(),
              teamCode: data[i][3] ? data[i][3].toString() : "",
              teamName: data[i][4] ? data[i][4].toString() : ""
            };
          }
        }
      }
      
      const officers = {};
      if (officerSheet) {
        const lastRow = officerSheet.getLastRow();
        if (lastRow > 1) {
          const data = officerSheet.getRange(2, 1, lastRow - 1, 2).getValues();
          for (let i = 0; i < data.length; i++) {
            const id = data[i][0].toString().trim();
            officers[id] = data[i][1].toString().trim();
          }
        }
      }
      
      const equipments = {};
      const equipSheet = getSheetByNameRobust(ss, "danh_muc_thiet_bi");
      if (equipSheet) {
        const lastRow = equipSheet.getLastRow();
        if (lastRow > 1) {
          const data = equipSheet.getRange(2, 1, lastRow - 1, 9).getValues();
          for (let i = 0; i < data.length; i++) {
            const code = data[i][0].toString().trim();
            if (code) {
              equipments[code] = {
                name: data[i][1].toString(),
                type: code.substring(11),
                vehicle: data[i][2].toString(),
                position: data[i][3].toString(),
                compartment: data[i][4].toString(),
                status: "Chưa gửi",
                lastMaintenance: "",
                lastInspector: "",
                fuel: "Không áp dụng",
                image: data[i][7] ? data[i][7].toString() : "images/vehicle_side.png",
                docLink: data[i][8] ? data[i][8].toString() : "#"
              };
            }
          }
        }
      }
      
      return createJsonResponse({
        success: true,
        vehicles: vehicles,
        officers: officers,
        equipments: equipments
      });
    }
    
    const detTabName = "Chi tiết " + todayStr;
    const statTabName = "Thống kê " + todayStr;
    
    let detSheet = getSheetByNameRobust(ss, detTabName);
    
    // Nếu chưa tạo sheet ngày hôm nay, tự động chạy hàm tạo trước
    if (!detSheet) {
      createNewSheetDaily();
      detSheet = getSheetByNameRobust(ss, detTabName);
    }
    
    // A. Lấy trạng thái của toàn bộ thiết bị và cấu hình của một xe cụ thể (phục vụ Web)
    if (action === "getVehicleStatus") {
      if (!vehicle) {
        return createJsonResponse({ success: false, error: "Missing parameter 'vehicle'" });
      }
      
      const equipSheet = getSheetByNameRobust(ss, "danh_muc_thiet_bi");
      const vehSheet = getSheetByNameRobust(ss, "danh_muc_xe");
      const photoSheet = getSheetByNameRobust(ss, "anh_khoang");
      
      // 1. Tìm thông tin model xe
      let vehicleName = "Phương tiện";
      let vehicleModel = "--";
      let teamCode = "";
      let teamName = "";
      if (vehSheet) {
        const lastRow = vehSheet.getLastRow();
        if (lastRow > 1) {
          const vehs = vehSheet.getRange(2, 1, lastRow - 1, 5).getValues();
          for (let i = 0; i < vehs.length; i++) {
            if (vehs[i][0].toString().toUpperCase() === vehicle.toUpperCase()) {
              vehicleName = vehs[i][1];
              vehicleModel = vehs[i][2];
              teamCode = vehs[i][3] ? vehs[i][3].toString() : "";
              teamName = vehs[i][4] ? vehs[i][4].toString() : "";
              break;
            }
          }
        }
      }
      
      // Đọc thông số xe nghiệp vụ mới nhất (bao gồm cả fallback về ngày trước nếu hôm nay chưa kiểm tra)
      const latestStats = getLatestVehicleStats(ss, vehicle, todayStr);
      let fuel = latestStats.fuel;
      let water = latestStats.water;
      let foam = latestStats.foam;
      
      // 2. Lấy trạng thái đã lưu hôm nay từ sheet Chi tiết ngày (sử dụng getDisplayValues riêng cho cột 10 năng lượng)
      const checkedData = {};
      if (detSheet) {
        const lastRow = detSheet.getLastRow();
        if (lastRow > 1) {
          const rows = detSheet.getRange(2, 1, lastRow - 1, 9).getValues();
          const displayRows = detSheet.getRange(2, 10, lastRow - 1, 1).getDisplayValues();
          for (let i = 0; i < rows.length; i++) {
            checkedData[rows[i][0].toString()] = {
              tasks: [rows[i][2], rows[i][3], rows[i][4]],
              notes: rows[i][5],
              status: rows[i][6],
              lastMaintenance: rows[i][7] ? Utilities.formatDate(new Date(rows[i][7]), "GMT+7", "HH:mm:ss dd/MM/yyyy") : "",
              lastInspector: rows[i][8],
              fuel: displayRows[i][0] || "Không áp dụng"
            };
          }
        }
      }
      
      // 2b. Nếu hôm nay xe chưa kiểm tra, tải thêm dữ liệu chi tiết của ngày có dữ liệu gần nhất để làm hiển thị mặc định
      const fallbackData = {};
      if (latestStats.dateStr !== todayStr) {
        const prevDetTab = "Chi tiết " + latestStats.dateStr;
        const prevDetSheet = getSheetByNameRobust(ss, prevDetTab);
        if (prevDetSheet) {
          const lastRow = prevDetSheet.getLastRow();
          if (lastRow > 1) {
            const rows = prevDetSheet.getRange(2, 1, lastRow - 1, 9).getValues();
            const displayRows = prevDetSheet.getRange(2, 10, lastRow - 1, 1).getDisplayValues();
            for (let i = 0; i < rows.length; i++) {
              fallbackData[rows[i][0].toString()] = {
                notes: rows[i][5],
                status: rows[i][6],
                lastMaintenance: rows[i][7] ? Utilities.formatDate(new Date(rows[i][7]), "GMT+7", "HH:mm:ss dd/MM/yyyy") : "",
                lastInspector: rows[i][8],
                fuel: displayRows[i][0] || "Không áp dụng"
              };
            }
          }
        }
      }
      
      // 3. Đọc danh mục thiết bị để trả về kèm thông tin chi tiết (đồng bộ động)
      const equipments = {};
      if (equipSheet) {
        const lastRow = equipSheet.getLastRow();
        if (lastRow > 1) {
          const items = equipSheet.getRange(2, 1, lastRow - 1, 9).getValues();
          for (let i = 0; i < items.length; i++) {
            const code = items[i][0].toString();
            const itemVeh = items[i][2].toString();
            
            if (itemVeh.toUpperCase() === vehicle.toUpperCase()) {
              const checked = checkedData[code];
              
              let equipStatus = "Chưa gửi";
              let equipTasks = [false, false, false];
              let equipNotes = "";
              let equipLastMaintenance = "";
              let equipLastInspector = "";
              let equipFuel = "Không áp dụng";
              
              if (checked && checked.status === "Đã nộp") {
                equipStatus = "Đã nộp";
                equipTasks = checked.tasks;
                equipNotes = checked.notes;
                equipLastMaintenance = checked.lastMaintenance;
                equipLastInspector = checked.lastInspector;
                equipFuel = checked.fuel;
              } else {
                // Hôm nay chưa nộp -> thử lấy dữ liệu từ ngày gần nhất có ghi nhận
                const fb = fallbackData[code];
                if (fb && fb.status === "Đã nộp") {
                  equipStatus = "Chưa gửi"; // Vẫn để chưa gửi để người dùng tích kiểm tra mới cho hôm nay
                  equipTasks = [false, false, false];
                  equipNotes = fb.notes; // Kế thừa ghi chú cũ để tham khảo
                  equipLastMaintenance = fb.lastMaintenance;
                  equipLastInspector = fb.lastInspector;
                  equipFuel = fb.fuel;
                }
              }
              
              equipments[code] = {
                name: items[i][1].toString(),
                position: items[i][3].toString(),
                compartment: items[i][4].toString(),
                manager: items[i][5].toString(),
                phone: items[i][6].toString(),
                image: items[i][7].toString(),
                docLink: items[i][8].toString(),
                tasks: equipTasks,
                notes: equipNotes,
                status: equipStatus,
                lastMaintenance: equipLastMaintenance,
                lastInspector: equipLastInspector,
                lastInspectorName: getOfficerNameById(ss, equipLastInspector),
                fuel: equipFuel
              };
            }
          }
        }
      }
      
      // 4. Đọc danh mục ảnh khoang cho xe tương ứng
      const compartmentPhotos = {};
      if (photoSheet) {
        const lastRow = photoSheet.getLastRow();
        if (lastRow > 1) {
          const photos = photoSheet.getRange(2, 1, lastRow - 1, 4).getValues();
          for (let i = 0; i < photos.length; i++) {
            const photoVeh = photos[i][0].toString();
            if (photoVeh.toUpperCase() === vehicle.toUpperCase()) {
              const pos = photos[i][1].toString();
              const comp = photos[i][2].toString();
              const url = photos[i][3].toString();
              compartmentPhotos[`${photoVeh}-${pos}-${comp}`] = url;
            }
          }
        }
      }
      
      return createJsonResponse({
        success: true,
        vehicle: {
          name: vehicleName,
          model: vehicleModel,
          teamCode: teamCode,
          teamName: teamName,
          fuel: fuel,
          water: water,
          foam: foam
        },
        equipments: equipments,
        compartmentPhotos: compartmentPhotos
      });
    }
    
    // B. Lấy danh sách thống kê toàn bộ xe trong ngày (phục vụ Bot Discord)
    if (action === "getDailySummary") {
      const statSheet = getSheetByNameRobust(ss, statTabName);
      const lastRow = statSheet.getLastRow();
      if (lastRow <= 1) {
        return createJsonResponse({ success: true, summary: [] });
      }
      
      const data = statSheet.getRange(2, 1, lastRow - 1, 8).getValues();
      const summary = [];
      
      for (let i = 0; i < data.length; i++) {
        const vehicleBks = data[i][1].toString();
        const latestStats = getLatestVehicleStats(ss, vehicleBks, todayStr);
        
        summary.push({
          stt: data[i][0],
          vehicle: vehicleBks,
          name: data[i][2],
          progress: latestStats.progress,
          status: latestStats.status,
          lastInspector: latestStats.lastInspector,
          lastInspectorName: getOfficerNameById(ss, latestStats.lastInspector),
          lastTime: latestStats.lastTime,
          team: data[i][7] || "",
          fuel: latestStats.fuel,
          water: latestStats.water,
          foam: latestStats.foam
        });
      }
      
      return createJsonResponse({
        success: true,
        summary: summary
      });
    }
    
    return createJsonResponse({ success: false, error: "Invalid action" });
  } catch (error) {
    return createJsonResponse({ success: false, error: error.toString() });
  }
}

// =========================================================================
// 3. API PHỤC VỤ WEB: XỬ LÝ YÊU CẦU POST (ĐỒNG BỘ & GỬI BÁO CÁO)
// =========================================================================
function doPost(e) {
  try {
    const postData = JSON.parse(e.postData.contents);
    const action = postData.action;
    
    // Xử lý cập nhật thông số xe chuyên dụng
    if (action === "submitVehicleStats") {
      const vehicle = postData.vehicle;
      const fuel = postData.fuel;
      const water = postData.water;
      const foam = postData.foam;
      const inspector = postData.inspector;
      
      if (!vehicle) {
        return createJsonResponse({ success: false, error: "Missing parameter 'vehicle'" });
      }
      
      const ss = SpreadsheetApp.getActiveSpreadsheet();
      const todayStr = getTodayString();
      const statTabName = "Thống kê " + todayStr;
      let statSheet = getSheetByNameRobust(ss, statTabName);
      if (!statSheet) {
        createNewSheetDaily();
        statSheet = getSheetByNameRobust(ss, statTabName);
      }
      
      const statRowIndex = findRowByCode(statSheet, vehicle);
      if (statRowIndex === -1) {
        return createJsonResponse({ success: false, error: "Không tìm thấy xe trong bảng thống kê ngày" });
      }
      
      const timeNow = Utilities.formatDate(new Date(), "GMT+7", "yyyy-MM-dd HH:mm:ss");
      statSheet.getRange(statRowIndex, 9).setValue(fuel || "--");
      statSheet.getRange(statRowIndex, 10).setValue(water || "--");
      statSheet.getRange(statRowIndex, 11).setValue(foam || "--");
      if (inspector) {
        statSheet.getRange(statRowIndex, 6).setValue(inspector);
      }
      statSheet.getRange(statRowIndex, 7).setValue(timeNow);
      
      // Gửi thông báo Discord Webhook
      sendVehicleStatsToDiscord(vehicle, fuel, water, foam, timeNow, inspector);
      
      return createJsonResponse({ success: true, message: "Cập nhật thông số xe thành công!" });
    }
    
    const code = postData.code;
    const tasks = postData.tasks; // Mảng [true, false, true]
    const notes = postData.notes;
    const inspector = postData.inspector;
    const vehicle = postData.vehicle;
    const energy = postData.energy; // Mức năng lượng (nhiên liệu / lượng khí...)
    
    if (!code) {
      return createJsonResponse({ success: false, error: "Missing parameter 'code'" });
    }
    
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const todayStr = getTodayString();
    
    const detTabName = "Chi tiết " + todayStr;
    const statTabName = "Thống kê " + todayStr;
    
    let detSheet = getSheetByNameRobust(ss, detTabName);
    let statSheet = getSheetByNameRobust(ss, statTabName);
    
    if (!detSheet || !statSheet) {
      createNewSheetDaily();
      detSheet = getSheetByNameRobust(ss, detTabName);
      statSheet = getSheetByNameRobust(ss, statTabName);
    }
    
    // A. Cập nhật bảng Chi tiết ngày
    const rowIndex = findRowByCode(detSheet, code);
    if (rowIndex === -1) {
      return createJsonResponse({ success: false, error: "Mã thiết bị không tồn tại trong danh sách ngày hôm nay" });
    }
    
    const timeNow = Utilities.formatDate(new Date(), "GMT+7", "yyyy-MM-dd HH:mm:ss");
    
    // Ghi nhận checkboxes
    if (tasks && tasks.length >= 3) {
      detSheet.getRange(rowIndex, 3).setValue(tasks[0]);
      detSheet.getRange(rowIndex, 4).setValue(tasks[1]);
      detSheet.getRange(rowIndex, 5).setValue(tasks[2]);
    }
    
    // Ghi nhận ghi chú
    if (notes !== undefined) {
      detSheet.getRange(rowIndex, 6).setValue(notes);
    }
    
    // Ghi nhận trạng thái, cán bộ và thời gian
    detSheet.getRange(rowIndex, 7).setValue("Đã nộp");
    detSheet.getRange(rowIndex, 8).setValue(timeNow);
    if (inspector) {
      detSheet.getRange(rowIndex, 9).setValue(inspector);
    }
    
    // Ghi nhận mức năng lượng cụ thể vào cột 10
    detSheet.getRange(rowIndex, 10).setValue(energy || "Không áp dụng");
    
    // B. Tính toán lại tiến độ và cập nhật tab Thống kê xe tương ứng
    const detLastRow = detSheet.getLastRow();
    const detData = detSheet.getRange(2, 1, detLastRow - 1, 10).getValues();
    
    let totalEquips = 0;
    let checkedEquips = 0;
    
    for (let i = 0; i < detData.length; i++) {
      const cCode = detData[i][0].toString();
      if (cCode.toUpperCase().startsWith(vehicle.toUpperCase())) {
        totalEquips++;
        if (detData[i][6] === "Đã nộp") {
          checkedEquips++;
        }
      }
    }
    
    const progressStr = checkedEquips + "/" + totalEquips;
    const isCompleted = checkedEquips === totalEquips;
    const vehicleStatus = isCompleted ? "Hoàn thành" : "Chưa hoàn thành";
    
    // Tìm và cập nhật dòng xe trong tab Thống kê
    const statRowIndex = findRowByCode(statSheet, vehicle);
    if (statRowIndex !== -1) {
      statSheet.getRange(statRowIndex, 4).setNumberFormat("@");
      statSheet.getRange(statRowIndex, 4).setValue(progressStr);
      statSheet.getRange(statRowIndex, 5).setValue(vehicleStatus);
      if (inspector) {
        statSheet.getRange(statRowIndex, 6).setValue(inspector);
      }
      statSheet.getRange(statRowIndex, 7).setValue(timeNow);
    }
    
    // C. Gửi tin nhắn Discord qua Webhook
    const name = detSheet.getRange(rowIndex, 2).getValue();
    sendEquipmentToDiscord(code, name, tasks, notes, timeNow, inspector, energy || "Không áp dụng");
    
    // Nếu xe hoàn thành toàn bộ, gửi thêm một thông báo nổi bật chúc mừng
    if (isCompleted) {
      sendVehicleCompletionToDiscord(vehicle, progressStr, timeNow, inspector);
    }
    
    return createJsonResponse({ success: true, message: "Đã lưu và đồng bộ thành công!" });
  } catch (error) {
    return createJsonResponse({ success: false, error: error.toString() });
  }
}

// =========================================================================
// 4. GỬI TIN NHẮN THIẾT BỊ/XE LÊN DISCORD WEBHOOK
// =========================================================================
function sendEquipmentToDiscord(code, name, tasks, notes, time, inspector, energy) {
  if (DISCORD_WEBHOOK_URL === "YOUR_DISCORD_WEBHOOK_URL_HERE" || !DISCORD_WEBHOOK_URL) {
    Logger.log("Chưa cấu hình Discord Webhook URL.");
    return;
  }
  
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const officerName = getOfficerNameById(ss, inspector) || inspector;
  
  const completedCount = tasks.filter(t => t).length;
  const totalTasks = tasks.length;
  
  const taskTexts = [];
  if (tasks[0]) taskTexts.push("Sẵn sàng sử dụng");
  if (tasks[1]) taskTexts.push("Hỏng");
  if (tasks[2]) taskTexts.push(`Mức năng lượng: ${energy || "Không áp dụng"}`);
  const checklistResult = taskTexts.join(", ") || "Chưa tích nội dung";
  
  const payload = {
    embeds: [{
      title: "🛠️ THIẾT BỊ ĐÃ ĐƯỢC KIỂM TRA",
      color: 34266,
      fields: [
        { name: "📍 Thiết bị", value: `**${code}** - ${name}`, inline: false },
        { name: "👤 Người kiểm tra", value: officerName ? `Cán bộ ${officerName}` : "Không rõ", inline: true },
        { name: "📊 Kết quả checklist", value: `Đạt **${completedCount}/${totalTasks}** nội dung\n_${checklistResult}_`, inline: true },
        { name: "🕒 Thời gian", value: time, inline: true },
        { name: "📝 Ghi chú đi kèm", value: notes ? `_${notes}_` : "_Không có ghi chú_", inline: false }
      ],
      footer: {
        text: "Hệ thống quản lý kiểm tra phương tiện"
      },
      timestamp: new Date().toISOString()
    }]
  };
  
  const options = {
    method: "post",
    contentType: "application/json",
    payload: JSON.stringify(payload),
    muteHttpExceptions: true
  };
  UrlFetchApp.fetch(DISCORD_WEBHOOK_URL, options);
}

function sendVehicleStatsToDiscord(vehicle, fuel, water, foam, time, inspector) {
  if (DISCORD_WEBHOOK_URL === "YOUR_DISCORD_WEBHOOK_URL_HERE" || !DISCORD_WEBHOOK_URL) {
    Logger.log("Chưa cấu hình Discord Webhook URL.");
    return;
  }
  
  // Đọc tên xe từ danh mục xe để hiển thị chính xác
  let vehicleName = "Xe chuyên dụng";
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const officerName = getOfficerNameById(ss, inspector) || inspector;
  const vehSheet = getSheetByNameRobust(ss, "danh_muc_xe");
  if (vehSheet) {
    const lastRow = vehSheet.getLastRow();
    if (lastRow > 1) {
      const vehs = vehSheet.getRange(2, 1, lastRow - 1, 3).getValues();
      for (let i = 0; i < vehs.length; i++) {
        if (vehs[i][0].toString().toUpperCase() === vehicle.toUpperCase()) {
          vehicleName = vehs[i][1];
          break;
        }
      }
    }
  }
  
  const payload = {
    embeds: [{
      title: "⛽ CẬP NHẬT THÔNG SỐ VẬN HÀNH XE",
      color: 15105570, // Màu cam
      fields: [
        { name: "🚒 Xe chuyên dụng", value: `**${vehicle}** - ${vehicleName}`, inline: false },
        { name: "⛽ Nhiên liệu xe", value: fuel || "--", inline: true },
        { name: "💧 Lượng nước", value: water || "--", inline: true },
        { name: "✨ Lượng bọt", value: foam || "--", inline: true },
        { name: "👤 Cán bộ cập nhật", value: officerName ? `Cán bộ ${officerName}` : "Không rõ", inline: true },
        { name: "🕒 Thời gian", value: time, inline: true }
      ],
      footer: {
        text: "Hệ thống quản lý kiểm tra phương tiện"
      },
      timestamp: new Date().toISOString()
    }]
  };
  
  const options = {
    method: "post",
    contentType: "application/json",
    payload: JSON.stringify(payload),
    muteHttpExceptions: true
  };
  UrlFetchApp.fetch(DISCORD_WEBHOOK_URL, options);
}

function sendVehicleCompletionToDiscord(vehicle, progress, time, inspector) {
  if (DISCORD_WEBHOOK_URL === "YOUR_DISCORD_WEBHOOK_URL_HERE") return;
  
  // Đọc tên xe từ danh mục xe để hiển thị chính xác
  let vehicleName = "Xe chuyên dụng";
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const officerName = getOfficerNameById(ss, inspector) || inspector;
  const vehSheet = getSheetByNameRobust(ss, "danh_muc_xe");
  if (vehSheet) {
    const lastRow = vehSheet.getLastRow();
    if (lastRow > 1) {
      const vehs = vehSheet.getRange(2, 1, lastRow - 1, 3).getValues();
      for (let i = 0; i < vehs.length; i++) {
        if (vehs[i][0].toString().toUpperCase() === vehicle.toUpperCase()) {
          vehicleName = vehs[i][1];
          break;
        }
      }
    }
  }
  
  const payload = {
    embeds: [{
      title: "🚒 XÁC NHẬN HOÀN THÀNH KIỂM TRA XE",
      color: 3066993, // Xanh lá cây
      description: `Chúc mừng! Tất cả các trang thiết bị nghiệp vụ của xe **${vehicleName}** (BKS **${vehicle}**) đã được kiểm định đầy đủ và đạt yêu cầu sẵn sàng chiến đấu.`,
      fields: [
        { name: "🚒 Phương tiện", value: `**${vehicleName}** (${vehicle})`, inline: true },
        { name: "📊 Tiến độ tổng", value: `**${progress}** thiết bị đã check`, inline: true },
        { name: "👤 Cán bộ kiểm tra cuối", value: officerName ? `Cán bộ ${officerName}` : "Không rõ", inline: true },
        { name: "🕒 Thời gian hoàn tất", value: time, inline: false }
      ],
      footer: {
        text: "Hệ thống quản lý kiểm tra phương tiện"
      },
      timestamp: new Date().toISOString()
    }]
  };
  
  const options = {
    method: "post",
    contentType: "application/json",
    payload: JSON.stringify(payload),
    muteHttpExceptions: true
  };
  UrlFetchApp.fetch(DISCORD_WEBHOOK_URL, options);
}

// =========================================================================
// 5. CẢNH BÁO TRỄ HẠN XE LÚC 9H SÁNG (GỬI DISCORD)
// =========================================================================
function checkMissingReportsAndNotifyDiscord() {
  if (DISCORD_WEBHOOK_URL === "YOUR_DISCORD_WEBHOOK_URL_HERE") {
    Logger.log("Chưa cấu hình Discord Webhook URL.");
    return;
  }
  
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const todayStr = getTodayString();
  const statTabName = "Thống kê " + todayStr;
  const statSheet = getSheetByNameRobust(ss, statTabName);
  
  if (!statSheet) {
    Logger.log("Không tìm thấy Sheet Thống kê hôm nay để quét trễ hạn.");
    return;
  }
  
  const lastRow = statSheet.getLastRow();
  if (lastRow <= 1) return;
  
  const data = statSheet.getRange(2, 1, lastRow - 1, 7).getValues();
  const missingVehicles = [];
  
  for (let i = 0; i < data.length; i++) {
    const vehicleBks = data[i][1];
    const vehicleName = data[i][2];
    const progress = data[i][3];
    const status = data[i][4];
    
    if (status !== "Hoàn thành") {
      missingVehicles.push(`• 🚒 **${vehicleName}** (${vehicleBks}) - Tiến độ: **${progress}**`);
    }
  }
  
  if (missingVehicles.length > 0) {
    const payload = {
      embeds: [{
        title: "⚠️ CẢNH BÁO: CHƯA HOÀN THÀNH KIỂM TRA XE (09:00 AM)",
        description: `Tính đến **09:00 AM** hôm nay (${todayStr}), các xe sau đây vẫn **chưa hoàn tất** kiểm tra thiết bị định kỳ:\n\n${missingVehicles.join("\n")}\n\n*Yêu cầu các đồng chí phụ trách nhanh chóng thực hiện kiểm định và gửi báo cáo!*`,
        color: 15158332, // Đỏ cam
        footer: {
          text: "Hệ thống giám sát trễ hạn tự động"
        },
        timestamp: new Date().toISOString()
      }]
    };
    
    const options = {
      method: "post",
      contentType: "application/json",
      payload: JSON.stringify(payload),
      muteHttpExceptions: true
    };
    
    UrlFetchApp.fetch(DISCORD_WEBHOOK_URL, options);
    Logger.log("Đã gửi cảnh báo trễ hạn kiểm tra xe lên Discord.");
  } else {
    Logger.log("Tất cả phương tiện đã hoàn thành kiểm tra đầy đủ trước 9h00 sáng.");
  }
}

// =========================================================================
// CÁC HÀM BỔ TRỢ (HELPER FUNCTIONS)
// =========================================================================

// Lấy ngày hoạt động hiện tại (nếu trước 7h30 sáng thì lấy ngày hôm trước)
function getTodayString() {
  const now = new Date();
  const hour = now.getHours();
  const min = now.getMinutes();
  
  // 7h30 tương đương 450 phút
  if ((hour * 60 + min) < 450) {
    const yesterday = new Date(now.getTime() - 24 * 60 * 60 * 1000);
    return Utilities.formatDate(yesterday, "GMT+7", "dd-MM-yyyy");
  }
  return Utilities.formatDate(now, "GMT+7", "dd-MM-yyyy");
}

// Lấy dữ liệu xe nghiệp vụ mới nhất (bao gồm cả fallback về ngày trước nếu hôm nay chưa kiểm tra)
function getLatestVehicleStats(ss, vehicleBks, todayStr) {
  const today = new Date();
  
  let defaultResult = {
    dateStr: todayStr,
    progress: "0/0",
    status: "Chưa hoàn thành",
    lastInspector: "",
    lastTime: "",
    fuel: "--",
    water: "--",
    foam: "--"
  };
  
  // Duyệt ngược tối đa 7 ngày để tìm dữ liệu thực tế gần nhất
  for (let offset = 0; offset < 7; offset++) {
    const date = new Date(today.getTime() - offset * 24 * 60 * 60 * 1000);
    const dateStr = Utilities.formatDate(date, "GMT+7", "dd-MM-yyyy");
    const statTabName = "Thống kê " + dateStr;
    const statSheet = getSheetByNameRobust(ss, statTabName);
    
    if (statSheet) {
      const lastRow = statSheet.getLastRow();
      if (lastRow > 1) {
        const stats = statSheet.getRange(2, 1, lastRow - 1, 8).getValues();
        const displayStats = statSheet.getRange(2, 9, lastRow - 1, 3).getDisplayValues();
        
        for (let i = 0; i < stats.length; i++) {
          if (stats[i][1].toString().toUpperCase() === vehicleBks.toUpperCase()) {
            const p = formatProgressValue(stats[i][3]);
            const f = displayStats[i][0] ? displayStats[i][0].toString() : "--";
            const w = displayStats[i][1] ? displayStats[i][1].toString() : "--";
            const fo = displayStats[i][2] ? displayStats[i][2].toString() : "--";
            
            const hasData = !p.startsWith("0/") || (f !== "--" && f !== "") || (w !== "--" && w !== "") || (fo !== "--" && fo !== "");
            
            if (offset === 0) {
              defaultResult = {
                dateStr: dateStr,
                progress: p,
                status: stats[i][4] ? stats[i][4].toString() : "Chưa hoàn thành",
                lastInspector: stats[i][5] ? stats[i][5].toString() : "",
                lastTime: stats[i][6] ? Utilities.formatDate(new Date(stats[i][6]), "GMT+7", "HH:mm dd/MM") : "",
                fuel: f,
                water: w,
                foam: fo
              };
              
              if (hasData) {
                return defaultResult;
              }
            } else if (hasData) {
              return {
                dateStr: dateStr,
                progress: p,
                status: stats[i][4] ? stats[i][4].toString() : "Chưa hoàn thành",
                lastInspector: stats[i][5] ? stats[i][5].toString() : "",
                lastTime: stats[i][6] ? Utilities.formatDate(new Date(stats[i][6]), "GMT+7", "HH:mm dd/MM") : "",
                fuel: f,
                water: w,
                foam: fo
              };
            }
          }
        }
      }
    }
  }
  return defaultResult;
}

// Định dạng lại giá trị tiến độ (đề phòng Google Sheet tự nhận diện 1/5, 2/5... thành ngày tháng)
function formatProgressValue(val) {
  if (val && typeof val.getMonth === 'function') {
    const day = val.getDate();
    const month = val.getMonth() + 1;
    return day + "/" + month;
  }
  return val ? val.toString() : "0/0";
}

// Tìm dòng chứa mã Code
function findRowByCode(sheet, code) {
  const lastRow = sheet.getLastRow();
  if (lastRow <= 1) return -1;
  
  const isStat = sheet.getName().startsWith("Thống kê");
  const colIndex = isStat ? 2 : 1;
  
  const codes = sheet.getRange(2, colIndex, lastRow - 1, 1).getValues();
  for (let i = 0; i < codes.length; i++) {
    if (codes[i][0].toString().toUpperCase() === code.toUpperCase()) {
      return i + 2; // +2 vì dữ liệu bắt đầu từ dòng 2
    }
  }
  return -1;
}

// Tạo phản hồi JSON
function createJsonResponse(data) {
  return ContentService.createTextOutput(JSON.stringify(data))
    .setMimeType(ContentService.MimeType.JSON);
}

// Lấy tên cán bộ theo số hiệu
function getOfficerNameById(ss, id) {
  if (!id) return "";
  const sheet = getSheetByNameRobust(ss, "cán_bộ");
  if (!sheet) return id;
  const lastRow = sheet.getLastRow();
  if (lastRow <= 1) return id;
  const data = sheet.getRange(2, 1, lastRow - 1, 2).getValues();
  for (let i = 0; i < data.length; i++) {
    if (data[i][0].toString().trim() === id.toString().trim()) {
      return data[i][1].toString().trim();
    }
  }
  return id;
}


// Hàm lấy sheet bằng tên không phân biệt hoa thường, dấu tiếng việt, khoảng trắng hay gạch dưới
function getSheetByNameRobust(ss, name) {
  if (!ss) return null;
  var sheet = ss.getSheetByName(name);
  if (sheet) return sheet;
  
  var normalizedTarget = normalizeSheetName(name);
  var sheets = ss.getSheets();
  for (var i = 0; i < sheets.length; i++) {
    if (normalizeSheetName(sheets[i].getName()) === normalizedTarget) {
      return sheets[i];
    }
  }
  return null;
}

function normalizeSheetName(name) {
  if (!name) return "";
  return name.toString().toLowerCase()
    .replace(/_/g, " ")
    .replace(/-/g, " ")
    .trim()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "");
}
