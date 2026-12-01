# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: bus 1 (224,73,579×242, vis 0.986); person 1 (id3, 42×128, vis 1.0); car 0 có box. JSON: 1 bus / 11 car / 4 person.
- Nhận xét nhãn: 12/16 actor bị để bbox=null, vis=0 (11 xe + 3 người), nên mask `instance/` chỉ có id 1 và 3 và `class/` có 0 pixel class car — đúng 0/11 xe được gán nhãn dù kịch bản yêu cầu mật độ 40 xe. Người id3 vis=1.0 (không che) và nằm giữa xe buýt (dx=+0.06, cao bằng 53% chiều cao bus), overlap vùng bus 84%. Bus rộng 579 px = 60% khung, quy ra ~7,3 m — gần hơn mục tiêu 10–12 m.
- Cần cải thiện kịch bản: lùi xe buýt ra 10–12 m (bề ngang ~400–470 px) và ép gán nhãn ít nhất 1 xe con phía trước + 2–3 người đi bộ nền để class car không rỗng.


## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: bus 1 (96,52,659×271, vis 0.938); person 1 (id3, 48×145, vis 1.0); car 0 có box. JSON: 1 bus / 29 car / 11 person (41 actor).
- Nhận xét nhãn: 39/41 actor trống nhãn, chỉ 2 box/ảnh (bus + người) cho cả ảnh có mật độ 29 xe. Người id3 che 2.610 px lên thân bus; visibility bus ghi 0.938 ⇒ 8.939 px bị che, nhưng chỉ 2.610 px giải thích được bằng người và mask bus không có lỗ hổng cột nào → con số visibility không tái lập chắc chắn từ nhãn (lệch ~4 điểm so với bộ chuẩn 27 frame còn lại). Bus rộng 659 px (69% khung, ~6,3 m) và đứng sát mép trái (x=96, còn 96 px) → gần như chắn ngang toàn bộ tầm nhìn, đúng ý định kịch bản.
- Cần cải thiện kịch bản: giữ xe buýt ở 10–12 m để không chiếm 69% khung, thêm 1 xe con chạy cùng chiều phía trước và 2 người đi bộ để dựng lại mật độ 30+ xe có nhãn.


## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: bus 1 (133,75,569×240, vis 0.987); person 1 (id3, 40×120, vis 0.999); car 0 có box. JSON: 1 bus / 5 car / 1 person.
- Nhận xét nhãn: cảnh gần như trống — 4/7 actor không có box, không có xe con nào được gán nhãn dù kịch bản yêu cầu "một xe con phía trước". Người vis=0.999, che bus 88%, đứng chính giữa xe buýt (dx=−0.01) nên đây là người đứng chặn giữa bus chứ không phải người đang băng ngang. Bus 569 px ≈ 7,5 m, sát mép trái (x=133).
- Cần cải thiện kịch bản: thêm xe con phía trước và 2–3 người đi bộ, đặt người chính ở 1/4 chiều ngang khung để thực sự thể hiện "băng qua đường" thay vì đứng giữa xe buýt.


## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: bus 1 (175,86,533×230, vis 0.926); person 1 (id3, 44×123, vis 1.0); car 1 (id16, 129×39, vis 1.0, x=774). JSON: 1 bus / 24 car / 12 person.
- Nhận xét nhãn: 35/37 actor trống. Visibility bus 0.926 ⇒ 7.609 px bị che, trong đó người id3 chỉ giải thích 2.314 px và mask bus không có lỗ hổng → ~5.000 px che không được mô tả bởi nhãn nào, lệch ~5 điểm so với bộ chuẩn 27 frame còn lại. Car id16 nằm sát mép phải (x=774, kết thúc ở 903), cao 39 px = 6% chiều cao khung, là nhãn xe con duy nhất trong 30 ảnh nhưng nhìn như xe chạy song song chứ không phải "xe phía trước" như kịch bản mô tả. Người vis=1.0, không có tình huống khuất.
- Cần cải thiện kịch bản: đưa xe con vào giữa khung (x≈480–650, cao ≥60 px) và đặt người ở mép phải đang che bus một phần để có mẫu che khuất thật.


## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: bus 1 (20,25,713×316, vis 0.987); person 1 (id3, 46×156, vis 0.999); car 1 (id4, 77×5, vis 0.012). JSON: 1 bus / 3 car / 8 person.
- Nhận xét nhãn: bus sát mép trên-trái (x=20, y=25), rộng 713 px = 74% khung (~5,7 m) → gần như chiếm toàn khung, vi phạm rõ khoảng cách 10–12 m. Car id4 có bbox 77×5 = 385 px nhưng chỉ 55 pixel thật, vis 0.012 → box quá nhỏ và gần như không nhãn. Người cao 156 px, vis 0.999, che bus 87%. Đây là frame "đẹp" nhất về bố cục nhưng tệ nhất về nhãn xe.
- Cần cải thiện kịch bản: giới hạn bề rộng bus ≤ 500 px và lọc bỏ các xe chỉ còn 1–2 pixel; thêm 1 xe con đầy đủ phía trước xe buýt.


## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: bus 1 (180,69,628×255, vis 0.985); person 1 (id3, 44×138, vis 1.0); car 0 có box. JSON: 1 bus / 8 car / 3 person.
- Nhận xét nhãn: 10/12 actor không có nhãn, `class/` không có pixel car. Người vis=1.0 và che bus 84%, dx=+0.14. Bus 628 px (~6,7 m) trong khi ảnh tối (mean 71, vùng đường mean 78) → không thấy vết phản chiếu ướt (frac pixel >200 trên đường = 0,00%), yêu cầu "mưa 42" không hiện ra trong ảnh.
- Cần cải thiện kịch bản: tăng wetness/precipitation để đường có phản chiếu đèn và vệt mưa, đồng thời gán nhãn đủ xe đi lại trên đường.


## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: bus 1 (265,88,554×228, vis 0.986); person 1 (id3, 38×119, vis 1.0); car 2 (id7 82×18 vis 0.183; id12 207×71 vis 0.935). JSON: 1 bus / 10 car / 3 person.
- Nhận xét nhãn: car id7 cao 18 px (dưới ngưỡng 20 px) với 885 pixel thật → nằm ở ranh giới "quá nhỏ", dễ thành nhãn rác khi train. Car id12 x=0 nên bị cắt cụt bởi mép trái khung (207×71 nhưng nằm nửa ngoài ảnh). 10/14 actor không nhãn. Người id3 vis=1.0, không che, che bus 88%.
- Cần cải thiện kịch bản: chỉ giữ xe có bề rộng ≥ 30 px và giữ cả 2 xe trong khung; thống nhất quy tắc loại xe chạm mép khung.


## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: bus 1 (190,68,606×260, vis 0.986); person 1 (id3, 49×138, vis 1.0); car 1 (id2, 38×9, vis 0.031). JSON: 1 bus / 14 car / 6 person.
- Nhận xét nhãn: car id2 38×9 = 342 px nhưng chỉ 185 pixel thật, vis 0.031 → box dưới 20×20, cần loại hoặc gán lại. 19/21 actor trống nhãn. Ảnh sáng bất thường: mean 98, p95 = 229, 14,9% pixel >180 (các frame khác 0,02–7,9%) → cháy sáng/đèn pha, không đúng "chập tối mặt trời −8°". Người vis=1.0, che bus 87%.
- Cần cải thiện kịch bản: giữ ngưỡng phơi sáng ≤ p95 190 và thêm 2 xe con phía trước có box ≥ 80×40.


## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: bus 1 (107,52,614×275, vis 0.988); person 1 (id3, 43×133, vis 1.0); car 0 có box. JSON: 1 bus / 2 car / 5 person.
- Nhận xét nhãn: 6/8 actor không nhãn (2 xe + 4 người) → `class/` không có pixel car, mật độ thực tế gần như bằng 0, không có "xe chạy tự do trên bản đồ" như kịch bản yêu cầu. Người vis=1.0, dx=+0.18, che bus 89%. Bus 614 px ≈ 6,8 m.
- Cần cải thiện kịch bản: bổ sung 5–8 xe chạy tự do có nhãn đầy đủ ở mức 40–60% khung và 3–4 người đi bộ ở xa (h 30–60 px).


## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: bus 1 (122,67,604×255, vis 0.980); person 1 (id3, 45×129, vis 1.0); car 0 có box. JSON: 1 bus / 1 car / 3 person.
- Nhận xét nhãn: 4/5 actor không nhãn; chỉ 1 xe trong bản đồ nên chắc chắn không đạt "tối đa 40 xe". Người id3 vis=1.0, che bus 87%, dx=−0.14 (trái). Ảnh tối (mean 68, sky 55.8) nhưng vùng đường không có phản chiếu ướt (frac>200 = 0,00%) → mưa không hiện.
- Cần cải thiện kịch bản: tăng mật độ xe và bật wet road reflections; giữ 1 xe con ở 1/3 khung.


## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: bus 1 (157,78,544×239, vis 0.989); person 1 (id3, 38×115, vis 1.0); car 0 có box. JSON: 1 bus / 1 car / 1 person.
- Nhận xét nhãn: frame trống nhất lô: đúng 3 actor (1 bus, 1 car, 1 person), cả 2 xe không có box → không có tác vụ nào nào để học ngoài bus + người. Người id3 38×115, vis=1.0, che bus 91%. Bus 544 px ≈ 7,9 m.
- Cần cải thiện kịch bản: loại frame quá trống khỏi tập QC hoặc bổ sung tối thiểu 2 xe + 2 người có nhãn cho mỗi ảnh.


## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: bus 1 (46,32,680×302, vis 0.978); person 1 (id3, 52×146, vis 1.0); car 0 có box. JSON: 1 bus / 21 car / 14 person (36 actor).
- Nhận xét nhãn: 34/36 actor không có nhãn dù mật độ cao → nhãn thực chỉ còn 2 đối tượng. Người vis=1.0, che bus 89%, dx=−0.17. Bus 680 px = 71% khung (~6,0 m), gần như chắn ngang đường — đúng tinh thần kịch bản nhưng sai khoảng cách 10–12 m.
- Cần cải thiện kịch bản: giữ bề ngang bus nhưng đẩy ra 10–12 m, và gán nhãn cho ít nhất 3 xe đi cùng chiều + 2 người để mật độ trong ảnh khớp với mật độ trong JSON.


## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: bus 1 (242,94,533×216, vis 0.989); person 1 (id3, 36×113, vis 1.0); car 2 (id2 80×6 vis 0.028; id17 23×29 vis 0.265). JSON: 1 bus / 15 car / 12 person.
- Nhận xét nhãn: cả 2 xe có nhãn đều là mảnh vụn — id2 cao 6 px (144 px thật), id17 23×29 với 410 px thật; cả hai đều nằm sát mép dưới khung (y=284, 235) nên chỉ thấy phần đuôi. 25/28 actor trống. Người nhỏ nhất trong lô (36×113), vis=1.0, che bus 79%.
- Cần cải thiện kịch bản: bỏ các xe chỉ lộ 1–6 px, thay bằng xe đứng chéo 3/4 thân (≥ 60×40) và bố trí lại người để có dạng che khuất một phần.


## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: bus 1 (130,66,615×263, vis 0.987); person 1 (id3, 48×140, vis 1.0); car 1 (id14, 181×59, vis 0.968, x=779). JSON: 1 bus / 21 car / 11 person.
- Nhận xét nhãn: car id14 là mẫu xe con tốt nhất lô (181×59, vis 0.968) nhưng vẫn nằm sát mép phải (x=779, tràn 0 px) và là 1/3 chiều ngang khung → đọc như xe chạy song song chứ không phải xe phía trước. 31/33 actor trống. Người vis=1.0, che bus 86%.
- Cần cải thiện kịch bản: đặt xe con phía trước ở x≈520, y≈250 để có chiều cao 60–90 px; giữ xe này làm chuẩn cho frame đông phương.


## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: bus 1 (175,86,564×230, vis 0.981); person 1 (id3, 38×122, vis 0.999); car 0 có box. JSON: 1 bus / 30 car / 12 person (43 actor — nhiều nhất lô).
- Nhận xét nhãn: JSON khai 30 xe + 12 người (đúng trần mật độ) nhưng 41/43 actor không có bbox → `class/` không có pixel car, mô tả kịch bản về mật độ hoàn toàn không thể kiểm chứng từ ảnh. Người vis=0.999, che bus 86%, dx=+0.38.
- Cần cải thiện kịch bản: giữ nguyên mật độ 30–40 xe nhưng phải gán nhãn; đặt người đang băng ở giữa khung (dx≈0) để ảnh thể hiện đúng "người băng qua đường trước xe buýt".


## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: bus 1 (142,61,629×271, vis 0.978); person 2 (id3 48×145 vis 0.999; id7 53×187 vis 1.0); car 0 có box. JSON: 1 bus / 2 car / 4 person.
- Nhận xét nhãn: 1 trong 2 frame có người thứ hai như kịch bản yêu cầu, nhưng id7 đứng bên phải ngoài xe buýt (x=759, dx=+0.52), overlap bus chỉ 18% và hoàn toàn không bị che (vis=1.0) → không phải "người khuất sau xe buýt". Người id7 cao 187 px (lớn hơn id3 145 px) nên lại gần camera hơn. 5/7 actor không nhãn, không có xe nào.
- Cần cải thiện kịch bản: đặt người thứ hai SAU xe buýt (dx>0, vis 0,1–0,4, bbox bị bus cắt ngang) để có mẫu che khuất thật.


## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: bus 1 (139,39,656×298, vis 0.984); person 1 (id3, 53×148, vis 1.0); car 0 có box. JSON: 1 bus / 1 car / 1 person.
- Nhận xét nhãn: 3 actor, 1 xe không nhãn → frame gần như trống, không có giá trị huấn luyện. Người id3 vis=1.0, che bus 89%, dx=−0.25. Bus 656 px ≈ 6,3 m. `class/` = 0 pixel car.
- Cần cải thiện kịch bản: bổ sung xe và người phụ có nhãn; hoặc loại khỏi bộ QC.


## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: bus 1 (102,46,726×292, vis 0.986); person 1 (id3, 52×163, vis 1.0); car 0 có box. JSON: 1 bus / 14 car / 13 person.
- Nhận xét nhãn: bus rộng nhất lô (726 px = 76% khung, ~5,6 m) → gần như chắn ngang, x=102 sát mép trái. 26/28 actor không nhãn. Người id3 cao 163 px (cao nhất nhóm chính), vis=1.0, che bus 82%. Ảnh sáng (mean 94, sky_std 53) và đường có 0,08% pixel >200 → phản chiếu ướt nhẹ.
- Cần cải thiện kịch bản: hạ bề ngang bus xuống ≤ 520 px để giữ tỷ lệ khung 55–65% và còn nhìn thấy xe con phía trước.


## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: bus 1 (215,80,582×237, vis 0.988); person 1 (id3, 27×126, vis 1.0); car 0 có box. JSON: 1 bus / 4 car / 1 person.
- Nhận xét nhãn: người hẹp nhất lô (27×126, 2.306 pixel thật, trong box 3.402) → biên dạng quá mảnh, có nguy cơ nhãn box "thân người" bị co lại do bị xe buýt/ánh sáng cắt. 4/6 actor không nhãn. Sky_std = 4,9 (đều tuyệt đối, không có mây/mưa), sky_p95 = 163 nhưng mưa không hiện. Người che bus 85%, vis=1.0.
- Cần cải thiện kịch bản: tăng mây 66 và mưa 42 để có nhiễu mưa thật; chọn pose người có bề ngang ≥ 35 px.


## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: bus 1 (150,63,594×258, vis 0.986); person 1 (id3, 41×128, vis 1.0); car 0 có box. JSON: 1 bus / 9 car / 6 person.
- Nhận xét nhãn: 14/16 actor không nhãn. Người vis=1.0, che bus 88%, dx=+0.26. Bus 594 px ≈ 7,1 m. Sky_std = 47,9 (nhiều mây) nhưng đường không có phản chiếu (frac>200 = 0,00%) → mây có, mưa không.
- Cần cải thiện kịch bản: bật precipitation cao hơn và wetness để đường phản chiếu; thêm xe con phía trước đã gán nhãn.


## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: bus 1 (161,60,687×271, vis 0.985); person 1 (id3, 54×154, vis 1.0); car 2 (id2 6×2 vis 0.001; id4 129×77 vis 0.580). JSON: 1 bus / 3 car / 1 person.
- Nhận xét nhãn: car id2 là box rác điển hình — 6×2 px, 9 pixel thật, vis 0.001, nằm ở (307,294) ngay dưới người: phải loại khỏi tập train. Car id4 (129×77, vis 0.580) là mẫu che khuất tốt nhất lô nhưng nằm sát mép trái (x=49). Người id3 54×154 vis=1.0, che bus 81%. Bus 687 px ≈ 6,0 m.
- Cần cải thiện kịch bản: đặt lại xe che (vis≈0,6) ở giữa khung và thêm tiêu chí loại xe < 20×20 px trong bước QC.


## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: bus 1 (230,74,552×249, vis 0.862); person 1 (id3, 44×137, vis 1.0); car 0 có box. JSON: 1 bus / 14 car / 6 person.
- Nhận xét nhãn: visibility bus 0.862 ⇒ 17.329 px bị che, trong khi người id3 chỉ che 1.944 px và mask bus không có lỗ hổng cột nào → 14.266 px (11,4% silhouette) là vùng không được gán nhãn lớp nào (bus+person union chỉ 111.308 px), và trường `class/` cũng không ghi nhận. 19/21 actor trống. Người vis=1.0, che bus 84%. Ảnh tối (mean 68) nhưng sky_std = 65 (nguồn sáng mạnh) và vùng đường mean 53.
- Cần cải thiện kịch bản: xuất lại visibility từ chính mask instance để nhất quán; bổ sung nhãn cho vật che xe buýt nếu có.


## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: bus 1 (159,51,683×282, vis 0.984); person 1 (id3, 49×153, vis 1.0); car 0 có box. JSON: 1 bus / 1 car / 1 person.
- Nhận xét nhãn: frame sáng nhất lô (mean 110, sky 93, p95 201) — trông như trời tối chứ không phải chập tối mặt trời −8°. Chỉ 3 actor, 1 xe không nhãn, `class/` không có pixel car. Người vis=1.0, che bus 83%. Bus 683 px ≈ 6,0 m.
- Cần cải thiện kịch bản: hạ độ sáng tổng thể (mục tiêu mean 55–85) và bổ sung xe đã nhãn cho mỗi frame.


## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: bus 1 (109,59,628×274, vis 0.660); person 1 (id3, 53×150, vis 1.0); car 0 có box. JSON: 1 bus / 1 car / 1 person.
- Nhận xét nhãn: lỗi nhãn nặng nhất lô: mask bus có lỗ hổng liên tục x=224–414 (190 px, ≈ 45.858 px mất) nên độ fill trong bbox chỉ 52% (các frame khác 74–81%), visibility 0.660 là hợp lý — nhưng vật che không có nhãn nào (không phải người: bus_px trong bbox người = 0) và lỗ hổng nằm trên vùng tối (mean 9–18) nên nghi vấn lỗi xuất mask chứ không phải vật che thật. Ảnh rất tối: mean 49, vùng đường mean 18,9.
- Cần cải thiện kịch bản: xuất lại mask/visibility cho frame này và kiểm tra chéo với ảnh gốc; loại ảnh quá tối (mean < 55) khỏi tập QC.


## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: bus 1 (145,69,547×248, vis 0.987); person 1 (id3, 33×117, vis 1.0); car 2 (id2 3×3 vis 0.002; id6 57×36 vis 0.457). JSON: 1 bus / 14 car / 2 person.
- Nhận xét nhãn: car id2 3×3 px = 7 pixel thật, vis 0.002 → nhãn rác. Car id6 (57×36, vis 0.457) bị che một nửa, nằm ở x=664 sát mép phải. 15/17 actor trống. Người id3 hẹp (33×117), vis=1.0, che bus 91%. Ảnh tối (mean 40, vùng đường 32) → mưa/đèn không đọc được.
- Cần cải thiện kịch bản: lọc box < 20×20 px, giữ xe che 0,4–0,6 ở giữa khung, và nâng độ sáng tối thiểu.


## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: bus 1 (211,52,654×279, vis 0.987); person 1 (id3, 48×146, vis 1.0); car 1 (id4, 9×4, vis 1.0). JSON: 1 bus / 2 car / 4 person.
- Nhận xét nhãn: lỗi số liệu rõ ràng nhất lô: car id4 có bbox 9×4 (36 px) nhưng visible_pixels = 27 và visibility ghi 1.0 — mâu thuẫn với định nghĩa (nếu bị che thì vis < 1; nếu không bị che thì bbox 9×4 không phải xe). 6/7 actor trống. Người vis=1.0, che bus 84%. Bus 654 px ≈ 6,3 m.
- Cần cải thiện kịch bản: sửa pipeline visibility (tính từ mask) và loại xe có bbox < 20×20 px; thêm xe chính đủ lớn để lớp car có mẫu thật.


## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: bus 1 (342,78,492×243, vis 0.797); person 1 (id3, 29×131, vis 1.0); car 0 có box. JSON: 1 bus / 6 car / 7 person.
- Nhận xét nhãn: tệ nhất về độ sáng: mean 30,7, p50 = 22, vùng đường mean 21,8, không pixel nào >200 → gần như đen, không kiểm chứng được "mưa 42" hay "chập tới". Visibility bus 0.797 ⇒ 23.844 px bị che, nhưng người chỉ che 1.009 px và mask bus có độ fill trong bbox bình thường (78%) → 21.243 px (18,1%) không được nhãn nào giải thích; độ fill của silhouette suy ra (0.982) cao hơn hẳn mọi frame khác (0.76–0.84). Bus hẹp nhất lô (492 px, 46°) nên người id3 cũng hẹp (29×131).
- Cần cải thiện kịch bản: loại frame quá tối khỏi bộ QC hoặc tăng độ sáng; đồng bộ lại trường visibility.


## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: bus 1 (97,61,670×274, vis 0.980); person 2 (id3 53×152 vis 1.0; id29 40×92 vis 0.999); car 0 có box. JSON: 1 bus / 22 car / 15 person (38 actor).
- Nhận xét nhãn: nhiều actor nhất lô (22 xe, 15 người) nhưng 36/38 không có nhãn. Người thứ hai id29 ở x=904 (sát mép phải, tràn 25 px ra ngoài), cao 92 px < 152 px của id3 nên ở xa hơn, nhưng vis=0.999 → hoàn toàn không bị che, không phải "người khuất sau xe buýt". Người id3 che bus 85%.
- Cần cải thiện kịch bản: đặt người thứ hai sau xe buýt với vis 0,1–0,4 và bbox bị bus cắt; gán nhãn một phần xe đi lại.


## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: bus 1 (227,75,598×245, vis 0.982); person 1 (id3, 40×131, vis 1.0); car 0 có box. JSON: 1 bus / 8 car / 3 person.
- Nhận xét nhãn: 10/12 actor trống, `class/` không có pixel car. Người vis=1.0, che bus 85%, dx=−0.17. Bus 598 px ≈ 7,0 m. Ảnh mean 84, đường có 3,26% pixel >180 nhưng frac>200 chỉ 0,00% → bề mặt ướt yếu.
- Cần cải thiện kịch bản: bổ sung xe có nhãn và tăng độ phản chiếu mặt đường ướt.


## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: bus 1 (275,89,539×226, vis 0.985); person 1 (id3, 38×117, vis 1.0); car 1 (id2, 81×11, vis 0.094). JSON: 1 bus / 26 car / 10 person.
- Nhận xét nhãn: car id2 cao 11 px (dưới 20 px), 428 px thật, vis 0.094 → box nằm sát mép dưới (y=278), chỉ thấy nóc xe. 35/37 actor trống dù JSON khai 26 xe. Người vis=1.0, che bus 89%. Bus 539 px ≈ 8,0 m — gần đúng 10–12 m nhất lô.
- Cần cải thiện kịch bản: giữ khoảng cách 8–10 m như frame này; thay box xe mảnh bằng xe 3/4 thân và gán nhãn nhiều xe hơn.


## Tổng kết cả lô

Số liệu tổng hợp từ `labels_carla/objects.json` + mask `instance/`, `class/` đối chiếu `data/class_pack/road/qc/rgb/`.

