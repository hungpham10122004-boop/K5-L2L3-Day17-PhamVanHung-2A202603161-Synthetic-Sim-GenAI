# Ảnh sinh bằng AI

- Model / công cụ:
  - Cả 28 ảnh đều tự sinh qua API công khai của **Pollinations.ai** (`https://image.pollinations.ai/prompt/...`), tham số `model=flux`, gói miễn phí. Dịch vụ không trả về tên phiên bản model cụ thể.
  - **Logo:** gói miễn phí đóng logo "pollinations.ai" ở góc dưới phải; tham số `nologo` chỉ có tác dụng khi có tài khoản. Em yêu cầu ảnh 960×576 rồi **cắt 36 px đáy (dải chứa logo) để còn 960×540**. Đây là chỉnh sửa của em, không phải ảnh gốc của dịch vụ. Ghi công ảnh: *generated with Pollinations.ai*.
  - Tái lập: `report/ai_images_provenance.csv` ghi cho từng ảnh tên file, seed, prompt và negative prompt đầy đủ. Chạy `python scripts/gen_ai_images.py --out out/regen` để tạo lại. Model phía dịch vụ có thể được cập nhật nên ảnh tạo lại có thể không giống từng pixel.
  - Đã thử chạy Stable Diffusion 1.5 cục bộ trên CPU (i5-1235U, RAM 8 GB) nhưng hết RAM, không ra được ảnh nào.

- Prompt (đầy đủ từng ảnh trong `report/ai_images_provenance.csv`):
  - Tiền tố chung cho G1 (lần 1–2) và G2–G5: `realistic dashcam photo, forward-facing car camera view, photorealistic, natural proportions`
  - Negative prompt (mọi ảnh): `cartoon, illustration, painting, 3d render, distorted body, extra limbs, deformed face, warped wheels, duplicate objects, watermark, text, logo, blurry, aerial view, top-down view`
  - **G1** thử 3 lần:
    1. `Vietnamese residential street, a small schoolchild stepping out from behind a parked yellow city bus into the road, the child clearly visible in front of the car, {biến thể}` (7 ảnh, chỉ 1 ảnh có trẻ em)
    2. `dashcam photo from inside a car, Vietnamese residential street, a yellow city bus parked at the right curb, a little Vietnamese {mô tả trẻ} running out from behind the front of the parked bus into the road in front of the car, full body visible, {biến thể}, photorealistic` (7 ảnh, không ảnh nào có trẻ em)
    3. Đưa đứa trẻ lên đầu prompt: `a Vietnamese {mô tả trẻ} walking out into the street from behind a large parked bus, the bus is parked at the roadside and partly hides the child, seen from a car dashcam driving toward them, street level view, Vietnam residential street, {biến thể}, realistic photo` (12 ảnh, 4 ảnh có cả trẻ em và xe buýt)
  - **G2**: `Hanoi street at night, heavy rain, a pedestrian with umbrella crossing the road in front of the car, wet road reflections, headlights glare, {shop lights / raincoat / zebra crossing / taxi ahead / two pedestrians crossing / dark street, few lights}`
  - **G3**: `narrow Vietnamese alley, parked cars along the side, people walking, daytime, {motorbikes parked / street vendors / old houses / children playing / bright sun, hard shadows / electric wires overhead}`
  - **G4**: `Vietnamese road in {dense morning fog / fog, dim light / strong backlight sunset glare / sun low on the horizon, lens flare, backlit silhouettes / hazy smog}, a bus and cars ahead, a person standing on the roadside`
  - **G5**: `crowded Vietnamese city street at rush hour, buses, cars, pedestrians crossing, {Hanoi, afternoon / traffic jam, many motorbikes / bus stop with people waiting / dusk, headlights on / wide boulevard / intersection, traffic lights}`

- Số ảnh sinh ra: 54            Số ảnh giữ lại: 28 (G1: 5, G2: 6, G3: 6, G4: 5, G5: 6)
  - Loại 26 ảnh:
    - G1 loại 21/26: 15 ảnh không có trẻ em (chỉ có xe buýt/xe van/xe tải hoặc chỉ người lớn), 4 ảnh có trẻ em nhưng không có xe buýt, 1 ảnh trẻ em là chân dung cận mặt, 1 ảnh xe ba bánh biến dạng.
    - G2 loại 1 (không có người), G3 loại 1 (vắng, không có người), G4 loại 2 (sương mù không có vật thể rõ; đường núi trống), G5 loại 1 (viền khung "ảnh trong ảnh").
  - **G1 chỉ đạt một phần kịch bản.** 5 ảnh giữ lại đều có trẻ em và xe buýt trong cùng khung hình, nhưng trẻ em đứng **trước hoặc cạnh đầu xe buýt**, không ảnh nào thể hiện đúng khoảnh khắc trẻ **ló ra từ sau xe buýt và bị xe che một phần**. Trong `g1_01` đứa trẻ đứng ngay trước camera, quay lưng lại, xe buýt ở phía trước.

- Lỗi thường gặp ở ảnh AI:
  - **Không theo đúng prompt:** tình huống quan trọng nhất (trẻ em bước ra từ sau xe buýt) rất khó sinh. Model thường bỏ mất đứa trẻ, thay xe buýt bằng xe van/xe tải, hoặc vẽ trẻ em giữa đường không có xe buýt (chỉ 5/26 ảnh G1 dùng được). Model không hiểu quan hệ không gian "phía sau, bị che".
  - **Góc nhìn sai:** nhiều ảnh G4 có nắp capo, táp-lô, tay tài xế hoặc tựa đầu chiếm 20–40% khung hình, che mất đường.
  - **Vật thể biến dạng / mờ:** xe ba bánh lạ, khối kỳ dị trên nóc xe buýt, xe nhòe chuyển động (G5), người ở mép ảnh mờ; người đi xe máy ở xa dính vào nhau thành một khối, khó tách box.
  - **Bối cảnh chưa thật "Việt Nam":** nhiều ảnh G5 giống phố châu Á chung chung; xe máy ít hơn thực tế; biển số, chữ trên biển hiệu vô nghĩa.
  - **Ánh sáng/thời tiết thì làm tốt:** mưa đêm có phản chiếu vệt đèn, sương mù, ngược sáng, rõ hơn hẳn lô CARLA.

- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn:** thời tiết và ánh sáng thật hơn nhiều (mưa, phản chiếu, sương, ngược sáng — thứ lô CARLA S-01 hoàn toàn thiếu); bối cảnh đường phố châu Á đông đúc, người và xe đa dạng ngoại hình; không lặp một nhân vật, một mẫu xe như CARLA.
  - **Kém:** không kiểm soát được bố cục — không đặt được xe buýt ở 10–12 m, không đặt được người khuất sau xe buýt (đúng điểm yếu ở G1); không có nhãn sẵn, phải gán tay và box ở vật mờ, chồng lấn không chắc chắn; không có visibility, mask, depth; vật thể có thể biến dạng, sai tỉ lệ; khó tái lập chính xác vì dịch vụ online có thể đổi model. CARLA cho nhãn chuẩn đến từng pixel và lặp lại được bằng seed, còn AI cho độ đa dạng hình ảnh. Nên dùng AI để bổ sung điều kiện thời tiết, bối cảnh; ca hình học nguy hiểm (người ló ra sau xe buýt) vẫn cần mô phỏng.
