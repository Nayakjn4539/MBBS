---
status: pending
tags: []
subject: Radiology
topic: Head And Neck
up: 146
---

# Normal Head MRI

# Normal Head MRI: Core Principles & Sequences

Understanding a normal Head MRI begins with recognizing that magnetic resonance imaging relies on the interaction of protons (mostly from water and fat), magnetic field strength, and radiofrequency pulses. Tissues are distinguished by their specific T1 and T2 relaxation times and their proton density. Unlike CT scans which measure tissue density via X-ray attenuation, MRI measures signal intensity, meaning heavily calcified structures (like cortical bone) and air-filled spaces (like sinuses) appear completely black due to their lack of mobile protons.

### The Core Sequences
Every sequence highlights different physical properties of the brain tissue. 

1. **T1-Weighted Imaging (T1WI)**
   * **Physics:** Employs a short Repetition Time (TR: 300–800 ms) and a short Echo Time (TE: 15 ms) to minimize T2 dependency. 
   * **Utility:** Provides the best anatomical detail and structural contrast. The image contrast relies on T1 recovery properties; the shorter the T1 relaxation time, the brighter the image.
   * **Appearance:** Fat is intensely bright (white), while Cerebrospinal Fluid (CSF) has the lowest signal and appears black.

2. **T2-Weighted Imaging (T2WI)**
   * **Physics:** Employs a long TR (1000–2000 ms) to minimize T1 contrast and a long TE (90–140 ms) to maximize T2 contrast. 
   * **Utility:** Highly sensitive to pathological changes, particularly edema and inflammation, because it highlights water content. 
   * **Appearance:** CSF and fluids are bright white, while fat appears less bright compared to T1.

3. **FLAIR (Fluid Attenuated Inversion Recovery)**
   * **Physics:** An inversion recovery sequence that uses a very long TR (e.g., 7000 ms) and a long Inversion Time (TI: 2400 ms) to specifically suppress the signal of CSF.
   * **Utility:** By turning the normally bright CSF dark, it dramatically improves the visibility of periventricular pathologies (like multiple sclerosis plaques) which remain bright.
   * **Appearance:** CSF is completely dark, but grey matter remains brighter than white matter.

4. **Proton Density (PD) Imaging**
   * **Physics:** Employs a long TR (1000–3000 ms) to minimize T1 contrast and a short TE (15 ms) to minimize T2 effects. 
   * **Utility:** Image brightness directly correlates with the concentration of protons. It offers a very high signal-to-noise ratio but overall poor contrast compared to T1/T2.
   * **Appearance:** CSF appears white, while white matter appears black.

5. **STIR (Short Tau Inversion Recovery)**
   * **Physics:** Uses a short TI (125 ms) and TR (2500 ms) specifically designed to suppress the bright signal of fat.
   * **Utility:** Prevents intense fat signals (like in the scalp or orbit) from obscuring adjacent soft tissue contrast.

---

# Mnemonic Masterclass
* **WW2:** **W**ater is **W**hite on **T2**.
* **Anatomy of the Brain's "PAD":** The meninges from closest to the brain to the skull: **P**ia mater, **A**rachnoid mater, **D**ura mater.

---

# Tissue Signal Characteristics on MRI

Tissue/Structure | T1-Weighted (T1WI) | T2-Weighted (T2WI) | Essential Explanations
--- | --- | --- | ---
**CSF / Water** | Hypointense (Black) | Hyperintense (White) | • Pure fluid drops T1 signal<br>• Remember WW2: Water is White on T2
**White Matter** | Hyperintense (White/Light) | Hypointense (Dark Grey) | • Myelin has high lipid/fat content, raising T1 signal<br>• Structurally denser with less water than grey matter,
**Grey Matter** | Isointense (Grey) | Hyperintense (Light Grey) | • Higher water content and proton density than white matter,,
**Fat** | Hyperintense (White) | Hyperintense (Light/Bright) | • Short T1 relaxation time generates an intensely bright signal
**Cortical Bone & Air** | Signal Void (Black) | Signal Void (Black) | • Lack of mobile protons prevents signal generation,<br>• Air in sinuses is completely dark
**Flowing Blood** | Flow Void (Black) | Flow Void (Black) | • High-velocity arterial protons exit the slice plane before emitting a signal (Spin-Echo),
**Proteinaceous Fluid** | Hyperintense (White) | Hypointense (Dark) | • High protein content shortens T1 time, increasing signal, while decreasing T2 signal,

---

# Normal Anatomical Landmarks & Physiological Signs

### The Basal Ganglia & Deep Grey Matter
* **Anatomy:** The deep grey matter consists of the basal ganglia and the thalamus. The basal ganglia includes the caudate nucleus, globus pallidus, and putamen.
* **Age-Related Changes:** As patients age, iron naturally deposits in the globus pallidus and putamen, which causes a physiological reduction (darkening) of the T2 signal in these specific areas. Physiological calcification of the globus pallidus also increases with advancing age.

### The Midbrain
* **The Swallow Tail Sign:** This is the normal, healthy radiological appearance of the substantia nigra within the midbrain on high-resolution axial MRI. 
* *Clinical Pearl:* The absence or loss of the swallow tail sign indicates a loss of dopaminergic neurons and is highly suggestive of Parkinson's disease.

### Perivascular (Virchow-Robin) Spaces
* **Definition:** Fluid-filled spaces that surround penetrating blood vessels as they course into the brain parenchyma. 
* **Appearance:** Because they are filled with interstitial fluid similar to CSF, they perfectly follow CSF signal on all MRI sequences (hypointense on T1 and FLAIR, hyperintense on T2). They are entirely physiological but can become prominent or dilated with age.

### The Pituitary Gland & Sella
* **Posterior Pituitary Bright Spot:** The normal posterior pituitary gland exhibits an intrinsic hyperintense (bright) signal on T1-weighted images. This is physiologically normal and is believed to be caused by the storage of neurophysin, a carrier protein for pituitary hormones.
* **Physiological Hyperplasia:** The pituitary gland will naturally enlarge and appear globally prominent with a normal signal during pregnancy, the postpartum period, and lactation.

### The Corpus Callosum
* **Definition:** The largest white matter tract in the brain, functioning to connect the left and right cerebral hemispheres. 
* **Appearance:** It cleanly displays normal white matter characteristics—appearing distinctly white on T1-weighted sequences and dark on T2-weighted sequences.

---

# Gadolinium Contrast in Normal Brains
Gadolinium is a paramagnetic contrast agent that works by dramatically shortening both the T1 and T2 relaxation times of surrounding water protons. 

* **The Blood-Brain Barrier (BBB):** In a healthy, normal brain, gadolinium **does not** cross the intact blood-brain barrier. Therefore, normal brain parenchyma will not enhance.
* **Physiological Enhancement:** Tissues that naturally lack a blood-brain barrier will intensely enhance on post-contrast T1-weighted images. This normally includes the pituitary gland, the pineal gland, the choroid plexus, and the normal venous sinuses. Furthermore, a very thin, smooth, and linear enhancement of the pachymeninges (dura mater) at the falx and tentorium is completely physiological.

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
