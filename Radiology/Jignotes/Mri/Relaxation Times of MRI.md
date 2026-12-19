---
status: pending
tags: []
subject: Radiology
topic: Mri
up: 64
---

# Relaxation Times of MRI

When the Radiofrequency (RF) pulse is switched OFF during an MRI scan, the excited protons return to their equilibrium position. The magnetization vector undergoes two simultaneous but distinct processes: the transverse magnetization vector decays, and the longitudinal magnetization vector grows. These processes are quantified by two time constants, **T1** and **T2**, which are heavily influenced by tissue molecular structure and chemistry.

## T1 Relaxation Time (Spin-Lattice Relaxation)

**T1** represents the recovery of longitudinal magnetization and the exchange of energy between the spinning protons and the surrounding tissue lattice.

*   **Definition:** It is the time required for the longitudinal magnetization vector to recover to 63% of its original equilibrium value. 
*   **Time to Full Recovery:** Reaching 95% recovery takes 3 × T1, and full recovery takes 5 × T1.
*   **Tissue Dependency:** T1 depends on how efficiently absorbed energy is dissipated into the surrounding molecular lattice. 
    *   *Complex / Intermediate molecules* (like lipids and proteins) have structural vibrational frequencies that overlap well with the Larmor frequencies of protons. This allows rapid energy transfer, resulting in a **short T1**.
    *   *Simple molecules* (like free water, CSF) have very fast motion with little spectral overlap, making energy transfer inefficient and resulting in a **long T1**.
    *   *Rigid solids* (like compact bone, calculi, and metallic clips) lack molecular motion, meaning they cannot easily release energy to the lattice, resulting in a **long T1**.
*   **Impact of Magnetic Field:** Higher magnetic field strengths increase the Larmor frequency, which reduces the spectral overlap with tissue lattice vibrations, leading to longer T1 times.
*   **Contrast Agents:** Paramagnetic agents (like Gadolinium) provide a "spin-lattice energy sink" by allowing free protons to become bound, drastically reducing the T1 relaxation time and making tissues appear bright.

## T2 Relaxation Time (Spin-Spin Relaxation)

**T2** represents the decay of transverse magnetization resulting from the exchange of energy between neighboring spins. 

*   **Definition:** It is the time required for the transverse magnetization vector to decay to 37% of its peak value.
*   **Mechanism (Loss of Phase Coherence):** Following the RF pulse, some dipoles begin to precess faster and others slower due to intrinsic magnetic inhomogeneities in the tissue, causing them to fall out of phase.
*   **Tissue Dependency:** 
    *   *Small, mobile molecules* (like free water, urine, CSF) move rapidly, which cancels out intrinsic magnetic inhomogeneities. This preserves phase coherence longer, resulting in a **long T2**.
    *   *Large, bound, or stationary molecules* (like compact bone, teeth, and calculi) have high stationary intrinsic inhomogeneity. Their restricted motion accelerates dephasing, causing a **very short T2**.
*   **Impact of Magnetic Field:** Unlike T1, magnetic field strength has an insignificant impact on T2 decay.

## T2* Relaxation Time

While **T2** is strictly dependent on intrinsic *tissue* inhomogeneities, **T2\*** incorporates both intrinsic tissue properties *and* extrinsic magnetic inhomogeneities.
*   Extrinsic factors include imperfections in the main external magnet and the presence of susceptibility agents (e.g., hemorrhage/hemosiderin, deoxyhemoglobin).
*   Because extrinsic factors accelerate phase loss, **T2\*** is always shorter than the true **T2**.

## Comparison of Tissue Characteristics

T1 is significantly longer than T2. For example, a tissue with a T1 of 500 ms will typically have a corresponding T2 of about 50 ms. 

Tissue Type | T1 Relaxation | T2 Relaxation | Clinical Examples
--- | --- | --- | ---
**Small, Free Molecules** | Long | Long | Free water, CSF, Urine, Amniotic fluid
**Intermediate Molecules** | Short | Short | Fat, Lipids, Proteins
**Large, Stationary Molecules** | Long | Very Short | Compact bone, Teeth, Calculi, Metallic clips
**Pathological Tissues** | Prolonged | Prolonged | Edema, Tumors (due to increased water/vascularity)

## Image Weighting and Parameters

By manipulating the Repetition Time (**TR**) and Echo Time (**TE**), radiologists can exploit differences in T1, T2, and Proton Density (PD) to generate contrast.

Sequence | Repetition Time (TR) | Echo Time (TE) | Image Characteristics
--- | --- | --- | ---
**T1-Weighted** | Short (300-800 ms) | Short (< 20 ms) | **Fat is Bright (White)** <br> **Fluid is Dark (Black)** <br> Paramagnetic contrast (Gadolinium) appears bright <br> Excellent for anatomy
**T2-Weighted** | Long (> 2000 ms) | Long (> 50 ms) | **Fluid is Bright (White)** <br> **Fat is Darker** <br> Highly sensitive for pathology/edema
**Proton Density (PD)** | Long (1000-3000 ms) | Short (15 ms) | Brightness is proportional to proton concentration <br> High Signal-to-Noise Ratio (SNR) <br> Contrast is generally poor

## Essential Mnemonics & Rules

*   **WW2**: **W**ater is **W**hite on **T2**.
*   **FLAIR** (**F**luid **A**ttenuated **I**nversion **R**ecovery): Uses a long Inversion Time (TI) to nullify the signal of CSF. Think of it as a *T2-weighted image where normal water is turned off*, making pathological edema stand out vividly.
*   **STIR** (**S**hort **T**au **I**nversion **R**ecovery): Uses a short Inversion Time to nullify the signal of fat. Think of it as *T2 minus Fat*. Highly sensitive for bone marrow edema in stress fractures or osteomyelitis.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
