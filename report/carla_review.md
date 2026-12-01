# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Chập tối, đèn đường bật, mặt đường ẩm hơi bóng nhưng không thấy hạt mưa rơi hay vũng nước. Xe buýt nằm ngang chắn trọn hai làn, người đi bộ áo kaki đang bước qua ngay trước bánh sau xe buýt. Không có xe con nào nhìn thấy dù kịch bản ghi "một xe con phía trước". Đúng ý S-01 về bố cục (bus ngang, người băng qua) nhưng sai về mưa và mật độ xe.
- Nhận xét nhãn: Box bus [224,73,579,242] ôm cả gương chiếu hậu bên phải, mask khít thân xe. Box person [528,208,42,128] sát, visibility 1.0 đúng. File có 11 car và 3 person bbox null (bị che hoàn toàn) cần loại khỏi nhãn huấn luyện. Không thấy vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Tăng precipitation lên 80–90 và precipitation_deposits ~60 để có vệt mưa và vũng nước thấy rõ; spawn xe con phía trước trong tầm nhìn (cách ego 6–8 m) thay vì để bị bus che.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Chập tối, ánh đèn đường mạnh làm phần trên ảnh hơi cháy sáng. Xe buýt bị đặt lệch, đuôi xe đè lên lề/đảo phân cách, sát tường bên phải; tán cây phía trước che một phần nóc xe. Người đi bộ đứng sát bánh trước. Mưa không thấy, chỉ có mặt đường ướt nhẹ.
- Nhận xét nhãn: Box bus [96,52,659,271] đúng phần nhìn thấy, visibility 0.938 hợp lý vì cây che nóc. Box person [620,207,48,145] sát. Có 29 car và 10 person bị che hoàn toàn (bbox null) — số rất lớn, cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ràng buộc vị trí spawn bus phải nằm trên lòng đường (kiểm tra waypoint lane_type = Driving), không chồng lên vỉa hè; giữ cây che nóc như một ca che khuất nhẹ hợp lệ.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Chập tối, đèn đường, nền là ngã tư rộng với nhà cao tầng. Xe buýt ngang đường ở khoảng cách hợp lý, người đi bộ băng qua ở giữa thân xe. Mặt đường khô hơn các ảnh khác, gần như không có dấu hiệu mưa. Bố cục đúng S-01, thời tiết sai.
- Nhận xét nhãn: Box bus [133,75,569,240] và person [394,210,40,120] đều sát, mask đẹp. Chỉ có 5 car bị che (null), không có person phụ nào. Không thiếu nhãn.
- Cần cải thiện kịch bản: Đây là frame "sạch" tốt làm mẫu; nên thêm biến thể cùng góc nhưng có mưa nặng và người cầm ô để tăng độ khó.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Chập tối, xe buýt nằm sát vỉa hè bên trái, một thân cây đứng trước đuôi xe che một phần. Người đi bộ đứng giữa thân cây và bánh sau, khó nhìn vì trùng màu nền tối. Bên phải xa có xe con màu đỏ đang chạy, đèn đường phản chiếu trên mặt đường. Gần đúng S-01, có thêm xe con ở xa.
- Nhận xét nhãn: Box bus [175,86,533,230], visibility 0.926 đúng vì thân cây che. Box person [264,200,44,123] sát dù người nằm ngay cạnh thân cây. Car#16 [774,227,129,39] (xe đỏ) box sát, visibility 1.0. 23 car và 11 person null cần lọc.
- Cần cải thiện kịch bản: Giữ frame làm ca người lẫn với nền/cây; nên thêm frame người đứng hẳn sau thân cây (visibility 0.3–0.6) để mô hình học người bị che một phần.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất gần camera, đuôi xe tràn ra ngoài mép trái ảnh, thân xe nghiêng — bánh trước không chạm đất (lơ lửng), đầu xe chồng lên vỉa hè và chậu hoa. Trông không thật. Người đi bộ giữa hai bánh, khá rõ. Mặt đường khô.
- Nhận xét nhãn: Box bus [20,25,713,316] bị cắt ở mép trái, nên đánh dấu truncated. Person [409,205,46,156] sát. Car#4 [444,295,77,5] visibility 0.012 chỉ là một vệt mỏng 5 px dưới gầm xe buýt → phải lọc (diện tích và visibility quá thấp).
- Cần cải thiện kịch bản: Spawn bus phải snap xuống mặt đường (dùng waypoint.transform, z + 0.3 m rồi để physics rơi) để tránh xe lơ lửng; giữ khoảng cách 10–12 m — frame này gần hơn mức yêu cầu.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Chập tối, xe buýt ngang đường đúng khoảng cách, người đi bộ ở phía đầu xe. Nền là tường rào và nhà trắng, có đèn đường. Mặt đường hơi ướt ở mép phải, không thấy mưa rơi. Không có xe con nhìn thấy. Đúng bố cục S-01.
- Nhận xét nhãn: Box bus [180,69,628,255] và person [560,208,44,138] sát, mask khớp viền. 8 car và 2 person null cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm xe con phía trước trong tầm nhìn và tăng mưa; frame này gần như trùng bố cục với 01 và 29, nên đổi spawn point để tránh lặp cảnh.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Chập tối, xe buýt ngang đường, đuôi xe gần vỉa hè trái; có xe con màu đen đỗ bên trái. Người đi bộ ở giữa thân xe. Mặt đường có phản chiếu ánh đèn đỏ (đèn hậu) — dấu hiệu ẩm ướt rõ hơn các ảnh khác, nhưng vẫn không có hạt mưa.
- Nhận xét nhãn: Car#12 [0,233,207,71] visibility 0.935 đúng, bị cắt mép trái → truncated. Car#7 [428,283,82,18] visibility 0.183 chỉ thấy qua khe gầm xe buýt, cao 18 px (<20) → nên lọc. Bus [265,88,554,228] và person [500,211,38,119] sát.
- Cần cải thiện kịch bản: Thêm frame mưa nặng tại cùng vị trí để tận dụng phản chiếu mặt đường; tăng wetness để vũng nước rõ.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh dưới gầm cầu/trong hầm: cột bê tông lớn bên trái, tường gạch trắng và đèn trần rất sáng bên phải. Ánh sáng giống ban ngày trong nhà, không còn cảm giác đêm mưa; sàn bóng loáng. Người đi bộ đứng trước bánh sau, ngay cạnh cột. Lệch S-01 về ánh sáng và thời tiết (trong hầm không có mưa).
- Nhận xét nhãn: Bus [190,68,606,260] và person [272,208,49,138] sát. Car#2 [240,286,38,9] visibility 0.031 là vệt dưới gầm xe → lọc. 13 car, 5 person null.
- Cần cải thiện kịch bản: Loại các spawn point nằm dưới cầu/trong hầm khỏi kịch bản đêm mưa, hoặc tách riêng thành kịch bản "hầm chui" với ánh sáng nhân tạo.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Chập tối, xe buýt ngang đường, đầu xe đâm vào góc tòa nhà trắng bên phải (thân xe xuyên vào tường) — lỗi va chạm khi spawn. Bánh trước hơi nhấc khỏi mặt đất. Người đi bộ giữa hai bánh. Mặt đường ướt nhẹ.
- Nhận xét nhãn: Bus [107,52,614,275] box gồm cả phần mũi xe đang chồng lên tường; visibility 0.988 cho thấy mô phỏng không tính phần xuyên tường là bị che — cần kiểm tra lại. Person [506,209,43,133] sát.
- Cần cải thiện kịch bản: Thêm kiểm tra va chạm (bounding box bus không giao với static mesh) trước khi ghi frame; loại frame bus xuyên tường.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Chập tối, đường cong, bánh sau xe buýt đè lên thảm cỏ bên phải (bus không nằm trên làn đường). Người đi bộ đứng trước bánh trước, áo kaki lẫn vào màu thân xe. Có cây và nhà ở nền. Không mưa rơi, đường khô.
- Nhận xét nhãn: Bus [122,67,604,255] và person [318,210,45,129] sát. Person chồng lên bánh xe nên mask phải tách rõ — mask hiện tách đúng. 1 car, 2 person null.
- Cần cải thiện kịch bản: Không spawn bus ở đoạn đường cong gắt; chọn đoạn thẳng hoặc xoay bus theo hướng làn để không đè lên cỏ.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Chập tối, xe buýt ngang đường, có một vật đen lạ (giống bánh xe hoặc mảnh xe con) lòi ra ở gầm đầu xe — có thể là xe con khác bị bus đè lên. Nền tường gạch, cây khô, cỏ. Người đi bộ ở giữa. Mặt đường hơi ẩm.
- Nhận xét nhãn: Bus [157,78,544,239] và person [479,212,38,115] sát. Vật đen ở gầm đầu xe không có nhãn; file ghi 1 car null nên nhiều khả năng đó là chiếc car bị che gần hết nhưng mask không ghi nhận phần lộ ra → cần kiểm tra lại instance mask.
- Cần cải thiện kịch bản: Đặt khoảng cách tối thiểu giữa bus và các xe spawn khác (≥ 3 m) để tránh chồng lấn; kiểm tra lại instance mask ở frame này.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt rất gần, chiếm gần hết khung hình, đuôi xe chạm mép trái. Người đi bộ đứng sát bánh sau, trước nền thân xe trắng. Nền là khu nhà nhiều tầng. Không mưa thấy được.
- Nhận xét nhãn: Bus [46,32,680,302] gần chạm mép trái → nên đánh dấu truncated. Person [242,204,52,146] sát. 21 car và 13 person null — rất nhiều đối tượng không nhìn thấy nhưng vẫn ghi vào file, cần lọc.
- Cần cải thiện kịch bản: Khoảng cách bus ở frame này < 10 m; khóa khoảng cách 10–12 m như kịch bản hoặc ghi rõ đây là biến thể "rất gần".

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Chập tối, đèn đường, xe buýt sát tường đá bên phải; trên tường có một đốm sáng tròn rất chói (đèn pha hoặc nguồn sáng lỗi) — trông không thật. Người đi bộ ở giữa thân xe, có vệt nước dưới chân. Bên trái phía xa có xe con nhỏ.
- Nhận xét nhãn: Car#17 [222,235,23,29] visibility 0.265 nhỏ và bị che nhiều, sát ngưỡng 20 px → có thể giữ làm ca khó nhưng nên đánh dấu occluded. Car#2 [256,284,80,6] visibility 0.028 là vệt dưới gầm → lọc. Bus và person [513,221,36,113] sát.
- Cần cải thiện kịch bản: Kiểm tra nguồn sáng gây đốm chói trên tường (đèn xe bị kẹt trong tường?) và tắt nếu là lỗi.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Chập tối, xe buýt hơi nghiêng (đầu xe cao hơn đuôi), có cột đèn bên trái. Bên phải có xe con màu đỏ đang chạy, đèn pha bật. Người đi bộ đi ra từ giữa thân xe. Mặt đường khô.
- Nhận xét nhãn: Car#14 [779,227,181,59] visibility 0.968 sát, chạm mép phải → truncated. Bus [130,66,615,263] và person [354,208,48,140] sát. 20 car, 10 person null.
- Cần cải thiện kịch bản: Xe đỏ bên phải là chi tiết tốt (giao thông thật); nên có thêm vài frame xe con cắt ngang trước camera để tăng mật độ.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Chập tối, xe buýt nằm sát bức tường đá bên phải, đầu xe gần như chạm tường. Người đi bộ đứng ngay mũi xe, nửa người chồng lên tường. Mặt đường có vũng phản chiếu ánh đèn — dấu hiệu mưa rõ nhất lô, nhưng vẫn không có hạt mưa.
- Nhận xét nhãn: Bus [175,86,564,230] và person [650,211,38,122] sát, mask tách được người khỏi tường. File có 30 car và 11 person null — số đối tượng ẩn lớn nhất, không có xe nào thấy được dù max 40 xe.
- Cần cải thiện kịch bản: Mật độ xe trên bản đồ không xuất hiện trong khung hình; nên spawn xe trong bán kính 50 m quanh ego thay vì rải ngẫu nhiên toàn bản đồ.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Chập tối, xe buýt đuôi trên vỉa hè trái, đầu chạm lề phải. Có thêm người thứ hai là phụ nữ áo xanh đứng trên vỉa hè bên phải cạnh ghế đá — frame duy nhất có người đi bộ khác ngoại hình. Người chính đứng trước bánh trước.
- Nhận xét nhãn: Person#7 [759,187,53,187] visibility 1.0 đúng, box sát. Person#3 [604,207,48,145] sát. Bus [142,61,629,271] đúng. Không thiếu nhãn.
- Cần cải thiện kịch bản: Tăng số người đi bộ có ngoại hình khác nhau quanh bus (đa dạng blueprint walker); frame này cho thấy làm được.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Chập tối, xe buýt nghiêng, đầu xe hạ thấp; người đi bộ ở đuôi xe phía trái, ra khỏi bóng xe. Nền tường gạch và nhà xưởng. Mặt đường xám, không có mưa.
- Nhận xét nhãn: Bus [139,39,656,298] gồm cả phần thân sau bị nghiêng, sát. Person [278,206,53,148] sát. Chỉ 1 car null.
- Cần cải thiện kịch bản: Ca người xuất hiện ở đuôi bus khá tốt; nên có chuỗi frame người đang ló ra từ đuôi xe (visibility 0.3→1.0).

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Chập tối, xe buýt ngang đường, nền có cây xanh và hàng rào gỗ bên phải, mũi tên quay đầu trên mặt đường. Người đi bộ giữa thân xe. Mặt đường có vết loang ướt nhẹ.
- Nhận xét nhãn: Bus [102,46,726,292] và person [530,205,52,163] sát. 14 car và 12 person null. Không thiếu nhãn.
- Cần cải thiện kịch bản: Frame chuẩn; nên thêm người đi bộ thứ hai đi cùng chiều để có ca hai người gần nhau.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Chập tối tại ngã tư có đèn tín hiệu đỏ, nhà gạch phía sau. Xe buýt ngang qua giao lộ, người đi bộ trước bánh sau. Mặt đường có vũng nước phản chiếu — gần với "đêm mưa" nhất nhưng không có mưa rơi.
- Nhận xét nhãn: Bus [215,80,582,237] sát. Person [501,210,27,126] hẹp (27 px) nhưng đúng dáng người nghiêng; box sát. 4 car null.
- Cần cải thiện kịch bản: Ngã tư có đèn đỏ là bối cảnh tốt; nên đặt thêm xe con đang dừng đèn đỏ ở làn bên để tăng mật độ.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới gầm đường trên cao, xe buýt ngang đường, đầu xe xuyên vào cột bê tông bên phải. Người đi bộ đứng ngay mũi xe. Ánh sáng nhân tạo từ gầm cầu, trông như ban ngày u ám chứ không phải đêm mưa.
- Nhận xét nhãn: Bus [150,63,594,258] sát; mũi xe chồng lên cột nhưng visibility 0.986 không phản ánh việc bị che → kiểm tra. Person [583,209,41,128] sát.
- Cần cải thiện kịch bản: Loại spawn point dưới gầm cầu khỏi S-01; thêm kiểm tra va chạm bus với cột.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Chập tối, xe buýt rất gần, chiếm gần hết chiều ngang; bên trái có xe con đen đỗ bị bus che một phần. Người đi bộ ở đuôi xe bên trái, mặc áo kaki. Mặt đường có vết sáng phản chiếu.
- Nhận xét nhãn: Car#4 [49,234,129,77] visibility 0.58 đúng, nên đánh dấu occluded. Car#2 [307,294,6,2] visibility 0.001 là vài pixel dưới gầm → lọc chắc chắn. Bus [161,60,687,271] và person [255,206,54,154] sát.
- Cần cải thiện kịch bản: Giữ frame làm ca xe con bị bus che một nửa; thêm frame cùng bố cục với mưa nặng.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm/gầm cầu, một khối bê tông nghiêng che đuôi xe buýt bên trái, đèn huỳnh quang trên trần và tường trắng bên phải. Người đi bộ ở mũi xe. Ánh sáng trong nhà, không có mưa — lệch kịch bản.
- Nhận xét nhãn: Bus [230,74,552,249] visibility 0.862 đúng do khối bê tông che đuôi. Person [574,208,44,137] sát. 14 car, 5 person null.
- Cần cải thiện kịch bản: Như ảnh 08 và 20: tách các frame trong hầm ra khỏi lô đêm mưa.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Ảnh sáng nhất lô — dưới mái che lớn, ánh sáng vàng như ban ngày, mặt đường bóng như vừa lau. Xe buýt ngang đường, đầu xe đè lên vỉa hè, bánh trước kẹt vào bậc thềm. Người đi bộ giữa hai bánh. Không đúng "chập tối, mưa".
- Nhận xét nhãn: Bus [159,51,683,282] và person [485,206,49,153] sát, mask tốt. Chỉ 1 car null.
- Cần cải thiện kịch bản: Spawn point có mái che làm mất mưa và đổi ánh sáng — loại khỏi kịch bản; kiểm tra bánh xe chạm mặt đường.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Trong bãi đỗ/hầm nhiều cột, rất tối. Một cột vuông lớn đứng giữa che phần giữa xe buýt. Người đi bộ đứng sát mặt cột, gần như hòa vào bóng tối — mắt thường rất khó thấy. Đèn trần chiếu sáng phía sau. Không có mưa.
- Nhận xét nhãn: Bus [109,59,628,274] visibility 0.66 đúng (cột che giữa thân); box một khối bao cả hai phần nhìn thấy là đúng quy ước. Person [304,207,53,150] visibility 1.0: người đứng trước cột nên không bị che, nhưng độ tương phản cực thấp — nên giữ làm ca khó và gắn cờ "low light".
- Cần cải thiện kịch bản: Đây là ca khó có giá trị (người tối trên nền tối); nhưng nên tái hiện ngoài trời dưới mưa thay vì trong hầm.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Ảnh tối nhất ngoài trời: vạch qua đường cho người đi bộ, xe buýt ngang đường phía sau vạch, người đi bộ trong bóng tối giữa thân xe. Sau đầu xe có xe con trắng đang bật đèn. Bầu trời u ám, mặt đường khô.
- Nhận xét nhãn: Car#6 [664,235,57,36] visibility 0.457 nhỏ và bị bus che một nửa → giữ, đánh dấu occluded. Car#2 [294,283,3,3] visibility 0.002 → lọc. Person [538,211,33,117] sát dù rất tối.
- Cần cải thiện kịch bản: Bối cảnh vạch qua đường rất sát kịch bản; nên dùng nhiều hơn và thêm mưa để có phản chiếu đèn trên vạch.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới đường trên cao, xe buýt hơi nghiêng, đầu xe chạm lề phải; mặt đường sáng loang lổ, ánh sáng giống ban ngày u ám. Xa bên trái có một xe con rất nhỏ. Người đi bộ ở giữa thân xe.
- Nhận xét nhãn: Car#4 [113,230,9,4] visibility 1.0 nhưng chỉ 9×4 px — dưới ngưỡng 20 px → lọc. Bus [211,52,654,279] và person [482,209,48,146] sát.
- Cần cải thiện kịch bản: Lại là spawn dưới gầm cầu; tăng độ tối (sun altitude −15° thay vì −8°) để đúng "đêm".

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Rất tối, một bức tường lớn bên trái che đuôi xe buýt; xe buýt nhô ra từ sau tường. Người đi bộ đứng sát mép tường, được một đèn chiếu dưới đất rọi sáng chân. Đây là ca gần nhất với "người khuất sau vật cản" của S-01.
- Nhận xét nhãn: Bus [342,78,492,243] visibility 0.797 đúng do tường che đuôi. Person [383,209,29,131] sát, hẹp vì người quay ngang. 6 car, 6 person null.
- Cần cải thiện kịch bản: Ca rất tốt — nên sinh chuỗi frame người bước ra từ sau tường/bus với visibility tăng dần.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Chập tối, xe buýt ngang đường, nền nhà nhiều tầng có ban công. Người đi bộ chính ở mũi xe; có thêm một người đàn ông đứng trên vỉa hè xa bên phải. Mặt đường khô, sáng đều.
- Nhận xét nhãn: Person#29 [904,207,40,92] visibility 0.999 đúng, box sát, gần mép phải. Person#3 [665,206,53,152] sát. Bus [97,61,670,274] đúng. 22 car và 13 person null.
- Cần cải thiện kịch bản: Người phụ trên vỉa hè làm cảnh thật hơn; nên thêm 2–3 người như vậy mỗi frame.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Chập tối, ngã tư có đèn tín hiệu xa bên trái, cột đèn đường đứng trước mũi xe buýt bên phải. Người đi bộ đang bước qua trước bánh sau, có bóng đổ trên đường. Mặt đường ướt nhẹ.
- Nhận xét nhãn: Bus [227,75,598,245] visibility 0.982 — cột đèn che một dải mảnh ở mũi xe, hợp lý. Person [404,209,40,131] sát. 8 car, 2 person null.
- Cần cải thiện kịch bản: Bố cục gần trùng ảnh 01 và 06; đổi góc camera (yaw ±15°) để bus không luôn nằm vuông góc với hướng nhìn.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Chập tối, xe buýt sát tường đá bên phải; trên tường lại có đốm sáng tròn rất chói như ảnh 13. Người đi bộ ở mũi xe, cột đèn bên trái. Mặt đường khô.
- Nhận xét nhãn: Car#2 [295,278,81,11] visibility 0.094 là vệt mảnh dưới gầm bus (cao 11 px) → lọc. Bus [275,89,539,226] và person [599,211,38,117] sát. 25 car, 9 person null.
- Cần cải thiện kịch bản: Đốm sáng trên tường lặp lại ở 2 frame cùng khu vực → kiểm tra nguồn sáng lỗi; giảm số frame lấy ở cùng spawn point.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất: (1) **Không thấy mưa**: cả 30 ảnh không có vệt mưa rơi, chỉ một số ảnh (07, 15, 19) có mặt đường ẩm phản chiếu; 6 ảnh còn nằm trong hầm/gầm cầu/dưới mái che (08, 20, 22, 23, 24, 26) nên ánh sáng nhân tạo, không còn "đêm mưa". (2) **Đặt xe buýt lỗi vật lý**: bus lơ lửng hoặc nghiêng (05, 14, 17, 26), đè lên vỉa hè/cỏ (02, 04, 10, 16, 23), xuyên tường/cột (09, 15, 20), có vật lạ dưới gầm (11). (3) **Đa dạng thấp và nhãn ẩn thừa**: người đi bộ chính luôn là cùng một nhân vật áo kaki, bus luôn cùng mẫu và luôn vuông góc với camera; mật độ 40 xe/20 người gần như không hiện lên ảnh — mỗi file có hàng chục instance bbox null, cộng thêm các vệt car visibility < 0.1 dưới gầm bus (05, 07, 08, 13, 21, 25, 30) cần lọc trước khi huấn luyện.
- Tình huống còn thiếu: Người **đang ló ra** từ sau xe buýt (visibility 0.2–0.7) — đúng tình huống nguy hiểm nhất của S-01 nhưng lô này người chính luôn thấy 100%; trẻ em; người cầm ô/áo mưa; xe máy (bối cảnh Việt Nam); xe con đi ngang trước camera; nhiều người đi bộ cùng lúc (chỉ ảnh 16 và 28 có người thứ hai); mưa nặng có vệt mưa và hơi nước trên kính; góc nhìn bus chéo hoặc bus đang chạy.
- Đề xuất kịch bản cho lần chạy sau: precipitation 85, precipitation_deposits 60, wetness 80, fog 20; sun altitude −15° (đêm hẳn); chỉ chọn spawn point ngoài trời trên đoạn thẳng có lane_type Driving, loại hầm/gầm cầu; snap bus xuống mặt đường và kiểm tra va chạm với static mesh trước khi ghi frame; yaw bus ngẫu nhiên 60–120° so với camera; spawn 10–15 xe và 8–10 người trong bán kính 50 m quanh ego; random blueprint walker (có trẻ em) cho người chính; ghi chuỗi frame người đi từ sau bus ra (visibility 0→1); khi xuất nhãn tự lọc bbox null, visibility < 0.1 và cạnh < 20 px.
