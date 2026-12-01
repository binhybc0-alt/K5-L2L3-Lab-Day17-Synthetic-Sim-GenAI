# Ảnh sinh bằng AI

## Model / công cụ

| Mục | Giá trị |
|---|---|
| Model | `stable-diffusion-v1-5/stable-diffusion-v1-5` |
| Thư viện | Hugging Face `diffusers` (`StableDiffusionPipeline`) |
| Hạ tầng | Google Colab, GPU **NVIDIA T4** |
| Kích thước ảnh | `768×432` (tỉ lệ 16:9, khớp FOV ngang 90° của camera CARLA) |
| `num_inference_steps` | `30` |
| `guidance_scale` | `7.5` |
| Seed | cố định theo từng nhóm để tái lập được kết quả |
| Giấy phép | CreativeML OpenRAIL-M (xem `data/class_pack/LICENSES/SD15.md`) |

## Prompt

**Negative prompt chung** (áp dụng cho cả 5 nhóm):

```
blurry, deformed, distorted, mutated, extra limbs, bad anatomy, cartoon, anime, 3d render, watermark, text, out of frame
```

**Prompt từng nhóm** (theo `SCENARIO.md` phần B):

| Mã | Kịch bản | Prompt |
|---|---|---|
| **G1** | Trẻ em xuất hiện từ sau xe buýt đang đỗ | `dashcam view photo, Vietnamese residential street, daytime, a child pedestrian stepping out from behind a parked city bus, realistic street photography` |
| **G2** | Đêm mưa, người băng qua đường | `dashcam view photo, Hanoi street at night, heavy rain, pedestrian crossing the road in front of a bus, wet asphalt road reflections, headlights` |
| **G3** | Ngõ hẹp ban ngày, nhiều người và xe đỗ | `dashcam view photo, narrow Vietnamese alley, parked cars on the side, pedestrians walking, motorbikes, daytime, realistic dashcam footage` |
| **G4** | Sương mù hoặc ngược sáng | `dashcam view photo, Vietnamese road in dense fog and low visibility, city bus and cars ahead, pedestrian walking on roadside, overcast` |
| **G5** | Giờ tan tầm đông đúc | `dashcam view photo, crowded Vietnamese city street at rush hour, city buses, cars, motorbikes with riders, pedestrians, daytime` |

## Số lượng

- **Sinh ra:** 30 ảnh (6 ảnh/nhóm × 5 nhóm).
- **Giữ lại:** **22 ảnh** — `g1_01`–`g1_05` (5), `g2_01`–`g2_05` (5), `g3_01`–`g3_05` (5), `g4_01`–`g4_03` (3), `g5_01`–`g5_04` (4).
- **Loại bỏ:** 8 ảnh — 4 ảnh vì biến dạng nặng (tay chân dính liền, xe méo, cột/ngọn hình phát sinh chiếm góc khung), 4 ảnh vì sai góc nhìn flycam (camera treo trên cao nhìn xuống mái nhà thay vì góc dashcam).
- **Tổng số box:** **89** (đếm từ `ai_images/boxes.xml`).

### Thống kê box theo lớp

| Lớp | Số box |
|---|---:|
| `person` | 30 |
| `car` | 50 |
| `bus` | 9 |
| **Tổng** | **89** |

### Thống kê box theo nhóm

| Nhóm | Số ảnh | person | car | bus | Tổng box |
|---|---:|---:|---:|---:|---:|
| G1 | 5 | 11 | 9 | 2 | 22 |
| G2 | 5 | 0 | 10 | 6 | 16 |
| G3 | 5 | 5 | 5 | 0 | 10 |
| G4 | 3 | 0 | 4 | 1 | 5 |
| G5 | 4 | 14 | 22 | 0 | 36 |
| **Tổng** | **22** | **30** | **50** | **9** | **89** |

Kiểm tra tự động bằng `tools/check_boxes.py`: đủ 22 ảnh, khớp 1-1 với danh sách file trên đĩa, chỉ dùng đúng 3 nhãn `person`/`car`/`bus`, không box nào nhỏ hơn `20×20` px, không box nào vượt ra ngoài khung ảnh.

## Lỗi thường gặp ở ảnh AI