- 3 vấn đề lặp lại nhiều nhất:
  1. **Nhãn xe gần như không tồn tại.** 30 ảnh chỉ có 76 box (bus 30, person 32, car 14) = 2,5 box/ảnh; chỉ 10/30 ảnh có ít nhất 1 xe. Trong khi JSON khai tới 43 actor/ảnh (72f550e0: 30 xe + 12 người; 097fbf54: 29 xe + 11 người), tất cả đều để `bbox_xywh=null`, `visibility=0` → `class/` có 0 pixel class car ở 18/30 ảnh. Kịch bản yêu cầu "tối đa 40 xe, 20 người" không thể kiểm chứng bằng 1 pixel nào.
  2. **Box quá nhỏ / nhãn rác:** 8/30 ảnh có ít nhất 1 xe với cạnh < 20 px — cac46a37 (3×3, 7 px thật, vis 0.002), a3cc7d29 (6×2, 9 px, vis 0.001), d5f2d73a (9×4, 27 px), f49a4e3a (81×11, vis 0.094), 40394169 (38×9, vis 0.031), 659549ba (80×6, vis 0.028), 2b359456 (77×5, vis 0.012), 3c3a5540 (82×18, vis 0.183). Ngoài ra d5f2d73a có xe ghi `visibility=1.0` cho box 9×4 — mâu thuẫn định nghĩa.
  3. **`visibility` lệch ở 5 ảnh.** 25/30 ảnh có `visible_pixels` khớp tuyệt đối với mask `instance/` và `visibility` tái lập được (bus + người che phủ đúng silhouette, sai số ≤ 1,2%). Ngoại lệ: ba18d40f (0.660 — mask bus có lỗ hổng thật), dc597ecd (0.797 — 21.243 px không giải thích được, silhouette suy ra 0.982 cao hơn mọi frame khác), aa16401a (0.862 — 14.266 px không giải thích được), 097fbf54 (0.938) và 1ec8b76a (0.926) (~5.000 px không giải thích được). Tổng cộng 5 ảnh có `visibility` không nhất quán với bộ nhãn.
- Tình huống còn thiếu:
  - **Khoảng cách xe buýt sai toàn bộ lô.** Bề ngang bus 492–726 px ⇒ quy ra 5,6–8,8 m (ước lượng theo Fuso Rosa dài 7,5 m, FOV 90°), không frame nào đạt 10–12 m; bus chiếm 51–76% chiều ngang khung và luôn nằm sát mép trái/phải.
  - **Không có mẫu "người che khuất sau xe buýt".** Cả 32 nhãn person đều `visibility ≥ 0.999`; người chính luôn là instance id3, luôn đứng giữa xe buýt che 21–44% diện tích bus, tức là *đứng chắn trước bus*, không phải đang băng qua. Hai frame có người thứ hai (8a6f0943 id7 53×187, e04b23dc id29 40×92) đều hoàn toàn không bị che (vis 1.0 / 0.999).
  - **Mưa không hiện.** 28/30 ảnh không có pixel >200 ở vùng đường (y 380–540) ⇒ không có phản chiếu mặt đường ướt; sky_std thấp (4,9–20) ở nhiều ảnh. Ngược lại có ảnh cháy sáng: 40394169 (mean 98, p95 229, 14,9% pixel >180), b5167bd2 (mean 110, sky 93). Ba frame gần như đen, không dùng được: dc597ecd (mean 30,7), cac46a37 (40,0), ba18d40f (49,1, đường 18,9).
  - **Một lỗi mask nghiêm trọng:** ba18d40f có lỗ hổng liên tục x=224–414 trong mask bus (≈45.858 px, fill trong bbox chỉ 52% so với 74–81% bình thường) mà không có nhãn nào cho vật che.
- Đề xuất kịch bản cho lần chạy sau:
  1. Đẩy xe buýt ra 10–12 m (bề ngang mục tiêu 400–470 px, chiếm ≤55% khung), bỏ ràng buộc sát mép khung.
  2. Sinh người theo 3 biến thể tách bạch: (a) đang băng ngang qua đường ở 1/4 và 3/4 chiều ngang, (b) đứng sát mép xe buýt che 30–60% thân bus (vis 0,4–0,7), (c) đứng sau xe buýt với bbox bị bus cắt ngang (vis 0,1–0,4). Yêu cầu tối thiểu 20% số ảnh có người bị che.
  3. Bắt buộc mỗi ảnh có ≥ 3 xe có nhãn đầy đủ (1 xe con phía trước ở x 500–700, 1–2 xe đi cùng chiều, 1 xe che 0,4–0,6), cộng 3–5 người ở xa (h 30–90 px) để `class/` không rỗng.
  4. Thêm bước QC tự động: loại box có cạnh < 20 px hoặc `visible_pixels < 50`; kiểm tra `|visibility − (1 − pixel_che/visible_pixels)| < 0,01`; kiểm tra mỗi ảnh có ≥ 1 pixel class car; loại ảnh có mean < 55.
  5. Xuất lại `visibility` từ chính mask `instance/` thay vì giá trị ngoài, để trường này luôn tái lập được; hiện 5/30 ảnh không khớp với bộ nhãn.
  6. Cân bằng độ sáng: mục tiêu mean 55–85, p95 ≤ 190; bật wetness/precipitation để vùng đường có ≥ 0,5% pixel >200 phản chiếu đèn.
