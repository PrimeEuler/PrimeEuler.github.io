#!/usr/bin/env python3
"""Gate 2535 Maxwell source: standalone re-implementation of the frozen
v15.1347 source() construction (additive code; formulas copied from the
archived source, verified against the frozen pipeline's parent rows and
against the gate-2533 retained-band table). source(t) is closed-form in
t (conformal time xi = sqrt(3) ln t), so it is evaluated exactly at any
t -- no spline interpolation.

Returns the decomposed Fourier stress (r, Fn, Fperp, Tnn, Tnp, Ttt, R,
Pi) and reconstructs the full retained T_ij coefficient array:
  T = Ttt + Tnp x n + n x Tnp + Tnn n x n + ((r - Tnn)/2) Q,
with tr T = r (Maxwell). Physical tetrad stress = a^-4 x conformal
tensor (gate 2533 conversion), a = t/sqrt(3)."""
import numpy as np
from math import pi, sqrt

class MaxwellSource:
    def __init__(self, N, amplitude=0.1):
        self.N = N; self.amp = amplitude
        L = 4 * pi; x = (np.arange(N) - N // 2) * L / N
        X = x[:, None, None]; Y = x[None, :, None]; Z = x[None, None, :]
        f = lambda v: np.where(abs(v) < 1, (1 - v * v) ** 3, 0.)
        fp = lambda v: np.where(abs(v) < 1, -6 * v * (1 - v * v) ** 2, 0.)
        E0 = amplitude * np.array(np.broadcast_arrays(
            .5 * f(X) * fp(Y / 2) * f(Z), -fp(X) * f(Y / 2) * f(Z),
            np.zeros((N, N, N))))
        q = np.array(np.meshgrid(*([np.fft.fftfreq(N, d=L / N) * 2 * pi] * 3),
                                 indexing="ij"))
        self.q = q
        k2 = np.sum(q * q, axis=0); k = np.sqrt(k2)
        n = np.zeros_like(q); np.divide(q, k, out=n, where=k > 0)
        self.k, self.k2, self.n = k, k2, n
        self.mask = (k2 > 0) & np.all(abs(q) < N / 2 * 2 * pi / L, axis=0)
        H = np.fft.fftn(E0, axes=(1, 2, 3))
        H -= n * np.einsum("i...,i...->...", n, H)
        H[:, np.any(abs(q) == N / 2 * 2 * pi / L, axis=0)] = 0
        self.H = H
        self.curl = 1j * np.cross(q, H, axis=0)
        self.M = 2 * N
        self.idx = np.mod(np.rint(np.fft.fftfreq(N) * N).astype(int), self.M)
        self.I3 = np.eye(3)[:, :, None, None, None]
        self.Q = self.I3 - np.einsum("i...,j...->ij...", n, n)

    def _inv(self, v):
        N, M = self.N, self.M
        pad = [(0, 0)] * (v.ndim - 3) + [(N // 2, N // 2)] * 3
        z = np.fft.ifftshift(np.pad(np.fft.fftshift(v, axes=(-3, -2, -1)), pad),
                             axes=(-3, -2, -1)) * 8
        return np.fft.ifftn(z, axes=(-3, -2, -1)).real

    def _fft(self, v):
        M, idx = self.M, self.idx
        z = np.fft.fftn(v, axes=(-3, -2, -1)) / M ** 3
        return z[..., idx[:, None, None], idx[None, :, None], idx[None, None, :]]

    def source(self, t):
        k, H, curl = self.k, self.H, self.curl
        xi = sqrt(3) * np.log(t)
        sn = np.zeros_like(k); np.divide(np.sin(k * xi), k, out=sn, where=k > 0)
        E, B, Ed, Bd = map(self._inv, (H * np.cos(k * xi), -curl * sn,
                           -H * k * np.sin(k * xi) * sqrt(3) / t,
                           -curl * np.cos(k * xi) * sqrt(3) / t))
        rho = np.sum(E * E + B * B, axis=0) / 2
        rd = np.sum(E * Ed + B * Bd, axis=0)
        F = np.cross(E, B, axis=0); Fd = np.cross(Ed, B, axis=0) + np.cross(E, Bd, axis=0)
        Tij = self.I3 * rho - np.einsum("i...,j...->ij...", E, E) \
            - np.einsum("i...,j...->ij...", B, B)
        r, rp, Fh, Fhp, Th = map(self._fft, (rho, rd, F, Fd, Tij))
        n, Q = self.n, self.Q
        Fn = np.einsum("i...,i...->...", n, Fh)
        Fnd = np.einsum("i...,i...->...", n, Fhp)
        Fperp = Fh - n * Fn
        Tnn = np.einsum("i...,ij...,j...->...", n, Th, n)
        Tnp = np.einsum("ij...,j...->i...", Th, n) - n * Tnn
        Ttt = np.einsum("ia...,jb...,ab...->ij...", Q, Q, Th) \
            - Q * np.einsum("ab...,ab...->...", Q, Th) / 2
        for v in (r, rp, Fn, Fnd, Tnn):
            v[~self.mask] = 0
        for v in (Fperp, Tnp):
            v[:, ~self.mask] = 0
        Ttt[:, :, ~self.mask] = 0
        Tmean = Th[:, :, 0, 0, 0].real
        R = float(rho.mean())
        Pi = np.diag(Tmean) - np.trace(Tmean) / 3
        return dict(r=r, rp=rp, Fn=Fn, Fnd=Fnd, Fperp=Fperp, Fh=Fh,
                    Tnn=Tnn, Tnp=Tnp, Ttt=Ttt, R=R, Pi=Pi, Th=Th)

    def reconstruct_T(self, src):
        """Full retained T_ij Fourier array (3,3,N,N,N) from decomposition."""
        n, Q = self.n, self.Q
        Tnn, Tnp, Ttt, r = src["Tnn"], src["Tnp"], src["Ttt"], src["r"]
        alpha = (r - Tnn) / 2
        T = Ttt + np.einsum("i...,j...->ij...", Tnp, n) \
            + np.einsum("i...,j...->ij...", n, Tnp) \
            + Tnn * np.einsum("i...,j...->ij...", n, n) \
            + alpha * Q
        # homogeneous bin is retained separately in the archive (Tmean);
        # gate 2533's retained band includes it -- restore it from Th.
        T[:, :, 0, 0, 0] = src["Th"][:, :, 0, 0, 0]
        return T

    def eval_at(self, Carr, X):
        """Point value of a Fourier coefficient array at FFT-frame X
        (same convention as the verified v15.2403 optics evaluation)."""
        q = self.q
        phase = np.exp(1j * sum(q[j] * X[j] for j in range(3)))
        if Carr.ndim == 3:
            return float(np.dot(Carr.ravel(), phase.ravel()).real)
        if Carr.ndim == 4:
            return np.array([np.dot(Carr[i].ravel(), phase.ravel()).real
                             for i in range(3)])
        return np.array([[np.dot(Carr[i, j].ravel(), phase.ravel()).real
                          for j in range(3)] for i in range(3)])
