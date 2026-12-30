"""Vary only the angular sampling of a parallel-beam reconstruction."""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray
from skimage.data import shepp_logan_phantom
from skimage.transform import iradon, radon


@dataclass(frozen=True)
class Reconstruction:
    views: int
    sinogram: NDArray[np.float64]
    image: NDArray[np.float64]
    error: float


def compare(counts: Iterable[int]) -> Iterator[Reconstruction]:
    phantom = shepp_logan_phantom().astype(np.float64)  # type: ignore[no-untyped-call]
    for views in counts:
        # A further half turn would give the same rays in reverse order.
        angles = np.linspace(0, 180, views, endpoint=False)
        projections = radon(phantom, theta=angles, circle=True)  # type: ignore[no-untyped-call]
        image = iradon(  # type: ignore[no-untyped-call]
            projections, theta=angles, filter_name="ramp", circle=True
        )
        rmse = float(np.sqrt(np.mean((phantom - image) ** 2)))
        yield Reconstruction(views, projections, image, rmse)


if __name__ == "__main__":
    for result in compare([8, 32, 100, 400]):
        print(f"{result.views:3d} projections   RMSE {result.error:.5f}")
