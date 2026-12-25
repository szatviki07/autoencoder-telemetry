# autoencoder-telemetry
Autoencoder-based compression of computer system telemetry data.

-> decided to not use it
dataset:
https://huggingface.co/datasets/subsetchen/RevealTelemetryDatasetforMLInfraProfilingAnomalyDetection

new dataset:
https://github.com/NetManAIOps/OmniAnomaly?

SMD (Server Machine Dataset): https://github.com/NetManAIOps/OmniAnomaly/tree/master/ServerMachineDataset

venv inditas:
.venv\Scripts\activate

repo clone utan:
pip install -r requirements.txt


# data values in order
cpu_r,load_1,load_5,load_15,mem_shmem,mem_u,mem_u_e,total_mem,disk_q,disk_r,disk_rb,disk_svc,disk_u,disk_w,disk_wa,disk_wb,si,so,eth1_fi,eth1_fo,eth1_pi,eth1_po,tcp_tw,tcp_use,active_opens,curr_estab,in_errs,in_segs,listen_overflows,out_rsts,out_segs,passive_opens,retransegs,tcp_timeouts,udp_in_dg,udp_out_dg,udp_rcv_buf_errs,udp_snd_buf_errs

Each row is sampled in the same time interval.