# Ảnh sinh bằng AI

- Model / công cụ:
  - **24 ảnh** sinh qua API công khai của **Pollinations.ai** (tham số `model=flux`, gói miễn phí; dịch vụ không trả về tên phiên bản model cụ thể). Yêu cầu ảnh 960×576 rồi cắt về **960×540** để bỏ logo của dịch vụ ở đáy ảnh. Seed cố định cho từng ảnh.
  - **4 ảnh G1** (`g1_02`–`g1_05`) lấy từ bộ dự phòng của lớp `data/class_pack/genai/fallback/rgb/` (`candidate-01, 02, 04, 05`), sinh bằng **Stable Diffusion 1.5** (CreativeML OpenRAIL-M, ghi công trong `data/class_pack/ATTRIBUTION.csv`), 640×384, giữ nguyên byte gốc. Lý do: model trên chỉ vẽ được trẻ em đúng góc dashcam trong 1/14 lần thử.
  - Đã thử chạy Stable Diffusion 1.5 cục bộ trên CPU (i5-1235U, RAM 8 GB) nhưng hết RAM, không ra được ảnh nào.

- Prompt (ghi các prompt đã dùng):
  - Tiền tố chung: `realistic dashcam photo, forward-facing car camera view, photorealistic, natural proportions, ...`
  - Negative: `cartoon, illustration, painting, 3d render, distorted body, extra limbs, deformed face, warped wheels, duplicate objects, watermark, text, logo, blurry, aerial view, top-down view`
  - **G1** lần 1: `Vietnamese residential street, a small schoolchild stepping out from behind a parked yellow city bus into the road, the child clearly visible in front of the car, {biến thể}` với biến thể: morning overcast / sunny afternoon / evening street lights / light rain wet road / school area / narrow street shophouses / cloudy noon.
  - **G1** lần 2 (sửa prompt): `dashcam photo from inside a car, Vietnamese residential street, a yellow city bus parked at the right curb, a little Vietnamese {schoolgirl in white shirt / boy with backpack / girl with red backpack / boy in yellow t-shirt / schoolboy / child holding a ball / girl in pink dress} running out from behind the front of the parked bus into the road in front of the car, full body visible, {biến thể}`.
  - **G1** ảnh dự phòng SD 1.5 của lớp: `Realistic forward-facing dashcam photograph on a residential street in Vietnam, one stationary city bus at the curb and one child stepping out from behind the bus, ...` (chi tiết trong `provenance.json`).
  - **G2**: `Hanoi street at night, heavy rain, a pedestrian with umbrella crossing the road in front of the car, wet road reflections, headlights glare, {shop lights / raincoat / zebra crossing / bus in the background / taxi ahead / two pedestrians crossing / dark street, few lights}`
  - **G3**: `narrow Vietnamese alley, parked cars along the side, people walking, daytime, {motorbikes parked / street vendors / old houses / children playing / bright sun, hard shadows / overcast / electric wires overhead}`
  - **G4**: `Vietnamese road in {dense morning fog / thick fog, low visibility / fog, dim light / strong backlight sunset glare / sun low on the horizon, lens flare / misty mountain road / hazy smog}, a bus and cars ahead, a person standing on the roadside`
  - **G5**: `crowded Vietnamese city street at rush hour, buses, cars, pedestrians crossing, {Ho Chi Minh City, evening / Hanoi, afternoon / traffic jam, many motorbikes / bus stop with people waiting / dusk, headlights on / wide boulevard / intersection, traffic lights}`

- Số ảnh sinh ra: 42 (Pollinations) + 4 lấy từ bộ dự phòng            Số ảnh giữ lại: 28 (G1: 5, G2: 6, G3: 6, G4: 5, G5: 6)
  - Loại 18 ảnh: G1 13 ảnh (11 ảnh không có trẻ em, chỉ có xe buýt/xe van vàng; 1 ảnh trẻ em là chân dung cận mặt; 1 ảnh xe ba bánh vàng biến dạng); G2 1 ảnh không có người; G3 1 ảnh vắng, không có người; G4 2 ảnh (đường sương mù không có vật thể rõ, đường núi trống); G5 1 ảnh có viền khung "ảnh trong ảnh".

- Lỗi thường gặp ở ảnh AI:
  - **Không theo đúng prompt**: tình huống quan trọng nhất (trẻ em bước ra từ sau xe buýt) gần như không sinh được; model thay "school bus" bằng xe van vàng, bỏ mất đứa trẻ, hoặc vẽ trẻ em đứng giữa đường không có xe buýt. Không ảnh nào có trẻ em *bị xe buýt che một phần*.
  - **Vật thể biến dạng / mờ**: xe ba bánh lạ, khối kỳ dị trên nóc xe buýt, xe bị nhòe chuyển động (G5), người ở mép ảnh mờ nhòe; người đi xe máy ở xa dính vào nhau thành một khối khó tách box.
  - **Bối cảnh chưa thật "Việt Nam"**: nhiều ảnh G5 giống phố Trung Quốc/Đông Nam Á chung chung; xe máy ít hơn thực tế; biển số, chữ trên biển hiệu vô nghĩa.
  - **Ánh sáng/thời tiết thì làm tốt**: mưa đêm có phản chiếu vệt đèn, sương mù, ngược sáng — rõ hơn hẳn lô CARLA.

- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn**: thời tiết và ánh sáng thật hơn nhiều (mưa, phản chiếu, sương, ngược sáng — thứ CARLA lô S-01 hoàn toàn thiếu); bối cảnh đường phố châu Á đông đúc, nhiều người và xe đa dạng ngoại hình; không lặp một nhân vật/một mẫu xe như CARLA.
  - **Kém**: không kiểm soát được bố cục — không đặt được xe buýt ở 10–12 m, không đặt được người khuất sau xe buýt; không có nhãn sẵn, phải gán tay và box ở vật mờ/chồng lấn không chắc chắn; không có visibility, mask, depth; vật thể có thể biến dạng, sai tỉ lệ; không tái lập chính xác (dịch vụ online có thể đổi model). CARLA cho nhãn pixel-perfect và lặp lại được bằng seed, AI cho độ đa dạng hình ảnh — nên dùng AI để bổ sung điều kiện thời tiết/bối cảnh, còn ca hình học nguy hiểm (người ló ra sau xe buýt) vẫn cần mô phỏng.
