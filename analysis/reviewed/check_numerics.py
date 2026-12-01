"""Scientific controls for the reviewed run. Execute from the repository root."""
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import numpy as np

from inputs import check_inputs, index, load
from models import close, clr, fit_coefficients, normalized_nnls, simplex_fit, tv
from run import predictions


class Controls(unittest.TestCase):
    def test_invalid_inputs(self):
        for x in [[0, 0], [1, -0.1], [float("nan"), 1], [float("inf"), 1]]:
            with self.assertRaises(ValueError):
                close(x)
        with self.assertRaises(ValueError):
            index([{"id": "a"}, {"id":"a"}], ["id"])
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            d = root/"analysis/reviewed"
            d.mkdir(parents=True)
            (d/"inputs.sha256").write_text("0"*64+"  sample.csv\n")
            with self.assertRaises(FileNotFoundError):
                check_inputs(root)
            (root/"sample.csv").write_text("altered")
            with self.assertRaises(ValueError):
                check_inputs(root)

    def test_geometry(self):
        end = close([[6, 1, 2, 1], [1, 6, 2, 1], [1, 1, 6, 2]])
        for w in [[1,0,0], [0,.3,.7], [.2,.3,.5]]:
            np.testing.assert_allclose(simplex_fit(w@end,end),w,atol=1e-8)
        y = close([0,0,1,9])
        self.assertLessEqual(tv(y,simplex_fit(y,end)@end),tv(y,normalized_nnls(y,end)@end)+1e-8)
        replaced = close(np.exp(clr([0,.75,.25],.0005)))
        np.testing.assert_allclose(replaced,[.0005,.75*.9995,.25*.9995],atol=1e-14)

    def test_holdout(self):
        names = ["Red Deer1","Red Deer2","Elk","Carrot","Salmon Oil","Walnut"]
        rng = np.random.default_rng(7)
        end = rng.dirichlet(np.ones(9),3)
        w = rng.dirichlet(np.ones(3),len(names))
        x = w@end
        def fit(responses, weights, labels):
            return predictions(responses,weights,end,labels)[1]
        orig = fit(x,w,names)
        changed = x.copy()
        changed[:2] = close(np.arange(1,10))
        altered = fit(changed,w,names)
        for k in ["M1_heldout","group_mean"]:
            np.testing.assert_allclose(orig[k][:2],altered[k][:2],atol=1e-8)
        perm = np.arange(len(names))[::-1]
        reverse = fit(x[perm],w[perm],np.array(names)[perm])
        for k in orig:
            np.testing.assert_allclose(orig[k],reverse[k][perm],atol=2e-7)
        with patch("models.minimize") as opt:
            opt.return_value.success = False
            with self.assertRaises(RuntimeError):
                fit_coefficients(x,w,end)

    def test_source_anchor(self):
        treatments, profiles, foods, raw, measured, refs, _ = load(Path("."))
        self.assertEqual((len(treatments),len(profiles),len(foods)),(75,73,39))
        # BON21-001 versus -009, displayed S1A A–I rows 5 and 9.
        a = [4,11,22,51,131,178,301,164,139]
        b = [7,17,39,52,207,277,195,128,79]
        expected = sum(abs(Fraction(u,sum(a))-Fraction(v,sum(b))) for u,v in zip(a,b))/2
        actual = tv(close(profiles["laboratory_treatment","BON21-001"]),
                    close(profiles["laboratory_treatment","BON21-009"]))
        self.assertAlmostEqual(float(expected),actual,places=12)
        self.assertEqual(len(refs),3)
        # S3 Red Deer1 and S1B first animal row, independent printed entries.
        pos = next(i for i,r in enumerate(foods) if r["precursor_feedstock"]=="Red Deer1")
        np.testing.assert_array_equal(raw[pos],[92.3,6.5,1.2])
        np.testing.assert_array_equal(measured[pos],[1.4,3.7,5.2,9.3,27.8,31.4,12.1,9.3,0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
