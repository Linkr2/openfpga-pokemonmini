# Writes the worst setup paths of every clock to output_files/worst_paths.rpt
project_open ap_core
create_timing_netlist
read_sdc
update_timing_netlist
report_timing -setup -npaths 40 -detail summary -file output_files/worst_paths.rpt
project_close
