"""EchoNet-Dynamic video dataset loader (Phase-II).

Returns clips of shape (3, T, 112, 112), the EF label and, where available, LV masks at ED/ES.
"""


class EchoDataset:
    def __init__(self, root, split="train", frames=32, stride=2):
        # TODO: read FileList.csv and VolumeTracings.csv, load videos with OpenCV
        raise NotImplementedError
