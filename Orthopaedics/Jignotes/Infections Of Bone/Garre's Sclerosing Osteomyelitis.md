---
status: Done
tags: []
subject: Orthopaedics
topic: Infections Of Bone
up: 111
---
# Garre's Sclerosing Osteomyelitis
**Garre’s Sclerosing Osteomyelitis** is a specific, rare form of [[chronic osteomyelitis]] characterized by intense proliferation of bone (sclerosis) rather than destruction. It is distinct because it is essentially **non-suppurative** (does not produce pus) and typically involves the **diaphysis** of long bones.

---
### Etiology and Pathogenesis
This condition represents a variation in the host-pathogen interaction where the host resistance is high, and the organism virulence is low.
*   **Causative Organisms:** Usually caused by low-grade **[[Staphylococcus aureus]]** or **anaerobic bacteria**.
*   **Pathophysiology:**
    *   The infection is low-grade and persistent.
    *   Instead of causing tissue necrosis and pus formation (suppuration), the infection stimulates the **periosteum** and the underlying bone.
    *   This irritation leads to exuberant **subperiosteal new bone formation**.
    *   The result is a diffuse thickening and sclerosis of the bone (Sclerosing Osteitis).

### Clinical Features
*   **Age:** Predominantly affects **children** and **young adults**.
*   **Site:** Involves the **diaphysis** (shaft) of long bones.
    *   Most common: **Tibia** and **Femur**.
*   **Symptoms:**
    *   **Onset:** May begin with acute local pain and mild pyrexia (fever), which often subsides.
    *   **Chronic Phase:** The patient presents with a deep, boring, intermittent pain (often worse at night) and a bony swelling.
    *   **Systemic Symptoms:** Usually absent or mild (low-grade fever) in the chronic phase.
*   **Signs:**
    *   **Fusiform bony enlargement:** A hard, spindle-shaped swelling of the limb.
    *   **Tenderness:** Present on deep palpation over the bone.
    *   **No Discharging Sinus:** Unlike classical chronic osteomyelitis, there is typically **no draining sinus**, no abscess, and no visible pus.
    *   Local temperature may be slightly raised.

### Diagnostic Investigation
#### 1. Laboratory Investigations
*   **ESR (Erythrocyte Sedimentation Rate):** Usually raised.
*   **WBC Count:** May be normal or slightly elevated.
#### 2. Radiology (X-Ray)
*   **Fusiform thickening:** Generalized expansion of the bone shaft.
*   **Sclerosis:** Diffuse increase in bone density (cortical hyperostosis).
*   **Medullary Canal:** The medullary cavity may be narrowed or obliterated by the sclerotic bone.
*   **Absence of Sequestrum:** Typically, no dead bone (sequestrum) or bone cavities are visible on plain X-ray.

> [!warning] Diagram Alert
> X-ray showing the shaft of the tibia with fusiform thickening of the cortex and increased density (whiteness) obliterating the medullary canal.
![X ray of Garre's Sclerosing Osteomyelitis](https://prod-images-static.radiopaedia.org/images/67819686/d27fb535ca433e4d2a2f6c1b1a86af271aa59d613f834e0897441c7a3d8bdcf3.png)
#### 3. Biopsy (Confirmatory)
*   **Essential:** To differentiate from bone tumors.
*   **Histopathology:** Shows chronic inflammatory cells, fibrosis, and reactive bone formation. Cultures may be negative or show low-virulence organisms.

---

### Differential Diagnosis

Because Garre's osteomyelitis presents as a painful, hard bony lump without pus, it mimics several bone tumors. It is crucial to differentiate it from:

| Condition | Differentiating Features |
| :--- | :--- |
| **[[Osteoid Osteoma]]** | Nidus visible on CT; dramatic pain relief with Aspirin. |
| **[[Ewing's Sarcoma]]** | "Onion-peel" periosteal reaction; large soft tissue component; constitutional symptoms. |
| **[[Osteosarcoma]]** | Sun-burst appearance; Codman's triangle; rapid growth; destructive lesions. |
| **Eosinophilic Granuloma** | Lytic lesions (punched out); vertebral flattening (vertebra plana). |

---
### Treatment
The management is often difficult and guarded due to the sclerotic nature of the bone which prevents antibiotic penetration.
#### 1. Conservative Management (First Line)
*   **Antibiotics:** A prolonged course of broad-spectrum antibiotics (based on sensitivity if culture is positive).
*   **Rest and Analgesics:** To control pain and inflammation.
#### 2. Surgical Management
Surgery is indicated if pain is intractable or diagnosis is in doubt.
*   **Fenestration / Guttering:** Making holes (fenestration) or cutting a trough (gutter) in the sclerotic cortex.
    *   *Purpose:* To decompress the medullary canal, which relieves tension and pain.
    *   *Biopsy:* Allows for tissue sampling to rule out malignancy.
*   **Antibiotics:** Continued post-operatively.

### Clinical Implications
> **Warning:** Never assume a sclerotic bony swelling is just an infection without ruling out malignancy. In an adolescent with a painful, swollen tibial shaft, **Ewing's Sarcoma** is a critical differential diagnosis that must be excluded via imaging (MRI) and biopsy before treating for Garre's osteomyelitis.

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
