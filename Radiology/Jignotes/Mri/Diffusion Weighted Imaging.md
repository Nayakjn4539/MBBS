---
status: pending
tags: []
subject: Radiology
topic: Mri
up: 59
---

# Diffusion Weighted Imaging

# Diffusion Weighted Imaging (DWI)

## Core Principles of DWI

Diffusion Weighted Imaging (DWI) is a specialized functional MRI sequence designed to assess the random, thermally driven Brownian motion of water molecules within tissues. 

In a normal physiological state, water molecules have a high degree of mobility and diffuse freely through the extracellular spaces. When a strong magnetic field gradient is applied during the DWI sequence, these freely moving protons lose phase coherence rapidly, resulting in a significant loss of signal (appearing dark). 

However, in certain pathological states, the normal random motion of water is impeded—a phenomenon known as **restricted diffusion**. Because these water molecules cannot move freely, they do not dephase as much when the MR gradients are applied, resulting in less signal loss. Consequently, areas of restricted diffusion appear **bright (hyperintense)** on DWI.

### The Apparent Diffusion Coefficient (ADC) Map
To confirm that a bright signal on DWI is truly due to restricted diffusion (and not just "T2 shine-through" from tissues that are inherently very bright on standard T2 imaging), we use the Apparent Diffusion Coefficient (ADC) map. The ADC is a quantitative measure of molecular motion. 

**The Golden Rule of True Restricted Diffusion:** 
*   **DWI:** Bright (Hyperintense)
*   **ADC Map:** Dark (Hypointense)

---

## Causes of Restricted Diffusion

To crush exams and daily readouts, remember the mnemonic **ACHE** for the classic causes of restricted diffusion:

*   **A**cute Infarct (Stroke)
*   **C**ellular Tumors (Lymphoma, Medulloblastoma)
*   **H**ighly Viscous Fluid (Brain Abscess)
*   **E**pidermoid Cyst 

### 1. Acute Ischemic Infarct (Stroke)
DWI is the absolute Investigation of Choice (IOC) for detecting hyperacute, non-hemorrhagic cerebral infarcts. It is incredibly sensitive and can detect ischemic changes as early as 5 to 10 minutes after the onset of stroke. 

*   *Explanation:* During ischemia, the failure of the Na+/K+ ATP pump causes water to shift from the extracellular space into the intracellular space (cytotoxic edema). This cellular swelling physically restricts the movement of water molecules, lighting up on DWI like a lightbulb. Over time, as the tissue undergoes necrosis and cellular membranes break down, the diffusion restriction gradually reverses.

### 2. Brain Abscess vs. Necrotic Tumor
This is a classic differential diagnosis scenario. An abscess will exhibit a very specific pattern that differentiates it from a cystic or necrotic neoplasm (like a glioblastoma).

*   **Abscess:** The central cavity is filled with thick, highly viscous pus, cellular debris, and inflammatory cells, which severely restricts water motion. It will be vividly bright on DWI and dark on ADC. 
*   **Necrotic Tumor:** The necrotic center of a tumor usually contains thin, serous fluid. This allows water molecules to move freely, resulting in increased diffusion (dark on DWI, bright on ADC). 

### 3. Epidermoid Cyst vs. Arachnoid Cyst
DWI is the single best sequence to differentiate these two entities, which otherwise look nearly identical on conventional T1 and T2 imaging.

*   **Epidermoid Cyst:** Filled with flaky, desquamated keratin and cholesterol crystals that restrict water movement. It will uniquely show bright, restricted diffusion on DWI.
*   **Arachnoid Cyst:** Filled with simple Cerebrospinal Fluid (CSF). It allows completely free diffusion and will remain dark on DWI, perfectly following CSF signal on all sequences.

### 4. Highly Cellular Tumors
Tumors packed tightly with cells have very little extracellular space, leaving no room for water molecules to move around.
*   **Lymphoma:** Typically shows homogeneous restricted diffusion and solid enhancement due to hypercellularity.
*   **Medulloblastoma:** A highly cellular posterior fossa tumor in children that also restricts diffusion.

### 5. Creutzfeldt-Jakob Disease (CJD)
In patients with rapidly progressive dementia, DWI is a crucial diagnostic tool. CJD classically presents with persistent restricted diffusion in the cerebral cortex (cortical ribboning) and the basal ganglia (putamen and caudate). This restricted diffusion is considered the most sensitive imaging sign for CJD.

---

## Differentiating Pathologies on DWI and ADC

| Pathology | DWI Signal | ADC Map Signal | Explanation |
| --- | --- | --- | --- |
| **Acute Infarct** | <br><ul><li>**Bright**</li></ul> | <br><ul><li>**Dark**</li></ul> | <br><ul><li>Cytotoxic edema causes cellular swelling</li><li>Reduces extracellular space</li><li>Detected within 5-10 minutes</li></ul> |
| **Brain Abscess** | <br><ul><li>**Bright** (Central)</li></ul> | <br><ul><li>**Dark** (Central)</li></ul> | <br><ul><li>Thick, viscous, purulent material</li><li>Restricts water motion in the cavity</li><li>Rim may show "dual rim" sign on T2</li></ul> |
| **Necrotic Tumor** | <br><ul><li>**Dark** (Central)</li></ul> | <br><ul><li>**Bright** (Central)</li></ul> | <br><ul><li>Liquid necrosis is not viscous</li><li>Free diffusion of water in the cavity</li></ul> |
| **Epidermoid Cyst** | <br><ul><li>**Bright**</li></ul> | <br><ul><li>**Dark**</li></ul> | <br><ul><li>Keratin and cholesterol contents</li><li>Restricts water motion</li></ul> |
| **Arachnoid Cyst** | <br><ul><li>**Dark**</li></ul> | <br><ul><li>**Bright**</li></ul> | <br><ul><li>Contains simple CSF</li><li>Free unrestricted diffusion</li></ul> |

---

## Technical Considerations and Artifacts

### Imaging Techniques
*   **Echo Planar Imaging (EPI):** DWI is most commonly acquired using EPI techniques because it can acquire a complete image in a single shot, making it incredibly fast and useful for uncooperative or stroke patients. 
*   **Navigator Methods:** These acquire images over multiple shots to detect and correct for bulk motion. They take longer (up to 10 minutes) but provide improved spatial resolution and are less prone to ghosting artifacts.

### Common Artifacts
Because EPI sequences are extremely sensitive to magnetic field inhomogeneities, DWI is highly prone to **susceptibility artifacts**. 
*   These artifacts cause image distortion and signal loss at tissue interfaces with stark differences in magnetic susceptibility, most notably at the air-bone-soft tissue interfaces (e.g., near the paranasal sinuses and mastoid air cells).
*   Blood degradation products (like in a hematoma) will also induce signal changes on DWI due to their inherent magnetic susceptibility effects.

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
