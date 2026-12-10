"""Cross-mission tests import the ACTUAL repository sources, never compatibility shims."""
import hashlib
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"prototype"))
sys.path.insert(0,str(ROOT/"validation"))

import bto003
import bto005
import validate_bto002
from bto006 import fit_hierarchical


def git_blob(path):
    raw=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()


class ExactUpstreamIntegration(unittest.TestCase):
    def test_pinned_original_source_blobs(self):
        # This pins exactly the upstream implementations reviewed in BTO-006.
        # Any changed dependency requires an explicit reviewed revision.
        self.assertEqual(git_blob(Path(bto003.__file__)),
                         "ab25c2fdd4097b6f72ae16b1b492173ac1eaf4e6")
        self.assertEqual(git_blob(Path(bto005.__file__)),
                         "3ba700257d59dd82aecef4e223dcc9ef61b537d1")
        self.assertEqual(git_blob(Path(validate_bto002.__file__)),
                         "ab3a0c38b5009a0151fcf8972897bdc11bb20c55")

    def test_actual_bto002_validator_and_adapter(self):
        adapted=bto003.load_validated_bto002()
        self.assertEqual(adapted["unit"],"vessel")
        self.assertIn("omissions",adapted)
        self.assertIn("rows",adapted)

    def test_actual_bto003_sampling_and_gp(self):
        domain=bto003.Domain(("x0","x1"),(0.,0.),(1.,1.))
        X=bto003.candidates(domain,"sobol",8,seed=21)
        y=1-.4*(X[:,0]-.3)**2-(X[:,1]-.7)**2
        gp,diag=bto003.fit_gp(domain,X,y,noise_var=.0025)
        self.assertEqual(diag["n_independent_units"],8)
        self.assertEqual(len(gp.predict(domain.normalize(X[:3]))),3)

    def test_actual_bto005_hierarchical_adaptation(self):
        domain,records=bto005.synthetic_records(33,batch_effect=.6)
        curated=bto005.curate(domain,records)
        self.assertEqual(curated["independent_units"],24)
        raw=[]
        for i,m in enumerate(curated["meta"]):
            raw.append({"unit_id":m["unit_id"],
                        "assignment_id":"bto005-"+m["unit_id"],
                        "treatment_id":m["treatment_id"],"batch_id":m["batch_id"],
                        "donor_id":m["donor_id"],"factors":curated["X"][i].tolist(),
                        "endpoint_status":"observed","y":float(curated["y"][i])})
        model=fit_hierarchical(raw)
        self.assertEqual(model.n_vessels,24)
        self.assertTrue(all(v>0 for v in model.variance))

    def test_original_batch_misspecification_remains_visible(self):
        domain, records=bto005.synthetic_records(33,batch_effect=.6)
        curated=bto005.curate(domain,records)
        report=bto005.calibration(domain,curated,grouping="batch_id",seed=11,splits=8)
        self.assertGreater(report["successful_folds"],0)
        self.assertIn("coverage_90",report)
        self.assertLess(report["coverage_90"],.5)  # negative synthetic control, not a population claim


if __name__=="__main__":unittest.main()
