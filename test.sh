# ==========================================
# Branch 1 Testing Script
# NOTE: Update --pretrained_weight to the actual checkpoint file
# saved in ./result_branch1/checkpoints/ after training.
# ==========================================
python test.py \
    --data_path "./data/vessel/" \
    --pretrained_weight "./result_branch1/checkpoints/best.pth" \
    --device "cuda:0" \
    --output_dir "./data/vessel/test/pred_masks"
