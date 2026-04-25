🤖 Hệ Thống Đa Tác Nhân Thông Minh (Multi-Agent System)
Một nền tảng Multi-Agent mạnh mẽ được xây dựng trên framework Microsoft AutoGen, kết hợp với Gradio và ChromaDB. Hệ thống điều phối các tác nhân AI chuyên biệt để giải quyết các tác vụ phức tạp, từ lập trình tự động đến truy xuất kiến thức từ tài liệu nội bộ (RAG).

🌟 Tính Năng Nổi Bật
  Cộng Tác Đa Tác Nhân (Role-Based): Điều phối các Agent chuyên biệt (Planner, Coder, Reviewer) để đảm bảo chất lượng thực thi công việc cao nhất.
  
  Tích Hợp RAG (Retrieval-Augmented Generation): Trò chuyện và đặt câu hỏi trực tiếp trên các tài liệu cá nhân (PDF, DOCX, TXT) thông qua Agent RAG chuyên dụng và cơ sở dữ liệu vector ChromaDB.
  
  Thực Thi Mã Tự Động: Cho phép AI tự viết và chạy các đoạn mã Python trong môi trường Docker sandbox an toàn để xử lý dữ liệu, vẽ biểu đồ và quản lý tệp tin.
  
  Hệ Thống Tự Sửa Lỗi (Self-Correction): Agent Reviewer (QA) sẽ kiểm tra mã nguồn từ Coder và yêu cầu chỉnh sửa nếu có lỗi cho đến khi đạt kết quả hoàn hảo.
  
  Bộ Nhớ Hội Thoại Bền Vững: Tích hợp SQLite để lưu trữ lịch sử chat, giúp duy trì ngữ cảnh ngay cả khi tải lại trang hoặc khởi động lại hệ thống.
  
  Công Cụ Mở Rộng: Hỗ trợ đăng ký các công cụ Python tùy chỉnh (ví dụ: tính toán biểu thức toán học, tìm kiếm file nâng cao).

🏗️ Kiến Trúc Hệ Thống
Hệ thống sử dụng mô hình quản lý GroupChat, nơi các tác nhân cộng tác dưới sự giám sát của GroupChatManager:
  UserProxy (Người đại diện): Đóng vai trò quản trị viên, kích hoạt việc thực thi mã và quản lý các công cụ.
  
  Planner (Người lập kế hoạch): Phân tích yêu cầu và chia nhỏ các tác vụ phức tạp thành các bước có thể thực hiện.
  
  Coder (Lập trình viên): Chuyên gia Python chịu trách nhiệm viết mã nguồn để giải quyết vấn đề.
  
  Reviewer (Người kiểm duyệt): Kỹ sư QA kiểm tra mã nguồn, đảm bảo tính đúng đắn và xác nhận hoàn thành công việc.
  
  RAG_Proxy (Trạm dữ liệu): Tác nhân chuyên trách việc phân tích và truy xuất kiến thức từ thư mục ./docs.
