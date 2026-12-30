from reconstruction import compare


def test_more_views_reduce_error_for_the_fixed_phantom() -> None:
    results = list(compare([8, 100]))
    assert results[1].error < results[0].error
    assert results[1].sinogram.shape[1] == 100
