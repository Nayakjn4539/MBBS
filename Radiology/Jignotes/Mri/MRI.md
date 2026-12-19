---
status: pending
tags: []
subject: Radiology
topic: Mri
up: 55
---

# MRI

# Magnetic Resonance Imaging (MRI): Physics, Principles, and Clinical Applications

## Basics and Physics Principles
Magnetic Resonance Imaging (MRI) is a non-invasive imaging modality that maps structures and functional aspects of the body without using ionizing radiation. It was developed based on the principles of Nuclear Magnetic Resonance (NMR) discovered by Felix Bloch, with human imaging pioneered by Paul Lauterbur and Peter Mansfield. 

**The Gyromagnetic Principle**
MRI relies on the gyromagnetic property of the hydrogen nucleus. The human body consists of approximately 70% water, making hydrogen the most abundant element. Nuclei with an odd number of protons or neutrons (like Hydrogen-1) possess a nuclear spin, acting as microscopic magnetic dipoles with their own magnetic moment.

*   **Random State:** In the absence of an external magnetic field, the magnetic moments of hydrogen protons are randomly oriented, resulting in a net magnetization of zero.
*   **Alignment ($B_0$):** When placed in a strong external magnetic field (denoted as $B_0$, measured in Tesla), these protons align themselves either **parallel** (spin-up, low-energy state) or **anti-parallel** (spin-down, high-energy state) to the magnetic field. A slight majority of protons settle in the parallel, low-energy state, creating a measurable net longitudinal magnetization ($M_z$).
*   **Precession and Larmor Frequency:** Protons wobble around the axis of the magnetic field in a motion called precession. The speed of this wobble is determined by the **Larmor Equation**: $\omega_0 = \gamma B_0$ (where $\gamma$ is the gyromagnetic ratio). For hydrogen, $\gamma$ is 42.58 MHz/Tesla.
*   **Resonance and RF Pulse:** A Radiofrequency (RF) pulse matching the exact Larmor frequency is applied perpendicularly. Protons absorb this energy (*resonance*), flip into the transverse plane (creating transverse magnetization, $M_{xy}$), and spin synchronously in phase. 

## Relaxation Times and Image Contrast
When the RF pulse is turned off, the protons release the absorbed energy and return to their original equilibrium alignment. This emission of energy is captured by receiver coils as an electrical signal called Free Induction Decay (FID). Contrast in MRI is generated based on how fast tissues undergo two independent relaxation processes:

**1. T1 Relaxation (Spin-Lattice Relaxation)**
*   **Definition:** The time required for protons to release energy to the surrounding molecular environment (the lattice) and recover **63%** of their original longitudinal magnetization ($M_z$).
*   **Tissue Appearance:** Tissues that release energy efficiently have a *short* T1 time and appear **bright (hyperintense)**. 
*   **Mnemonic:** *Fat is Fast*. Fat has a structured molecular lattice, a short T1, and appears very bright. Free water has a lack of structured lattice, a long T1 time, and appears dark (hypointense).

**2. T2 Relaxation (Spin-Spin Relaxation)**
*   **Definition:** The time required for protons to exchange energy with adjacent spinning protons, causing a loss of phase coherence (dephasing) and a decay of transverse magnetization ($M_{xy}$) to **37%**. 
*   **Tissue Appearance:** Tissues with rapid dephasing have a *short* T2 time and appear dark. 
*   **Mnemonic:** *WW2 - Water is White on T2*. Liquids (CSF, edema, urine, cysts) have highly mobile molecules, retain phase coherence longer (long T2), and appear extremely bright. Rigid macromolecules (cortical bone, calcification) dephase rapidly and appear dark.

## Standard MRI Sequences
By altering machine parameters such as **TR (Time of Repetition)** and **TE (Time of Echo)**, we can weight the image to highlight specific tissue properties. 

| MRI Sequence | Technical Parameters | Fluid / CSF | Fat | Primary Clinical Utility |
| --- | --- | --- | --- | --- |
| **T1-Weighted (T1W)** | Short TR <br> Short TE | Dark | Bright | Excellent anatomical detail, detecting subacute hemorrhage, melanin, and fat. |
| **T2-Weighted (T2W)** | Long TR <br> Long TE | Bright | Intermediate | Highly sensitive for pathology, edema, cysts, and tumors. |
| **Proton Density (PD)** | Long TR <br> Short TE | Intermediate | Bright | High anatomical resolution for joints, evaluating meniscal and cartilage tears. |