### 1. Biến dạng cấu trúc người và phương tiện

Đây là lỗi nặng nhất và xuất hiện rõ ở **G3 và G5** — hai nhóm mật độ cao nhất:

- **Tay chân dính liền vào thân:** Ở `g5_02.png`, sáu người đi bộ được mô tả theo prompt "pedestrians" nhưng render thành một hàng cục mờ không phân biệt được chân tay; riêng người ở mép trái (`g5_02.png`, box `person` xtl=242) bị vặn nghiêng thành khối dẻ, đầu và thân không cùng hướng. Đây đúng là lỗi mà negative prompt `extra limbs, bad anatomy` chỉ làm giảm triệu chứng chứ không loại bỏ được.
- **Phương tiện méo / mất bánh:** `g3_05.png` có một chiếc ô tô (`car`, 206–306 × 214–286) bị méo, cắt cụt một phần thân xe và **không chạm mặt đường** — bánh xe chìm vào vùng ảnh, trông như xe đang lơ lửng. Xe đứng sát nhau trong ngõ hẹp cũng thường bị dính liền thành một khối không tách được đường ranh giới.
- **Ranh giới không xác định khi bị che:** Trong `g1_02.png`, đứa trẻ bước ra từ sau xe buýt bị hòa lẫn vào thân xe ở vùng chân, khiến không thể cắt ranh giới dưới chân đứa trẻ. Box `person` vì thế phải cắt cả phần thân xe bị che.

### 2. Thiếu người đi bộ trong cảnh đêm mưa (G2)

- **Toàn bộ 5 ảnh G2 không có một box `person` nào** (thống kê: person=0, car=10, bus=6), trong khi prompt của nhóm này yêu cầu rõ `pedestrian crossing the road in front of a bus`.
- **Nguyên nhân hiển nhiên:** ở điều kiện đêm + mưa, SD 1.5 ưu tiên render đèn pha, vệt nước và bóng đèn mờ; người đi bộ ở giữa đường là đối tượng tương phản thấp nên bị **thay thế hoàn toàn** bởi xe và ánh sáng, hoặc chỉ còn là một vệt tối không có ranh giới. Kiểm tra trực quan `g2_01`–`g2_05` xác nhận không có bóng người nào đứng trước xe buýt.
- **Hệ quả:** G2 **không bù được** đúng kịch bản S-01 mà lô CARLA đang thiếu. Đây là ca hiếm quan trọng nhất của bài (người băng qua đường trước xe buýt ban đêm), và đáng tiếc chính nhóm được giao để bù lại hụt lại.
- **Hướng khắc phục:** thêm tiền tố bối cảnh đêm (`at night, dark, low visibility`) thay vì để SD tự hiểu, đặt người ở gần camera và có đèn đèn pha chiếu trực tiếp (`a pedestrian in the headlights beam, wet clothing reflecting light`), hoặc dùng ControlNet/IP-Adapter để khóa bố cục có người.

### 3. Ảnh trống, không có xe ở G4 (sương mù)

- **G4 là nhóm ít box nhất: 5 box cho 3 ảnh** (car=4, bus=1, person=0), thấp nhất trong toàn bộ tập.
- **Nguyên nhân:** prompt `dense fog and low visibility` là điều kiện làm **xói mọc nội dung**. Trong `g4_01.png` chỉ còn đúng **một chiếc xe buýt mờ ở mép phải** (`bus`, 542–731 × 157–284) và một vùng trời trống; `g4_02.png` chỉ có **một ô tô nhỏ** (`car`, 99–171 × 227–293) giữa màn sương trắng đặc. Prompt còn yêu cầu `pedestrian walking on roadside` nhưng **không ảnh nào trong G4 có người** — sương mù đã xóa mất hoàn toàn.
- **Tệ hơn:** ở `g4_01.png` còn xuất hiện **cột điện / cột tín hiệu lơ lửng** ở góc phải, một artifact đặc trưng của SD khi nền trắng đặc không có tham chiếu vật thể.
- **Hệ quả:** G4 vốn được giao để bù "tầm nhìn thấp" — một edge case mà CARLA 0.9.16 không render được tốt — lại trở thành nhóm **ít giá trị nhất** vì gần như không có đối tượng để gán nhãn.
- **Hướng khắc phục:** giảm cường độ sương (`light fog, hazy` thay vì `dense fog`), thêm ánh sáng định hướng để tách vật thể khỏi nền (`morning fog, sunlight rays, silhouettes visible`), và chỉ yêu cầu 1–2 vật thể thay vì một cảnh đông đúc.

