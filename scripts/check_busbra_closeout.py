"""Check published aggregate results. Standard library only. No patient records required."""
from pathlib import Path
import csv,hashlib,json,math

ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'reports/closeout_20261215'

def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as h:
        return list(csv.DictReader(h))

def main():
    manifest=json.loads((D/'manifest.json').read_text(encoding='utf-8'))
    assert len(manifest)==42
    for rec in manifest:
        path=(ROOT/rec['file']).resolve()
        assert path.is_relative_to(ROOT.resolve()) and path.is_file(),rec['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==rec['sha256'],rec['file']
    total=0
    for path in [D/'milestones.csv',*(D/name/'summary.csv' for name in
            ('logistic_shape','lda_features','constrained_fusion','quadratic_fusion','brightness','local_contrast'))]:
        for r in rows(path):
            if 'FN' in r:
                fn,fp=int(r['FN']),int(r['FP'])
            else:
                fn,fp=int(r['fn']),int(r['fp'])
            assert 0<=fn<=342 and 0<=fp<=722,(path,r)
            assert math.isclose(float(r['accuracy']),(1064-fn-fp)/1064,abs_tol=1e-12),(path,r)
            if 'correct' in r: assert int(r['correct'])==1064-fn-fp
            total+=1
    declared=[
        ('logistic_shape','processed_M1_cap_flag',55,58),
        ('lda_features','processed_both_half_flag',47,54),
        ('constrained_fusion','processed_flag_weighted',58,63),
        ('quadratic_fusion','processed_L2_sensitivity_flag_cap',57,62)]
    for folder,key,fn,fp in declared:
        table=rows(D/folder/'summary.csv')
        values={r['method']:r for r in table}
        assert (int(values[key]['FN']),int(values[key]['FP']))==(fn,fp)
        for name,r in values.items():
            if name not in ('current','bright','mean_original'):
                assert not (int(r['FN'])<43 and int(r['FP'])<=59),(folder,name)
    print('PASS: 42 source hashes,',total,'aggregate rows, four reported configurations and target checks.')

if __name__=='__main__':
    main()
