```mermaid
flowchart TD
    %% ==================== 1. INPUTS ====================
    subgraph S0["1. Đầu vào (Inputs)"]
        direction LR
        IN1["api_specification.md<br/>(Method, URL, Headers, Schema)"]
        IN2["README.md<br/>(FR-04, FR-08, FR-18, FR-10, SEC-01..07)"]
        IN3["SKILLS.md & target_endpoint<br/>(Quy tắc Single-Fault, X-Student-Id: 23120242)"]
    end

    %% ==================== 2. STAGE 1 ====================
    subgraph S1["2. Giai đoạn 1: Trích xuất Đặc tả & Ràng buộc"]
        PARSE["extract_endpoint_contract()<br/>Hợp nhất tham số, quyền JWT/Role, luật trạng thái & schema"]
        CONTRACT(["EndpointContract"])
        PARSE --> CONTRACT
    end

    %% ==================== 3. STAGE 2 ====================
    subgraph S2["3. Giai đoạn 2: Tổng hợp Ma trận Kiểm thử (Test Matrix Synthesis)"]
        direction LR
        M1["analyze_domain_and_bva()<br/>• Phân hoạch tương đương (EP)<br/>• BVA 3 giá trị (LB-1..UB+1)<br/>• Weak Normal & Single-Fault"]
        M2["analyze_state_transitions()<br/>• Máy trạng thái FR-10<br/>• Luồng hợp lệ, nhảy cóc,<br/>đi lùi & trạng thái kết thúc"]
        M3["analyze_security_vectors()<br/>• SEC-02: Thiếu/sai JWT<br/>• SEC-03/06: Leo thang quyền<br/>• SEC-04/05: XSS & SQLi"]
        M4["analyze_response_schema()<br/>• HTTP Status & Content-Type<br/>• Kiểu dữ liệu JSON<br/>• Chống rò rỉ password"]
    end

    %% ==================== 4. STAGE 3 ====================
    subgraph S3["4. Giai đoạn 3: Cổng Tự Kiểm Toán (Self-Audit Gate)"]
        AUDIT["self_audit_gate()<br/>1. Khử test case trùng lặp (Deduplication)<br/>2. Kiểm tra bất biến Single-Fault (tối đa 1 biến lỗi)<br/>3. Gắn cờ NEEDS_HUMAN_REVIEW nơi đặc tả mơ hồ"]
    end

    %% ==================== 5. STAGE 4 & HUMAN LOOP ====================
    subgraph S4["5. Giai đoạn 4: Xuất Hiện Vật & Vòng Lặp Kiểm Toán Con Người"]
        direction LR
        EMIT["emit_artifacts()<br/>Xuất hiện vật kiểm thử"]
        OUT1["Bảng Test Case<br/>(.md / .xlsx)"]
        OUT2["Postman Collection (.json)<br/>+ Pre-request X-Student-Id<br/>+ Dữ liệu DDT (.csv/.json)"]
        HUMAN["Human-in-the-Loop Audit & Execution<br/>• Gắn nhãn VALID / INVALID / INCOMPLETE<br/>• Bổ sung ≥ 5 ca biên thủ công<br/>• Đối chiếu backend/server.js & chạy Newman"]

        EMIT --> OUT1
        EMIT --> OUT2
        OUT1 --> HUMAN
        OUT2 --> HUMAN
    end

    %% ==================== LUỒNG KẾT NỐI CHÍNH ====================
    IN1 & IN2 & IN3 --> PARSE
    CONTRACT --> M1 & M2 & M3 & M4
    M1 & M2 & M3 & M4 --> AUDIT
    AUDIT --> EMIT
    HUMAN -. "Phản hồi hiệu chỉnh<br/>& cập nhật giả định" .-> PARSE

```