### 4. Sai góc nhìn flycam / cột cabin ở G3 và G5

- **G3 — cột chiếm góc khung:** `g3_01.png` có **một cột/ống khổng lồ chiếm ~1/3 chiều ngang bên trái** (từ `x=0` đến khoảng `x=250`, chạy từ trên xuống dưới khung). Đây là artifact kinh điển của SD khi sinh "narrow alley" — mô hình dựng một vật thể vô định ở đường biên khung để lấp chỗ trống. Ở `g3_03.png` và `g3_05.png` cũng xuất hiện dạng tương tự ở mép trái. Hệ quả trực tiếp: `g3_01.png` chỉ còn **1 box `person` duy nhất** và **không có xe nào** dù prompt yêu cầu `parked cars`, `pedestrians walking`, `motorbikes`.
- **G5 — góc flycam:** `g5_01.png` và `g5_04.png` bị camera **treo cao nhìn xuống**, thấy rõ mái nhà, mặt ngói và đường chân trời ở phía trên khung thay vì tầm mắt tài xế. `g5_01.png` còn có **một mảng sáng tròn ở góc trên phải** (artifact quầng nắng / mặt trời). Đây chính là lý do 4 ảnh của cả 2 nhóm bị loại khỏi tập giữ lại.
- **Nguyên nhân chung:** từ khóa `dashcam view photo` chỉ là một hint về ngữ nghĩa, SD 1.5 không có mô hình camera 3D nên **không kiểm soát được vị trí và độ cao của camera**; khi prompt mô tả cảnh rộng (`crowded city street`, `narrow alley`), mô hình chuyển sang góc cảnh drone/flycam.
- **Hướng khắc phục:** thêm ràng buộc tường minh về góc nhìn (`eye-level camera, camera mounted inside a car at 1.6m height, horizon in the middle of the frame, view blocked by a dashboard`, thêm `blurred car hood at the bottom`), và dùng ControlNet depth để cố định mặt phẳng đường.

### 5. Lệch bối cảnh giao thông Việt Nam

- SD 1.5 được huấn luyện chủ yếu trên ảnh phương Tây nên sinh ra **kiến trúc, biển báo và vạch kẻ đường kiểu Âu–Mỹ**; kiểu dáng xe buýt trong `g2_02.png`, `g2_05.png` và `g4_01.png` giống xe buýt thành phố châu Âu hơn là xe buýt Fuso Rosa kiểu Việt Nam mà kịch bản CARLA dùng.
- **Mật độ xe máy đặc trưng Việt Nam không tự nhiên:** `g5_02.png` có 6 người đi bộ nhưng gần như **không có xe máy** nào, dù prompt yêu cầu `motorbikes with riders` — mô hình thay xe máy bằng người đi bộ.

## So sánh với CARLA

| Tiêu chí | Ảnh AI | CARLA |
|---|---|---|
| Ground truth | **Thủ công** — 89 box, tự gán, sai số ranh giới với vật mờ/nhỏ | **Tự động và chính xác** — 2D bbox, instance mask, semantic mask, `visibility` cho từng actor |
| Tính nhất quán vật lý | Không có — mỗi ảnh độc lập, không kiểm soát khoảng cách (m), pitch camera, tiêu cự | Có — mô phỏng 3D vật lý thật, camera đặt đúng thông số S-01 |
| Chuỗi thời gian | Không — chỉ ảnh rời rạc, không sinh được video liên tục | Có — mô phỏng thời gian thực, mọi frame đều nhất quán |
| Tình huống biên hiếm | Rẻ và nhanh — chỉ cần đổi prompt | Tốn công — phải lập trình tọa độ spawn actor, chỉnh thời tiết, đặt góc camera trong engine 3D |
| Đa dạng bối cảnh & ánh sáng | Cao — tái hiện được đêm mưa, sương mù, giờ tan tầm chỉ với vài từ khoá | Thấp — một bản đồ Town03, một bộ thông số thời tiết, lặp lại mẫu nhìn quen thuộc |
| Chi phí | Vài phút trên Colab T4 | Phải cài CARLA 0.9.16 + cấu hình GPU, chạy lại từng lần |
| Kiểm soát chính xác | Không — không kiểm soát được vị trí/độ cao camera (xem lỗi flycam) | Tuyệt đối — mọi thông số trong SCENARIO.md đều đặt được |

