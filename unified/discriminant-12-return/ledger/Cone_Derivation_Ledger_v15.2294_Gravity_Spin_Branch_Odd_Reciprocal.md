# Gravity v15.2294 — Spin branch odd selection and central reciprocal spectrum
Gate 2384. Recovered interrupted v15.2293 (454e44fee6eef5e9e73114181794d0e162ba07ee), initial HEAD same. Source 302d9e0e70c35b63302a19e9c0d686db173aae96, prewrite HEAD checked. Additive only. Audit pending.
[D] Candidate branch observable A=sgn(J_z) on original spin j=(D-1)/2, Jx formed from original circle link heights. Rotation exp(-i pi Jx) sends Jz to -Jz, hence A to -A (sgn(0)=0). In Jx eigenbasis factor exp(-i pi(m'-m))=(-1)^(m'-m) proves exact vanishing of even gap matrix elements. For even D (half-integer spin), A^2=I; odd D instead has zero eigenvalue. Choice of branch sign is introduced, not physically derived. No claim of actual doubled V4 station transport or physical coupling. Conditional H proportional to Jx yields integer Bohr gaps, not independent harmonic oscillators.
[N] Actual execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2384.py. First run D<=384 failed proposed 1% central reciprocal-ratio threshold at D384 (gap11 scaled ratio .97426806); extended dimensions to 768,1536 and reran all eight. Final PASS, SHA256 21f00528d46df857330ac6829234f78359872a9e0a70fe0807793946f30d1fac. Source as above. eigh_tridiagonal computes Jx eigenbasis, checks spectrum <1e-10 error, even-gap elements <1e-10, A^2 identity <1e-10. Max observed even entry 4.28e-15. Central column m=-1/2, absolute amplitudes for r=1,3,5,7,11 when available:
D12 .58593750,.16341016,.07594618 (r<=5 only);
D24 .61066818,.18702314,.10243679,.06583287,.02913450;
D48 .62349781,.19931704,.11460509,.07833822,.04530606;
D96 .63002321,.20567349,.12084622,.08451553,.05151695;
D192 .63331272,.20891610,.12404898,.08768521,.05464007;
D384 .63496407,.21055512,.12567658,.08930227,.05623866;
D768 .63579138,.21137927,.12649768,.09012044,.05705131;
D1536 .63620544,.21179253,.12691016,.09053215,.05746152.
At D1536 r|A_r|/|A_1|=(1,.99869876,.99739919,.99610127,.99351031), all within 1%. Values approach classical complex Fourier modulus 2/(pi r) of sign(cos theta); fixed central gap numerical convergence only, not uniform over spectrum, not analytic proof of limit. Eigenvector gauge arbitrary, absolute values only. No phase or V4 character sign derived. Next prove central limit via local Jacobi operator convergence, calculate finite-D corrections and smooth branch comparison, identify actual interaction and physical clock. No G, metric or tidal observable. Preserve other lanes.