## Special MRI Sequences
*   **FLAIR (Fluid Attenuated Inversion Recovery):** A heavily T2-weighted sequence where the signal from free water (like CSF) is suppressed (nulled). 
    *   *Application:* Exceptional for detecting periventricular white matter plaques in Multiple Sclerosis (Dawson's fingers). Best sequence to differentiate an Epidermoid cyst (bright) from an Arachnoid cyst (dark).
*   **STIR (Short Tau Inversion Recovery):** A sequence that selectively nulls the signal from fat.
    *   *Application:* Gold standard for identifying bone marrow edema, stress fractures, and Avascular Necrosis (AVN) because it removes the blinding bright signal of normal fatty marrow. STIR should *never* be used with Gadolinium contrast.
*   **DWI (Diffusion Weighted Imaging):** Maps the Brownian (random) microscopic motion of water molecules. 
    *   *Application:* Tissues with restricted diffusion (e.g., acute cytotoxic edema in stroke, highly cellular lymphomas, dense pus in abscesses) appear markedly bright on DWI and dark on corresponding ADC (Apparent Diffusion Coefficient) maps. Detects cerebral infarcts within 5-10 minutes of onset.
*   **GRE (Gradient Echo) / SWI:** Highly sensitive to magnetic susceptibility and inhomogeneities (T2* decay).
    *   *Application:* The best sequence for detecting hemorrhagic products (trauma, microbleeds) and intracranial calcifications, which appear as prominent black spots (blooming artifact).
*   **MRA (Magnetic Resonance Angiography):** Visualizes vasculature. Often utilizes the *Time of Flight (TOF)* technique, capturing flowing blood without the need for IV contrast. Excellent for Circle of Willis aneurysms and carotid stenosis.

## MRI Hardware Components
*   **Superconducting Electromagnet:** Determines the core strength of the scanner (measured in Tesla). Cooled by liquid helium to near absolute zero to eliminate electrical resistance.
*   **Gradient Coils (Maxwell Coils):** Produce linear variations in the magnetic field across the X, Y, and Z axes. Used for slice selection, phase encoding, and frequency encoding (spatial localization of the image).
*   **RF Coils:** Serve as the antenna of the MRI. They transmit the 90-degree or 180-degree RF pulses and receive the returning FID signals from the body. 
*   **Faraday Cage:** A continuous sheet of copper wire mesh built into the walls of the MRI room. It completely shields the scanner from external electromagnetic interference (radio waves) and prevents the scanner's RF pulses from escaping.

## MRI Contrast Agents
MRI contrast agents do not contain iodine; they are primarily based on the rare-earth metal **Gadolinium (Gd)**.
*   **Mechanism:** Gadolinium is a paramagnetic substance. It shortens both T1 and T2 relaxation times in adjacent tissues, causing marked hyperintensity (bright signal) on T1-weighted images. Because it does not cross an intact blood-brain barrier, it is excellent for detecting barrier breakdowns (e.g., tumors, active demyelination).
*   **SPIO (Superparamagnetic Iron Oxide):** Taken up by normal Kupffer cells in the liver, turning normal liver tissue dark. Helps delineate lesions lacking Kupffer cells, such as metastases.
*   **Complications and Risks:**
    *   Overall very safe, with mild side effects being rare (headache, metallic taste).
    *   **Nephrogenic Systemic Fibrosis (NSF):** A severe, irreversible, and potentially fatal scleroderma-like fibrosing condition. It occurs when free Gadolinium ions dissociate and deposit in the skin and organs of patients with severe renal failure (GFR < 30 mL/min).
    *   Agents like Gadodiamide (Omniscan) carry the highest risk for NSF and are strictly contraindicated in chronic kidney disease stages 4 and 5. 

## Indications and Contraindications
**Advantages of MRI**
Provides unmatched soft-tissue contrast resolution, multiplanar capabilities, and lacks ionizing radiation. Crucially, it suffers from zero bone artifact, making it vastly superior to CT for imaging the posterior fossa and spinal cord.

**Clinical Indications**
*   *Neuroimaging:* Investigation of choice for brain tumors, demyelinating diseases (Multiple Sclerosis), acute stroke, acoustic neuroma, and spinal cord compressions/trauma.
*   *Musculoskeletal:* Gold standard for visualizing ligaments, tendons, cartilage, bone marrow, and detecting radiographically occult stress fractures and avascular necrosis.
*   *Abdomen & Pelvis:* Staging of gynecological malignancies, characterizing complex liver masses, and evaluating the biliary tree via MRCP.

**Contraindications for MRI**
*   **Absolute Contraindications:**
    *   Metallic foreign bodies in the eye.
    *   Most cardiac pacemakers and implantable defibrillators.
    *   Cochlear implants.
    *   Ferromagnetic hemostatic CNS aneurysm clips.
*   **Relative Contraindications:**
    *   First trimester of pregnancy (due to theoretical risks of RF heating and acoustic noise to the fetus). 
    *   Severe claustrophobia (may require sedation).
    *   Insulin pumps and nerve stimulators.
*   *Note:* Orthopedic internal fixators, rods, and joint replacements made of titanium or stainless steel are generally strictly fixed within bone and are considered **safe** for MRI.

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
