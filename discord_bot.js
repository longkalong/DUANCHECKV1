const { Client, GatewayIntentBits, EmbedBuilder } = require('discord.js');
const fs = require('fs');
const path = require('path');

// Tự động tải biến môi trường từ tệp .env cục bộ (nếu có)
if (fs.existsSync(path.join(__dirname, '.env'))) {
  const envConfig = fs.readFileSync(path.join(__dirname, '.env'), 'utf8');
  envConfig.split('\n').forEach(line => {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#')) return;
    const parts = trimmed.split('=');
    if (parts.length > 1) {
      const key = parts[0].trim();
      const val = parts.slice(1).join('=').trim().replace(/^["']|["']$/g, '');
      process.env[key] = val;
    }
  });
}

// =========================================================================
// CẤU HÌNH BOT DISCORD CỦA BẠN TẠI ĐÂY
// =========================================================================
const DISCORD_TOKEN = process.env.DISCORD_TOKEN;
const GOOGLE_SCRIPT_API_URL = "https://script.google.com/macros/s/AKfycbySieoTvQ00CG3K_Bt0a5vmic7Stm_hZOA-PfR9-2p998tqlxABnJJ_Y-MzpSjmjRr9/exec";

// Danh sách cán bộ chiến sĩ Công an (Số hiệu CAND 6 chữ số) - Sẽ được tải động từ Google Sheets
let POLICE_OFFICERS = {
  "111111": "Nguyễn Văn A",
  "222222": "Trần Thị B",
  "333333": "Lê Văn C",
  "444444": "Phạm Văn D",
  "555555": "Hoàng Thị E",
  "666666": "Ngô Văn F"
};

// Khởi tạo client bot
const client = new Client({
  intents: [
    GatewayIntentBits.Guilds,
    GatewayIntentBits.GuildMessages,
    GatewayIntentBits.MessageContent
  ]
});

// Hàm đồng bộ cấu hình hệ thống (danh sách cán bộ) từ Google Sheets
async function loadSystemConfig() {
  if (GOOGLE_SCRIPT_API_URL === "YOUR_GOOGLE_SCRIPT_API_URL_HERE" || !GOOGLE_SCRIPT_API_URL) {
    console.log("⚠️ GOOGLE_SCRIPT_API_URL chưa được cấu hình để đồng bộ cán bộ.");
    return;
  }
  try {
    const response = await fetch(`${GOOGLE_SCRIPT_API_URL}?action=getSystemConfig`);
    const data = await response.json();
    if (data && data.success && data.officers && Object.keys(data.officers).length > 0) {
      POLICE_OFFICERS = data.officers;
      console.log(`🤖 Đã đồng bộ thành công ${Object.keys(POLICE_OFFICERS).length} cán bộ từ Google Sheets!`);
    }
  } catch (error) {
    console.error("❌ Lỗi đồng bộ cán bộ từ Google Sheets:", error.message);
  }
}

client.once('ready', async () => {
  console.log(`🤖 Bot Discord đã sẵn sàng! Đăng nhập dưới tên: ${client.user.tag}`);
  // Nạp cấu hình khi bot khởi động
  await loadSystemConfig();
  // Đặt lịch tải lại cấu hình sau mỗi 10 phút (600,000 ms)
  setInterval(loadSystemConfig, 600000);
});

client.on('messageCreate', async (message) => {
  // Bỏ qua tin nhắn từ bot khác hoặc chính mình
  if (message.author.bot) return;

  const content = message.content.trim();

  // 1. Lệnh !help / !huongdan
  if (content === '!help' || content === '!huongdan') {
    const embed = new EmbedBuilder()
      .setTitle("🤖 Hướng dẫn sử dụng Bot tra cứu kiểm định")
      .setColor(0x0284c7)
      .setDescription("Chào các đồng chí! Dưới đây là danh sách các câu lệnh tra cứu tiến độ xe:")
      .addFields(
        { name: "📋 Lệnh tra cứu xe cụ thể", value: "`!check [BKS]` (Ví dụ: `!check 14A01582`) để kiểm tra tiến độ một xe.", inline: false },
        { name: "👥 Lệnh tra cứu theo Đội", value: "`!check[MÃ_ĐỘI]` (Ví dụ: `!checkKV4`) để kiểm tra toàn bộ xe của Đội đó.", inline: false },
        { name: "⚠️ Lệnh thống kê Chưa Hoàn Thành", value: "`!chuahoanthanh` để liệt kê danh sách các Đội chưa hoàn thành kiểm tra xe.", inline: false },
        { name: "✅ Lệnh thống kê Đã Hoàn Thành", value: "`!hoanthanh` để liệt kê danh sách các Đội đã kiểm tra xong 100% xe.", inline: false },
        { name: "📊 Lệnh tổng hợp ngày", value: "`!summary` hoặc `!baocao` để xem tổng quan tiến độ của toàn bộ phương tiện hôm nay.", inline: false }
      )
      .setFooter({ text: "Hệ thống quản lý kiểm tra phương tiện" })
      .setTimestamp();

    await message.reply({ embeds: [embed] });
    return;
  }

  // 2. Lệnh !check [BKS]
  if (content.startsWith('!check ')) {
    const vehicle = content.substring(7).trim().toUpperCase();
    if (!vehicle) {
      await message.reply("⚠️ Vui lòng nhập BKS xe. Ví dụ: `!check 14A01582`.");
      return;
    }

    if (GOOGLE_SCRIPT_API_URL === "YOUR_GOOGLE_SCRIPT_API_URL_HERE" || !GOOGLE_SCRIPT_API_URL) {
      await message.reply("⚠️ Bot chưa được cấu hình liên kết Google Apps Script API. Vui lòng cập nhật biến `GOOGLE_SCRIPT_API_URL`.");
      return;
    }

    await message.channel.sendTyping();

    try {
      const response = await fetch(`${GOOGLE_SCRIPT_API_URL}?action=getVehicleStatus&vehicle=${vehicle}`);
      const data = await response.json();

      if (!data.success) {
        await message.reply(`❌ Lỗi truy vấn: ${data.error || "Không tìm thấy dữ liệu"}`);
        return;
      }

      const equips = data.equipments || {};
      const codes = Object.keys(equips);

      if (codes.length === 0) {
        await message.reply(`⚠️ Không tìm thấy thiết bị nào thuộc xe **${vehicle}**.`);
        return;
      }

      const checkedCount = codes.filter(code => equips[code].status === "Đã nộp").length;
      const total = codes.length;
      const isCompleted = checkedCount === total;

      const embed = new EmbedBuilder()
        .setTitle(`🚒 Chi tiết tiến độ kiểm tra xe: ${vehicle}`)
        .setColor(isCompleted ? 0x10b981 : 0xf59e0b) // Xanh lá nếu hoàn thành, vàng nếu chưa
        .addFields(
          { name: "🚒 Phương tiện", value: `BKS: **${vehicle}**`, inline: true },
          { name: "📊 Tiến độ", value: `**${checkedCount}/${total}** thiết bị đã check`, inline: true },
          { name: "🚩 Trạng thái xe", value: isCompleted ? "✅ **Hoàn thành**" : "⚠️ **Chưa hoàn thành**", inline: true }
        );

      // Liệt kê chi tiết thiết bị
      let equipmentListStr = "";
      codes.forEach(code => {
        const item = equips[code];
        const statusIcon = item.status === "Đã nộp" ? "✅" : "❌";
        
        // Trích xuất mã hiển thị (bỏ phần BKS ở đầu)
        const displayCode = code.substring(8);
        equipmentListStr += `${statusIcon} **${displayCode}** (${item.notes ? item.notes : "Đang bảo quản tốt"})\n`;
      });
      embed.addFields({ name: "📋 Danh sách thiết bị cụ thể", value: equipmentListStr || "Trống" });

      embed.setFooter({ text: "Hệ thống quản lý kiểm tra phương tiện" }).setTimestamp();
      await message.reply({ embeds: [embed] });

    } catch (error) {
      console.error(error);
      await message.reply(`❌ Lỗi kết nối với API Google Sheets: ${error.message}`);
    }
    return;
  }

  // 2.5. Lệnh !check[KV] (Ví dụ: !checkKV4)
  if (content.startsWith('!check') && !content.startsWith('!check ')) {
    const teamCode = content.substring(6).toUpperCase().trim();
    if (!teamCode) {
      await message.reply("⚠️ Vui lòng nhập mã Đội. Ví dụ: `!checkKV4`.");
      return;
    }

    if (GOOGLE_SCRIPT_API_URL === "YOUR_GOOGLE_SCRIPT_API_URL_HERE" || !GOOGLE_SCRIPT_API_URL) {
      await message.reply("⚠️ Bot chưa được cấu hình liên kết Google Apps Script API.");
      return;
    }

    await message.channel.sendTyping();

    try {
      const response = await fetch(`${GOOGLE_SCRIPT_API_URL}?action=getDailySummary`);
      const data = await response.json();

      if (!data.success) {
        await message.reply(`❌ Lỗi truy vấn: ${data.error || "Không tìm thấy dữ liệu"}`);
        return;
      }

      const summary = data.summary || [];
      const teamVehicles = summary.filter(row => row.team.toUpperCase() === teamCode);

      if (teamVehicles.length === 0) {
        await message.reply(`⚠️ Không tìm thấy xe nào thuộc Đội **${teamCode}** hoặc Đội chưa có thông tin kiểm tra hôm nay.`);
        return;
      }

      const isAllCompleted = teamVehicles.every(row => row.status === "Hoàn thành");
      const embed = new EmbedBuilder()
        .setTitle(`🚒 Chi tiết tiến độ kiểm tra Đội: ${teamCode}`)
        .setColor(isAllCompleted ? 0x10b981 : 0xf59e0b)
        .setDescription(`Tiến độ kiểm tra các phương tiện thuộc Đội **${teamCode}** hôm nay:`);

      teamVehicles.forEach(row => {
        const statusIcon = row.status === "Hoàn thành" ? "✅" : "⚠️";
        const inspectorName = row.lastInspectorName || POLICE_OFFICERS[row.lastInspector] || row.lastInspector || "Không rõ";
        const inspectorStr = row.lastInspector ? `\n• Cán bộ cuối: ${inspectorName}` : "";
        const timeStr = row.lastTime ? `\n• Thời gian: ${row.lastTime}` : "";
        let statsStr = "";
        if ((row.fuel && row.fuel !== "--") || (row.water && row.water !== "--") || (row.foam && row.foam !== "--")) {
          statsStr = `\n• Thông số: ⛽ ${row.fuel || "--"} | 💧 ${row.water || "--"} | ✨ ${row.foam || "--"}`;
        }

        embed.addFields({
          name: `${statusIcon} ${row.name} (${row.vehicle})`,
          value: `• Tiến độ: **${String(row.progress)}**\n• Trạng thái: **${row.status}**${statsStr}${inspectorStr}${timeStr}`,
          inline: false
        });
      });

      embed.setFooter({ text: "Hệ thống quản lý kiểm tra phương tiện" }).setTimestamp();
      await message.reply({ embeds: [embed] });

    } catch (error) {
      console.error(error);
      await message.reply(`❌ Lỗi kết nối API: ${error.message}`);
    }
    return;
  }

  // 3. Lệnh !summary hoặc !baocao
  if (content === '!summary' || content === '!baocao') {
    if (GOOGLE_SCRIPT_API_URL === "YOUR_GOOGLE_SCRIPT_API_URL_HERE" || !GOOGLE_SCRIPT_API_URL) {
      await message.reply("⚠️ Bot chưa được cấu hình liên kết Google Apps Script API.");
      return;
    }

    await message.channel.sendTyping();

    try {
      const response = await fetch(`${GOOGLE_SCRIPT_API_URL}?action=getDailySummary`);
      const data = await response.json();

      if (!data.success) {
        await message.reply(`❌ Lỗi lấy báo cáo tổng hợp: ${data.error || "Không tìm thấy dữ liệu"}`);
        return;
      }

      const summary = data.summary || [];
      if (summary.length === 0) {
        await message.reply("⚠️ Hôm nay chưa có dữ liệu thống kê kiểm tra xe.");
        return;
      }

      const embed = new EmbedBuilder()
        .setTitle("📊 Báo cáo tổng hợp kiểm tra xe hôm nay")
        .setColor(0x0284c7)
        .setDescription("Tổng quan tiến độ kiểm định các phương tiện cứu hỏa & cứu hộ:");

      summary.forEach(row => {
        const statusIcon = row.status === "Hoàn thành" ? "✅" : "⚠️";
        const inspectorName = row.lastInspectorName || POLICE_OFFICERS[row.lastInspector] || row.lastInspector || "Không rõ";
        const inspectorStr = row.lastInspector ? `\n• Cán bộ cuối: ${inspectorName}` : "";
        const timeStr = row.lastTime ? `\n• Thời gian: ${row.lastTime}` : "";
        
        let statsStr = "";
        if ((row.fuel && row.fuel !== "--") || (row.water && row.water !== "--") || (row.foam && row.foam !== "--")) {
          statsStr = `\n• Thông số vận hành: ⛽ ${row.fuel || "--"} | 💧 ${row.water || "--"} | ✨ ${row.foam || "--"}`;
        }

        embed.addFields({
          name: `${statusIcon} ${row.name} (${row.vehicle})`,
          value: `• Tiến độ: **${String(row.progress)}**\n• Trạng thái: **${row.status}**${statsStr}${inspectorStr}${timeStr}`,
          inline: false
        });
      });

      embed.setFooter({ text: "Hệ thống quản lý kiểm tra phương tiện" }).setTimestamp();
      await message.reply({ embeds: [embed] });

    } catch (error) {
      console.error(error);
      await message.reply(`❌ Lỗi kết nối API: ${error.message}`);
    }
    return;
  }

  // 4. Lệnh !chuahoanthanh
  if (content === '!chuahoanthanh') {
    if (GOOGLE_SCRIPT_API_URL === "YOUR_GOOGLE_SCRIPT_API_URL_HERE" || !GOOGLE_SCRIPT_API_URL) {
      await message.reply("⚠️ Bot chưa được cấu hình liên kết Google Apps Script API.");
      return;
    }

    await message.channel.sendTyping();

    try {
      const response = await fetch(`${GOOGLE_SCRIPT_API_URL}?action=getDailySummary`);
      const data = await response.json();

      if (!data.success) {
        await message.reply(`❌ Lỗi lấy dữ liệu: ${data.error || "Không tìm thấy dữ liệu"}`);
        return;
      }

      const summary = data.summary || [];
      const incompleteVehicles = summary.filter(row => row.status !== "Hoàn thành");

      const embed = new EmbedBuilder()
        .setTitle("⚠️ Thống kê các Đội chưa kiểm tra xong")
        .setTimestamp()
        .setFooter({ text: "Hệ thống quản lý kiểm tra phương tiện" });

      if (incompleteVehicles.length === 0) {
        embed.setColor(0x10b981)
          .setDescription("🎉 Tuyệt vời! Tất cả các Đội và phương tiện đã hoàn thành kiểm tra trong ngày hôm nay.");
      } else {
        embed.setColor(0xef4444)
          .setDescription("Danh sách các Đội và phương tiện vẫn chưa hoàn thành việc kiểm tra:");

        // Nhóm theo đội
        const teamsMap = {};
        incompleteVehicles.forEach(row => {
          const teamName = row.team || "Chưa rõ";
          if (!teamsMap[teamName]) {
            teamsMap[teamName] = [];
          }
          teamsMap[teamName].push(row);
        });

        Object.keys(teamsMap).forEach(team => {
          let valueStr = "";
          teamsMap[team].forEach(row => {
            valueStr += `• **${row.name}** (${row.vehicle}) - Tiến độ: \`${row.progress}\`\n`;
          });
          embed.addFields({ name: `👥 Đội ${team}`, value: valueStr });
        });
      }

      await message.reply({ embeds: [embed] });

    } catch (error) {
      console.error(error);
      await message.reply(`❌ Lỗi kết nối API: ${error.message}`);
    }
    return;
  }

  // 5. Lệnh !hoanthanh
  if (content === '!hoanthanh') {
    if (GOOGLE_SCRIPT_API_URL === "YOUR_GOOGLE_SCRIPT_API_URL_HERE" || !GOOGLE_SCRIPT_API_URL) {
      await message.reply("⚠️ Bot chưa được cấu hình liên kết Google Apps Script API.");
      return;
    }

    await message.channel.sendTyping();

    try {
      const response = await fetch(`${GOOGLE_SCRIPT_API_URL}?action=getDailySummary`);
      const data = await response.json();

      if (!data.success) {
        await message.reply(`❌ Lỗi lấy dữ liệu: ${data.error || "Không tìm thấy dữ liệu"}`);
        return;
      }

      const summary = data.summary || [];
      if (summary.length === 0) {
        await message.reply("⚠️ Chưa có dữ liệu thống kê kiểm tra hôm nay.");
        return;
      }

      // Nhóm tất cả xe theo đội
      const teamsMap = {};
      summary.forEach(row => {
        const teamName = row.team || "Chưa rõ";
        if (!teamsMap[teamName]) {
          teamsMap[teamName] = [];
        }
        teamsMap[teamName].push(row);
      });

      // Lọc các đội đã hoàn thành tất cả xe
      const completedTeams = [];
      Object.keys(teamsMap).forEach(team => {
        const allDone = teamsMap[team].every(row => row.status === "Hoàn thành");
        if (allDone) {
          completedTeams.push({
            team: team,
            vehicles: teamsMap[team]
          });
        }
      });

      const embed = new EmbedBuilder()
        .setTitle("✅ Thống kê các Đội đã hoàn thành")
        .setTimestamp()
        .setFooter({ text: "Hệ thống quản lý kiểm tra phương tiện" });

      if (completedTeams.length === 0) {
        embed.setColor(0xf59e0b)
          .setDescription("⚠️ Hôm nay chưa có Đội nào hoàn thành kiểm tra tất cả phương tiện thuộc quản lý.");
      } else {
        embed.setColor(0x10b981)
          .setDescription("Danh sách các Đội đã hoàn thành kiểm tra 100% phương tiện:");

        completedTeams.forEach(item => {
          let valueStr = "";
          item.vehicles.forEach(row => {
            const inspectorName = row.lastInspectorName || POLICE_OFFICERS[row.lastInspector] || row.lastInspector || "Không rõ";
            valueStr += `• **${row.name}** (${row.vehicle}) - Check bởi: ${inspectorName}\n`;
          });
          embed.addFields({ name: `👥 Đội ${item.team}`, value: valueStr });
        });
      }

      await message.reply({ embeds: [embed] });

    } catch (error) {
      console.error(error);
      await message.reply(`❌ Lỗi kết nối API: ${error.message}`);
    }
  }
});

// Đăng nhập bot
if (DISCORD_TOKEN !== "YOUR_DISCORD_BOT_TOKEN_HERE") {
  client.login(DISCORD_TOKEN).catch(err => {
    console.error("❌ Không thể đăng nhập Discord Bot: ", err);
  });
} else {
  console.log("⚠️ Vui lòng cấu hình DISCORD_TOKEN trong file discord_bot.js để bot có thể khởi chạy.");
}
