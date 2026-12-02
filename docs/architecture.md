# Architecture and interfaces

## Data flow
Clinical observations -> sensitivity field -> gaze-centered sensory model -> observation -> behavioral policy -> gaze/action -> world state -> next observation.

The clinical encoder accepts measured perimetry first. Imaging-based prediction is a separate optional adapter. Store threshold sensitivity and total deviation as different quantities, with units, test pattern, eye laterality and coordinate conventions. Missing locations remain missing. Never extrapolate a 24-2 field to the entire visual field without explicit uncertainty.

## Module contracts
| Module | Input | Output |
|---|---|---|
| Clinical encoder | perimetry or OCT with metadata | sensitivity samples, uncertainty |
| Perception | RGB observation, gaze, calibrated field, display geometry | sensory observation or detection distribution |
| World | scene ID, pose, action, seed | RGB and evaluation-only metadata |
| Behavior | sensory observations, task instruction, history | gaze/action distribution |
| Evaluation | predictions and paired observations | participant-level metrics |

Use angular coordinates (degrees), x positive rightward and y positive upward in visual-field space. Explicitly transform laterality and image coordinates. Track monocular versus binocular conditions. Use display calibration and gaze timestamp alignment. Prevent privileged environment information from entering the policy.

## Implementation stages
1. Replay recorded human stimuli and gaze; measured field only.
2. Fit stochastic detection and gaze models; compare fixed and gaze-dependent baselines.
3. Add structure-to-function encoder with uncertainty propagation.
4. Integrate interactive Habitat-Sim environments.
5. Evaluate learned adaptation and later prospective validation.

Rendering must distinguish illustrative visualization from calibrated sensory prediction. A generative model cannot create physiological ground truth. Log seeds, data versions, splits, model weights, hardware and latency.
