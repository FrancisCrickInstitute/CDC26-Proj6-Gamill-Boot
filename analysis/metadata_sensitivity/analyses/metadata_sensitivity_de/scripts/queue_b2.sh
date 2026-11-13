cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_de
EX=ref/exclude_gse327289_tauopathy_batch_controls.txt
submit_if_free () {  # name, then submit args
  local name=$1; shift
  if squeue -u ext-joshim -h -o "%j" | grep -qx "b2_$name"; then return; fi
  if sacct -X -n -S 2026-11-13T14:00 -o JobName%30,State | grep -E "b2_$name +(COMPLETED|RUNNING|PENDING)" -q; then return; fi
  local n=$(squeue -u ext-joshim -h -o "%j" | grep -c "^b2_")
  if [ $n -lt 4 ]; then bash scripts/submit.sh "$name" "$@"; echo "submitted $name"; fi
}
submit_if_free de_all3B 16 96G 02:00:00 -- scripts/04_de_sensitivity.R --pool all --out results/all3_B --exclude $EX --ndraw 100 --nperm 100 --classes microglial_cell,endothelial_cell,pericyte,fibroblast,T_cell,smooth_muscle_cell
submit_if_free sn_exc3 16 64G 01:00:00 -- scripts/06_study_null.R --pool exc --out results/exc3_studynull --exclude $EX --ndraw 100
submit_if_free sn_all3 16 96G 01:30:00 -- scripts/06_study_null.R --pool all --out results/all3_studynull --exclude $EX --ndraw 100
squeue -u ext-joshim -o "%.10i %.22j %.8T %.10M" | grep b2_
