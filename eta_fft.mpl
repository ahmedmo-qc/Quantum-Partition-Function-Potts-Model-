# ------------------------------------------------------------
#  Fourier spectrum of a truncated Dedekind eta-product
#  along the straight line  τ = x + i  (x ∈ [xmin,xmax])
#  Maple 2023  –  plain .mpl source
# ------------------------------------------------------------

restart:
with(DiscreteTransforms):   # supplies DFT and FourierFrequencies
with(plots):

# ---------------- parameters ----------------
Np    := 2048:                 # number of x-samples (power-of-2 is fastest)
Nprod := 60:                   # truncate ∏_{n≥1} (1 - e^{2π i n τ})
xmin  := -2:                   # x-interval  [xmin , xmax]
xmax  :=  2:
dx    := (xmax-xmin)/(Np-1):   # sample spacing in x
ImPart:= 1:                    # fixed imaginary part  Im(τ)

# -------------- sample τ-line  ---------------
xSamples := Vector( Np, k -> xmin + (k-1)*dx ):

eta := τ -> exp( Pi*I*τ/12 ) *
            mul( 1 - exp( 2*Pi*I*n*τ ), n=1..Nprod ):

tauLine := xSamples + I*ImPart:        # element-wise ‘+~’

etaVals := Vector( Np, k -> eta( tauLine[k] ) ):

# ------------ FFT and magnitude -------------
fftRaw := DFT( etaVals ):
magRaw := evalf( abs~( fftRaw ) ):      # element-wise abs~

# ----- shift zero-frequency to the centre ---
half := Np/2:
mag   := Vector( [ magRaw[half+1 .. Np][], magRaw[1 .. half][] ] ):
freqs := Vector( FourierFrequencies(Np, dx) ):
freqs := Vector( [ freqs[half+1 .. Np][], freqs[1 .. half][] ] ):

# prepare {frequency,|FFT|} pairs for ListLinePlot
data := [ seq( [ freqs[k], mag[k] ], k=1..Np ) ]:

# --------------- plot  ----------------------
listplot( data,
          style     = line,
          colour    = red,
          thickness = 2,
          gridlines = true,
          title     = "Fourier spectrum of truncated Dedekind eta  (τ = x + i)",
          labels    = ["frequency ξ", " |DFT[η](ξ)| "],
          font      = ["Times",12] );

# ------------------------------------------------------------
#  End of file
# ------------------------------------------------------------