### Ảnh AI hơn CARLA

- **Đa dạng bối cảnh và ánh sáng tự nhiên:** Dễ dàng tái hiện các tình huống đặc thù mà CARLA khó dựng sẵn như ngõ hẹp đông đúc (G3), sương mù dày đặc (G4), ánh đèn đường phản chiếu trên mặt nhựa ướt ban đêm (G2) và không bị lặp lại một mẫu map duy nhất như Town03.
- **Tốc độ tạo tình huống biên (Edge Cases):** Chỉ cần thay đổi câu lệnh prompt là có thể sinh ngay tình huống nguy hiểm hiếm gặp (trẻ em bước ra từ sau xe buýt) mà không tốn công lập trình tọa độ spawn actor hay chỉnh thời tiết trong engine 3D.
- **Chi phí biên rất thấp:** toàn bộ 30 ảnh chạy trong một phiên Colab T4, không cần môi trường mô phỏng nặng.

### Ảnh AI kém CARLA

- **Không có nhãn tự động (Ground Truth):** CARLA xuất tự động chính xác tuyệt đối 2D bounding box, instance mask, semantic mask và tỷ lệ che khuất (`visibility`) cho hàng nghìn frame; trong khi ảnh AI bắt buộc phải lọc ảnh lỗi và gán nhãn thủ công từng box bằng tay, tốn nhiều thời gian và dễ sai lệch ranh giới với vật thể mờ/nhỏ.
- **Thiếu tính nhất quán vật lý và chuỗi thời gian (Temporal Consistency):** Các ảnh AI sinh ra độc lập từng tấm rời rạc, không tạo được chuỗi video liên tục theo từng frame hay kiểm soát chính xác khoảng cách mét (10–12 m), góc pitch camera và tiêu cự như trên trình mô phỏng CARLA.
- **Độ phủ tình huống không đạt yêu cầu:** Chính G2 — nhóm được giao để bù tình huống quan trọng nhất — **không sinh được người đi bộ nào** (person=0/5 ảnh) và G4 — nhóm bù "tầm nhìn thấp" — gần như trống (5 box/3 ảnh). Cả hai đều là edge case mà CARLA đã thất bại, nên AI **không bù được** phần thiếu của lô CARLA mà bài toán giao.
- **Ảnh nhiễu:** 8/30 ảnh phải loại bỏ vì biến dạng cấu trúc hoặc sai góc nhìn, tức tỉ lệ giữ được chỉ **22/30 = 73%**. CARLA cho ra ảnh luôn đúng bố cục dù nội dung hơi nghèo.

### Kết luận

Ảnh AI **bổ sung** cho CARLA về độ đa dạng bối cảnh, ánh sáng và tốc độ tạo edge case; CARLA **vượt trội** về ground truth tự động, tính nhất quán vật lý và khả năng dựng lại đúng kịch bản. Trong bài này ảnh AI đã sinh thành công ca hiếm **trẻ em bước ra từ sau xe buýt** (G1, 11 box person + 9 car + 2 bus) và ca **giờ tan tầm đông đúc** (G5, 36 box) — hai kịch bản mà lô CARLA chưa có; nhưng **thất bại** ở hai kịch bản còn thiếu quan trọng nhất là **đêm mưa có người băng qua đường** (G2) và **sương mù tầm nhìn thấp** (G4). Nếu được chạy lại, nên ưu tiên nâng `num_inference_steps` lên 50, bổ sung ControlNet depth để cố định góc camera dashcam và viết lại prompt G2/G4 theo hướng giảm hiệu ứng xói mờ nội dung.
