---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 27
---

# Radiological Appearance of cysts in MRI

# Fundamentals of Cyst Imaging in MRI

The radiological evaluation of cysts on Magnetic Resonance Imaging (MRI) relies heavily on the physicochemical properties of the cyst's contents, primarily water, protein, blood, and fat. Because MRI depends on the relaxation times of hydrogen protons, varying concentrations of these substances drastically alter the signal intensity.

### The Core Mnemonic
**WW2**: **W**orld **W**ar **2** -> **W**ater is **W**hite on **T2**. 
*Always remember that free fluid (like CSF, urine, and simple cyst fluid) will shine brightly on T2-weighted images.*

---

# General MRI Characteristics of Simple Cysts

A simple cyst is characterized by an imperceptible or very thin wall, containing pure serous fluid (free water) without any solid nodules, septations, or internal vascularity. 

*   **T1-Weighted Image (T1W):** Free water molecules move rapidly, resulting in a *long T1 relaxation time*. Thus, simple cysts appear **Hypointense (Dark/Black)** on T1W sequences.
*   **T2-Weighted Image (T2W):** Free water also has a *long T2 relaxation time*. Consequently, simple cysts appear **Hyperintense (Bright/White)** on T2W sequences.
*   **Post-Contrast (Gadolinium):** Gadolinium shortens T1 relaxation times, producing a bright signal in vascularized tissues. Simple cysts are avascular and show **no central enhancement**. Only the thin fibrous wall may show imperceptible or very mild enhancement.
*   **Diffusion-Weighted Imaging (DWI):** Water molecules in a simple cyst move freely (Brownian motion), meaning there is **no restricted diffusion**. The cyst will appear dark on DWI maps.

---

# Complicated Cysts: The Impact of Protein, Hemorrhage, and Fat

When a cyst becomes infected, hemorrhagic, or contains highly proteinaceous material, its physicochemical makeup changes, shifting its MRI signal characteristics.

### 1. Proteinaceous and Hemorrhagic Cysts
The introduction of protein macromolecules or blood breakdown products (like methemoglobin) alters the magnetic environment:
*   **T1-Weighted (T1W):** High protein or subacute blood causes significant T1 shortening. The cyst becomes **Hyperintense (Bright)** on T1W. 
*   **T2-Weighted (T2W):** As the protein concentration increases, the T2 signal drops, making the cyst **Hypointense (Dark)** or demonstrating a fluid-fluid level (layering).

### 2. Endometriomas (Chocolate Cysts)
Endometriomas are cysts containing old, degraded blood products from repeated ectopic endometrial hemorrhage.
*   **T1W:** Uniformly **Hyperintense** due to blood products.
*   **T2W:** Demonstrates **"T2 Shading"** (reduced T2 signal) either uniformly or in layers due to the profound T2 shortening caused by concentrated hemosiderin.
*   *Mnemonic for Endometrioma:* **"Bright on T1, Shady on T2"**.

### 3. Fat-Containing Cysts (Dermoids / Teratomas)
Dermoid cysts (mature cystic teratomas) frequently contain sebaceous fluid, liquid fat, hair, and calcifications.
*   **T1W:** Fat has a very short T1 relaxation time, rendering dermoids **Hyperintense (Bright)**.
*   **Fat-Suppression Techniques (STIR / Fat-Sat):** To differentiate a dermoid cyst (fat) from a hemorrhagic cyst (blood), fat-suppressed sequences are used. Fat will lose its signal and become **dark**, whereas blood will remain bright.

---

# High-Yield Exam Differentiations

### Arachnoid Cyst vs. Epidermoid Cyst
Both are commonly found in the brain (e.g., Cerebellopontine angle) and closely mimic cerebrospinal fluid (CSF) on standard T1W and T2W images. However, differentiating them is a classic board question. 

*   **Arachnoid Cyst:** Contains pure CSF.
*   **Epidermoid Cyst:** Contains desquamated epithelial cells, keratin, and solid cholesterol debris.

**The distinguishing sequences are FLAIR and DWI:**

| Sequence | Arachnoid Cyst | Epidermoid Cyst | Explanation |
|---|---|---|---|
| **FLAIR** | Hypointense (Black) | Iso/Slightly Hyperintense (Dirty) | FLAIR completely suppresses pure free fluid (CSF). Because epidermoids contain protein/debris, suppression is incomplete. |
| **DWI** | Low Signal (Dark) | **High Signal (Bright)** | *This is the most critical differentiator.* Epidermoids have restricted diffusion due to dense keratin/debris. |

*Mnemonic:* **E**pidermoids are **E**vident (bright) on DWI; **A**rachnoids are **A**bsent (dark).

---

# Summary Tables for Quick Revision

### Table 1: Signal Intensities of Various Cyst Types

| Cyst Type | T1-Weighted | T2-Weighted | Post-Contrast | Key Differentiating Feature |
|---|---|---|---|---|
| **Simple Cyst** | Dark | Bright | No enhancement | Pure fluid, imperceptible wall. <br>WW2 mnemonic. |
| **Hemorrhagic Cyst** | Bright | Variable (often dark/shading) | No internal enhancement | Signal does *not* drop on fat-sat. |
| **Endometrioma** | Bright | Dark (T2 Shading) | No internal enhancement | T2 shading due to hemosiderin. |
| **Dermoid Cyst** | Bright | Intermediate/Bright | No enhancement (unless solid nodules present) | Signal *drops completely* on STIR/Fat-Sat due to macroscopic fat. |
| **Cystic Neoplasm** | Variable | Variable | **Nodular / Septal Enhancement** | Central fluid does not enhance, but the solid mural nodules or thick septations enhance intensely. |

### Table 2: Recognizing Complications in Cysts

| MRI Finding | Pathological Meaning |
|---|---|
| Thick, irregular, enhancing wall | Infection (Abscess) or Malignant Transformation. |
| Fluid-Fluid Levels | Hemorrhage (layering of blood products of different ages). |
| "Comet-tail" or "Ring-down" artifact (USG correlate) | Colloid cysts (Thyroid) or Adenomyomatosis (Gallbladder). |
| Restricted Diffusion (Bright on DWI) | Pus (Abscess) or Keratin/Debris (Epidermoid cyst). |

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
