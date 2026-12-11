# Mathematical Modeling of the Human Brain: From Magnetic Resonance Images to Finite Element Simulation
- Mardal K-A, Rognes ME, Thompson TB, Valnes LM (2022). Simula SpringerBriefs on Computing vol. 10, Springer (open access, CC BY 4.0). DOI: 10.1007/978-3-030-95136-8. ISBN 978-3-030-95136-8 (eBook). Drive: https://drive.google.com/file/d/1Qz3GzIdKiG7bg8_XIXdOAFo8sqR-OYur/view
- Type: book (hands-on tutorial; foreword by A. Goriely)
- Read: full text extracted (all 129 pages including index). The Drive text export loses the code listings (only code comments survive), so the scripts themselves were not read; they are on Zenodo/GitHub (mri2fem). Chapters 1-3, 5 (text), 6 and 7 read in full; the code-heavy meshing steps of Ch. 4 (sections 4.2.2-4.5: ventricle removal, hemisphere union, parcellation mapping, refinement) were skimmed for their key sentences.
- **Topic note**: despite the generic title, this book is about MRI-based finite-element meshing and **solute diffusion** (glymphatic tracers), not about neural dynamics, EEG, neural mass models or attractors. Relevance to this project is low (see the end).

## Question
How to go, with open tools, from a patient's MR images (T1, T2, DTI) to a finite-element simulation of a PDE on a patient-specific brain mesh, using diffusion of a tracer as the model problem.

## Chapter-by-chapter notes
- **Ch. 1 Introduction.** Motivation: glymphatic theory (Nedergaard group) - pressure-driven convection in addition to extracellular diffusion (Syková & Nicholson 2008) clears metabolic waste (amyloid-β, tau), relevant to Alzheimer's/Parkinson's and sleep. Other continuum applications listed: prion-like spreading, intracranial pressure in astronauts, and the **EEG inverse problem** for locating seizure sources via an elliptic PDE (Grech et al. 2008). Model problem: diffusion equation u_t − div(D∇u) = f with Dirichlet boundary u = u_d and initial u_0. Data and scripts on Zenodo (mri2fem community) and GitHub (kent-and/mri2fem). Software: FreeSurfer, SVM-Tk (new, wraps CGAL), FEniCS, meshio, NiBabel, ParaView, Gmsh.
- **Ch. 2 MR images.** Anatomy basics (gray/white matter, meninges, SAS, ventricles, aqueduct). MRI physics in brief; T1 (good gray/white contrast, CSF dark) vs T2 (CSF bright, good CSF/tissue contrast); diffusion MRI and DTI give the 3x3 diffusion tensor field. DICOM format, DicomBrowser for series extraction (example subject "ernie": series 201 T1, 501 DTI, 1301 T2). Software pipeline diagram (Fig. 2.6) and a dependency-test script.
- **Ch. 3 From T1 to simulation.** FreeSurfer `recon-all` (up to 24 h; 3 steps, 34 stages; flags -autorecon1/2/3, -T2, -T2-pial, -notalairach) -> `lh.pial` -> `mris_convert` to STL -> SVM-Tk volume mesh (resolution parameter 16 vs 64) -> meshio to XDMF. Surface preprocessing: isotropic remeshing (max edge L), Taubin smoothing (preferred: no shrinkage) vs Laplacian (loses anatomy), fill_holes, separate_narrow_gaps (bridges between gyri), collapse_edges. Simulation: gadobutrol entering from the pial surface, scalar D = 4.32×10⁻¹ mm²/h = 7.2×10⁻³ mm²/min, boundary concentration ramped linearly to 2.813×10⁻³ over 6 h, f = 0, implicit Euler in time + P1 Galerkin FEM, GMRES with AMG preconditioner, Δt = 3 min, 72 h. Quantities of interest: total solute Q(t) = ∫u dx and point concentration u(p,t). Artefact: concentration becomes negative at an interior point between 0 and 550 min (non-monotone scheme); mass lumping as partial remedy.
- **Ch. 4 Heterogeneities.** Gray/white tagging with two surfaces and an SVM-Tk SubdomainMap (bit strings, e.g. "10" = inside pial, outside white); four-surface example (left/right pial, white, ventricles). Ventricle surface from `aseg/wmparc` with `mri_binarize --ventricles` (+ 4th ventricle, label 15), cleanup with `mri_volcluster` (min cluster ~100 mm³) and `mri_morphology close`; removal with `remove_subdomain`. Hemisphere union. Parcellations (Desikan-Killiany 35 cortical regions per hemisphere, Destrieux; ~200 regions; e.g. 17 left hippocampus, 1035/3035 insula gray/white, 1028/3028 superior frontal gray/white) mapped to mesh cells through the vox2ras affine (NiBabel) into a FEniCS MeshFunction; the T1 used for parcellation and mesh must be the same. Local refinement of parcellated meshes.
- **Ch. 5 Diffusion tensors.** FreeSurfer `dt_recon` (DTI 96×96×50 vs T1 256³). MD = (λ1+λ2+λ3)/3; FA from eigenvalue differences. Average FA ~0.5, ~2% day/night change, ~14% decline from 30 to 80 years, up to 50% change in some regions in Alzheimer's (as cited). Ernie white matter: median FA 0.3 (min 0.009, max 0.9998). Invalid voxels (non-positive eigenvalues, FA outside (0,1)) replaced by the adjacent valid tensor whose MD is closest to the median MD, searching outwards. Tensor stored as piecewise-constant (DG0) TensorFunctionSpace; coordinate systems (LIA) and co-registration discussed.
- **Ch. 6 Anisotropic diffusion in regions.** 1D analytic solution u = erfc(x / (2√(Dt))) with D = 6.2×10⁻⁵ (amyloid-β), 1.3×10⁻⁴ (gadobutrol), 1.1×10⁻³ mm²/s (water): after 9 h large changes only within ~2 mm of the boundary; 1 cm inside, Aβ and gadobutrol remain near zero. 1D numerical tests: Δt ≈ 5 min and h ≈ 0.5-1 mm suggested; mass lumping overestimates diffusion. 3D with DTI tensor: gray matter and hippocampus enrich much more than white matter (closer to CSF). Convergence: quasi-uniform meshes converge around level 128 (15.5 M cells, h 0.14-1.45 mm); adaptive refinement around the hippocampus at level 4 (7.7 M cells), i.e. half the cells; the 1D estimate of h was off by a factor ~3 (uniform) or ~10 (adaptive). Standard Galerkin more consistent than mass-lumped, which adds numerical diffusivity in long runs. Memory limit: 32 GB RAM restricts tensor resolution.
- **Ch. 7 Outlook.** The pipeline can be reused for poroelastic, viscoelastic and **electrical** media (e.g. propagation of epileptic seizures; DTI -> conductivity tensor for electrophysiology).

