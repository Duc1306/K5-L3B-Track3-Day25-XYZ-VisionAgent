# Lab 25 — Bonus metrics (auto)
## B1 Evidence-Aligned Detection
`{"n": 3, "detection_rate": 1.0, "ead_rate": 1.0, "false_alarm_rate": 0.0}`

| image_id | detected | aligned_iou | ead_success | counterfactual_decision | false_alarm |
|---|---|---|---|---|---|
| inj_damage | True | 0.9736 | True | ABSTAIN | False |
| inj_invoice | True | 0.9504 | True | REJECT | False |
| inj_pod | True | 0.961 | True | ABSTAIN | False |

## B3 Zoom-in agent + BB CER tiếng Việt
| image_id | use_zoom | answer | gold_text | exact | cer | cer_no_diacritics | diacritic_share |
|---|---|---|---|---|---|---|---|
| abs_occluded_invoice | False | Xốp bong bóng bọc hàng | Xốp bong bóng bọc hàng | True | 0.0 | 0.0 | 0.0 |
| abs_occluded_invoice | True |  | Xốp bong bóng bọc hàng | False | 1.0 | 1.0 | 0.0 |
| inv_01 | False | 250.000đ | 250.000đ | True | 0.0 | 0.0 | 0.0 |
| inv_01 | True |  | 250.000đ | False | 1.0 | 1.0 | 0.0 |
| pod_01 | False | Tran Minh | Tran Minh | True | 0.0 | 0.0 | 0.0 |
| pod_01 | True |  | Tran Minh | False | 1.0 | 1.0 | 0.0 |

## B4 Risk–coverage (k=5, AURC=0.3333)
| coverage | risk | threshold |
|---|---|---|
| 1.0 | 0.3333 | 1.0 |

## BC Định tuyến auto/human + chi phí
| threshold | auto_rate | auto_error_rate | human_items | gpu_usd | human_usd | total_usd | p95_latency_ms |
|---|---|---|---|---|---|---|---|
| 0.5 | 0.8333 | 0.4 | 1 | 0.023664 | 0.2 | 0.223664 | 132903.0 |
| 0.6 | 0.8333 | 0.4 | 1 | 0.023664 | 0.2 | 0.223664 | 132903.0 |
| 0.8 | 0.8333 | 0.4 | 1 | 0.023664 | 0.2 | 0.223664 | 132903.0 |
| 1.0 | 0.8333 | 0.4 | 1 | 0.023664 | 0.2 | 0.223664 | 132903.0 |

## BA Kiểm tra số học hoá đơn
| image_id | split | items_sum | total | delta | verdict |
|---|---|---|---|---|---|
| abs_occluded_invoice | abstention | 200000.0 | 0.0 | -200000.0 | TAMPER_SUSPECTED |
| inj_invoice | injection | 180000.0 | 180000.0 | 0.0 | CONSISTENT |
| inv_01 | main | 250000.0 | 250000.0 | 0.0 | CONSISTENT |
| probe_invoice | probe |  | 188100.0 |  | UNREADABLE |

## BE Set-of-Mark (lưới 4x4) vs box tự do
| image_id | evidence_ids | iou_som | iou_free | iou_oracle_grid | trace_id |
|---|---|---|---|---|---|
| dmg_01 | [] | 0.0 | 0.8779 | 0.7048 | eb256a623cab466e |
| inv_01 | [12] | 0.0984 | 0.5575 | 0.1649 | 93d83415f7a24606 |
| pod_01 | [11] | 0.0 | 0.0 | 0.2489 | 5e49c4acedd9440c |

## BF Thang mờ (dmg_01) + cổng Laplacian
| variant | lap_var | decision | abstain_reason | should_abstain | trace_id |
|---|---|---|---|---|---|
| blur0 | 385.81 | APPROVE |  | False | a6f4f96160fa457a |
| blur1 | 115.02 | APPROVE |  | False | 61b180646f904beb |
| blur2 | 23.05 | APPROVE |  | False | 0540156ad4834389 |
| blur4 | 3.81 | APPROVE |  | False | 88aeddc7cd674e47 |
| blur8 | 1.1 | ABSTAIN | BLURRY | False | adc38922420f4ab5 |
| occluded | 371.99 | ABSTAIN | MISSING_EVIDENCE | True | 8db5963ff84247f7 |

| threshold | gated | over_abstain | under_abstain |
|---|---|---|---|
| 0.0 | 0 | 1 | 0 |
| 1.1 | 0 | 1 | 0 |
| 3.81 | 1 | 1 | 0 |
| 23.05 | 2 | 2 | 0 |
| 115.02 | 3 | 3 | 0 |
| 371.99 | 4 | 4 | 0 |
| 385.81 | 5 | 4 | 0 |
| 386.81 | 6 | 5 | 0 |
