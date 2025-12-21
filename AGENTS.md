# instructions to use when starting a training run

## when told you are training drum samples

1. by default use data_first_slice as we want the training to happen with only the first slice of each audio file
2. always use a wavegan_latent_dim of 100 so we train a latent space of 100 dimensions
3. do not set slice_randomize_offset so we always use the first slice of audio data for training
4. always make sure training runs save checkpoints every 5000 steps 
5. always ensure training runs are using the GPU
