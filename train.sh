# ==========================================
# Step 1: Train Branch 1 (Pure VM-UNet)
# Run this first. Trained weights saved in ./result_branch1/checkpoints/
# ==========================================
python train_branch1.py \
    --batch_size 4 \
    --gpu_id "0" \
    --epochs 200 \
    --work_dir "./result_branch1/" \
    --data_path "./data/vessel/"

# ==========================================
# Step 2: Train Branch 2 (SAM-VMNet)
# NOTE: Update --branch1_model_path to the actual best checkpoint
# filename saved after Branch 1 training above.
# e.g. ./result_branch1/checkpoints/best-epochXXX-lossX.XXXX.pth
# ==========================================
python train_branch2.py \
    --batch_size 4 \
    --gpu_id "0" \
    --epochs 200 \
    --work_dir "./result_branch2/" \
    --data_path "./data/vessel/" \
    --medsam_path "./pre_trained_weights/medsam_vit_b.pth" \
    --branch1_model_path "./result_branch1/checkpoints/best.pth"
