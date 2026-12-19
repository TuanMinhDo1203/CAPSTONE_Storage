# Setup Overleaf MCP (Codex / Antigravity)

Hướng dẫn dựa trên server unofficial-overleaf-mcp-server đang dùng trong dự án, revision `1f2c2efd185c7b99b012734f34be9733dc653702`. Đây là server bên thứ ba, không phải tích hợp chính thức của Overleaf.

## 1. Cài server

Cần Git, Node.js (khuyến nghị bản LTS hiện hành), npm, Chrome/Chromium và tài khoản Overleaf. Chạy trên máy có giao diện desktop để đăng nhập.

```bash
git clone https://github.com/n-qber/unofficial-overleaf-mcp-server.git
cd unofficial-overleaf-mcp-server
git checkout 1f2c2efd185c7b99b012734f34be9733dc653702
npm ci
npm run build
npm run login
```

Đăng nhập trong cửa sổ trình duyệt. Server lưu cookie trong .env ở thư mục riêng của server. Không gửi, commit hoặc chia sẻ file này. Nếu login hết hạn chạy lại npm run login hoặc gọi tool overleaf_login khi client đã kết nối.

## 2. Codex

Thêm vào `~/.codex/config.toml` (giữ các MCP khác đang có):

```toml
[mcp_servers.overleaf]
command = "node"
args = ["/ABSOLUTE/PATH/unofficial-overleaf-mcp-server/build/index.js"]
cwd = "/ABSOLUTE/PATH/unofficial-overleaf-mcp-server"
```

Thay đường dẫn bằng thư mục vừa clone. Nếu Codex không tìm được node, dùng đường dẫn tuyệt đối từ `command -v node`. Restart Codex để nạp cấu hình.

## 3. Antigravity / Gemini

Trong MCP config của client, thêm entry sau vào object mcpServers, không ghi đè những MCP đang dùng. README upstream dùng `~/.gemini/config/mcp_config.json`; kiểm tra vị trí config thực tế của client.

```json
{
  "mcpServers": {
    "overleaf": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/unofficial-overleaf-mcp-server/build/index.js"]
    }
  }
}
```

Nếu client chạy server ở thư mục khác, dùng wrapper shell để cd vào thư mục server rồi exec node build/index.js. Ví dụ nằm cạnh hướng dẫn này. Cấp quyền thực thi bằng chmod +x. Không nhúng cookie vào wrapper. Trên Linux, trình duyệt login cần quyền truy cập phiên desktop (DISPLAY/XAUTHORITY nếu môi trường IDE không truyền sẵn).

## 4. Kiểm tra

Yêu cầu agent: "List Overleaf projects, read-only". Nếu đăng nhập được, thử list files và read main.tex. Sau đó mới yêu cầu chỉnh sửa nội dung đã duyệt. Khi compile cần đúng project ID và root document ID, không dùng tên main.tex làm ID.

Nguồn: https://github.com/n-qber/unofficial-overleaf-mcp-server