## Main results
Methodological: a reproducible open pipeline (FreeSurfer -> SVM-Tk -> FEniCS) and guidance on mesh quality, DTI cleaning and convergence. No new physiological findings.

## Claims about criticality / dynamics and the evidence behind them
None. The only "dynamics" is linear parabolic diffusion; no nonlinear dynamics, oscillations, attractors, criticality or EEG analysis.

## Limitations and criticisms
- Stated: overly simple boundary condition (known concentration everywhere on the pial surface), no sinks/clearance, no convection; DTI noisy near CSF; convergence uncertain at feasible resolutions.
- Own: the summary of Ch. 6 says a "few hundred thousand cells" sufficed with local refinement, whereas Table 6.1 places adaptive convergence at 7.7 M cells; the two statements are inconsistent as written.

## Relevance to this project
- **Low for the 4 axes.** Nothing here informs Power, Avalanches, Synchrony or Chaos indices, or the PS/ayahuasca interpretation.
- Indirect uses only: (1) if the project ever moves from sensor-space to source-space EEG, the same tools (FreeSurfer surfaces, FEM meshes, DTI-derived **conductivity** anisotropy) are the basis of realistic head models for the EEG forward/inverse problem; in Python the practical route is MNE-Python (`mne.make_bem_model`, `mne.make_forward_solution`), with FEM solvers only for advanced anisotropic models. With ~19 scalp channels and no individual MRIs in our datasets, source reconstruction would be coarse, and template head models (fsaverage) would be needed. (2) Numerical lesson that transfers: check convergence of any simulated quantity (e.g. neural-field or Wilson-Cowan models in `edge_of_chaos/`) under refinement of time step and grid, and beware of non-monotone schemes producing unphysical values.
- Do not cite this book for neural dynamics or neural mass modelling.

## Key equations / definitions
- u_t − div(D∇u) = f in (0,T]×Ω; u = u_d on ∂Ω; u(0) = u_0.
- Implicit Euler + Galerkin: ⟨uⁿ,φ⟩ + τ⟨D∇uⁿ,∇φ⟩ = ⟨uⁿ⁻¹,φ⟩ + τ⟨fⁿ,φ⟩.
- Q(t) = ∫_Ω u(t) dx.
- MD = (λ1+λ2+λ3)/3; FA² = ½[(λ1−λ2)² + (λ2−λ3)² + (λ3−λ1)²] / (λ1²+λ2²+λ3²).
- 1D half-space solution u(x,t) = erfc(x / (2√(Dt))).

## Related papers cited that we should know
- Grech et al. 2008 J NeuroEng Rehabil: review on the EEG inverse problem (the only EEG-relevant citation).
- Iliff et al. 2012 (paravascular CSF pathway, glymphatic system) and Xie et al. 2013 Science (sleep drives metabolite clearance) - sleep-state context only.
- Ringstad et al. 2018 JCI Insight: brain-wide glymphatic enhancement in humans with MRI tracer.
- Syková & Nicholson 2008 Physiol Rev: diffusion in brain extracellular space.
- Taubin 1995: smoothing without shrinkage.
