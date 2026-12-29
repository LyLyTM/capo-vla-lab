# capo-vla-lab

Phân tích census (exact `Fraction`, thư viện chuẩn thuần) các con số trong
abstract *CAPO: Real-World Reinforcement Learning for VLA via Corrective
Adjoint Policy Optimization* (arXiv:2612.44465, Guojin Zhong, Weiyao Zhang,
Xingyao Lin, Tianyi Lu, Shengqi Xu, Ziyi Ye, Zuxuan Wu, Yu-Gang Jiang, nộp
28/12/2026). Lab **không tái lập** hệ gốc (Corrective Value Learning +
Adjoint-based Policy Optimization cho VLA); nó kiểm chứng những gì hai con số
công bố tự nó chứng minh được. Abstract chỉ nêu: **6 task manipulation thật,
mean autonomous success cao nhất 93,3%, intervention rate thấp nhất** trong
các phương pháp được đánh giá. Abstract không nêu số trial/task, điểm từng
task, số của baseline, giá trị intervention rate, hay số phương pháp so sánh.

## Phát hiện chính

- **Trung bình 93,3% trên 6 task vẫn giấu được một task yếu**: tổng 6 task
  nằm trong [559,5; 560,1) điểm, nên task tệ nhất chỉ bị chặn dưới ở
  **59,5%** (khi 5 task còn lại đều 100%). Ngược lại, các chặn đếm khá chặt:
  tối đa 4 task dưới 90% (ít nhất 2 task ≥90%), tối đa 2 task dưới 80%,
  tối đa 1 task dưới 70%.
- **Pháp y mẫu số**: 93,3% khớp mẫu số nguyên nhỏ nhất **14/15** — đúng dạng
  của 15 trial/task hoặc bội của nó. Odds thành công 933/67 ≈ 13,93.
- **Không có mẫu số thì không có độ chắc**: nếu mỗi task 10 trial (n=60,
  56 thành công), Wilson 95% là [84,1; 97,4]%; 30 trial/task (n=180) cho
  [88,7; 96,1]%. Muốn chứng nhận tỉ lệ thật >90% ở tỉ lệ quan sát 14/15 cần
  **n≥306 trial tổng (51/task)** — vượt xa quy mô trial robot thật thường
  thấy, nên "93,3%" nên đọc là điểm ước lượng, không phải sàn đã chứng nhận.
- **Trung bình theo task ≠ tỉ lệ gộp**: 5 task 100% × 10 trial + 1 task
  59,8% × 500 trial cho trung bình theo task đúng 93,3% nhưng tỉ lệ gộp chỉ
  349/550 ≈ **63,45%**. Abstract không nói trial có đều nhau không, nên hai
  cách đọc này chưa phân biệt được.
- **"Cao nhất + thấp nhất" là tuyên bố Pareto, không kèm biên**: đứng đầu cả
  success lẫn intervention là mạnh về thứ hạng, nhưng không có số baseline
  thì không biết thắng bao nhiêu — 0,1 điểm hay 30 điểm đều khớp abstract.
  Đồ chơi: nếu xếp hạng hai tiêu chí ngẫu nhiên độc lập giữa m phương pháp,
  xác suất một phương pháp đứng đầu cả hai là 1/m² (m=4 → 6,25%) — thứ hạng
  kép có ý nghĩa, nhưng biên thắng mới quyết định giá trị thực tế.
- **Intervention rate thấp nhất mà không có giá trị** thì chi phí người
  không định lượng được: mỗi điểm phần trăm intervention = 1 lần người can
  thiệp trên 100 episode. Đồng thời mỗi correction của người cho CVL đúng
  một cặp so sánh (chosen, rejected) cộng một nhãn kết quả — ngân sách học
  của CAPO tỉ lệ trực tiếp với số lần người phải ra tay, nên hai con số
  success/intervention cần được đọc cùng nhau, và abstract mới cho một.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 14 test
python3 benchmarks/bench.py                # 7 bảng census
```

## English summary

Census analysis (exact fractions, stdlib only) of the CAPO abstract
(arXiv:2612.44465): six real-world manipulation tasks, best mean autonomous
success 93.3%, lowest intervention rate. The mean still allows a worst task
at 59.5%, though at most 4/2/1 tasks can sit below 90/80/70%. 93.3% matches
14/15; certifying a true rate above 90% at that observed ratio needs at
least 306 total trials. Task-mean and pooled rate can diverge sharply
(93.3% vs 63.45% in a constructed unequal-trial example), and the
best-on-both ranking comes with no margin over baselines in the abstract.
