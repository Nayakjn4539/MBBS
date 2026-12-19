---
status: pending
tags: []
subject: Surgery
topic: Vascular
up: 248
---

# Angiography-Blood vessels

# Angiography in Clinical Surgery

Angiography is a medical imaging technique used to visualize the inside, or lumen, of blood vessels and organs of the body, with particular interest in the arteries, veins, and the heart chambers. It is the gold standard for defining vascular anatomy and pathology.

## 1. Techniques of Angiography

### A. Seldinger Technique
This is the fundamental method for gaining access to blood vessels for both diagnostic and therapeutic interventions.
*   **Access Point:** Commonly the femoral artery (most common), brachial artery, or radial artery.
*   **Procedure:**
    1.  The artery is punctured with a needle.
    2.  A flexible guide wire is passed through the needle into the vessel lumen.
    3.  The needle is removed, leaving the guide wire in place.
    4.  A **Seldinger catheter** (polyethylene, 5 French/1.7 mm) is passed over the guide wire into the vessel.
    5.  Contrast medium (Water-soluble iodine dye like Sodium diatrizoate) is injected.

> [!warning] Diagram Alert
> Step-by-step illustration of the Seldinger technique showing needle puncture, guide wire insertion, needle removal, and catheter placement

### B. Types of Arteriography
| Type | Description | Indication |
| :--- | :--- | :--- |
| **Free Flush Arteriography** | Catheter tip placed in the main aorta; large bolus (30-50 ml) injected. | To visualize the entire arterial tree and main branch patterns. |
| **Selective Angiography** | Catheter tip placed into a specific artery (e.g., renal, carotid). | High-resolution imaging of a specific organ or pathology. |
| **Digital Subtraction Angiography (DSA)** | Computerized subtraction of background bone/tissue images from contrast images. | Provides dynamic arterial flow information; standard for cerebrovascular and peripheral vascular imaging. |
| **Pharmacoangiography** | Injection of drugs (e.g., [[Norepinephrine\|noradrenaline]]) along with dye. | Used in [[renal cell carcinoma]]; normal vessels constrict, but autonomous tumor vessels do not, highlighting "tumor blush". |

### C. Non-Invasive Angiography
*   **CT Angiography (CTA):** Uses a spiral CT scanner. Rapid, less invasive. Often the investigation of choice (IOC) for trauma, [[Blood Vessels|aortic aneurysm]], and pulmonary embolism.
*   **MR Angiography (MRA):** Uses magnetic resonance. Excellent for renal arteries (avoids iodinated contrast nephrotoxicity) and intracranial vessels.

---

## 2. Clinical Indications and Findings

### A. Peripheral Arterial Disease (PAD)
Angiography is crucial for planning revascularization (bypass or angioplasty).
*   **[[Atherosclerosis]]:** Shows irregular narrowing, calcification, and occlusion.
*   **[[Thromboangiitis Obliterans]] (Buerger’s Disease):**
    *   **Corkscrew appearance:** Due to dilatation of vasa vasorum.
    *   **Spider leg collaterals:** Tree-root or inverted tree appearance of collateral circulation.
    *   **Corrugated/Rippled artery:** Sign of severe vasospasm.
*   **Distal Run-off:** The amount of dye filling the main vessel distal to an obstruction. Good run-off indicates compensated ischemia and better surgical outcomes; poor run-off implies decompensation.

### B. Aneurysms
*   **Definition:** Dilatation of a localized segment of the arterial system.
*   **Findings:**
    *   Shows the patent lumen.
    *   **Limitation:** May underestimate the size of an abdominal aortic aneurysm if the sac is filled with circumferential thrombus (clot).
*   **Popliteal aneurysm:** Most common peripheral aneurysm; often bilateral.
*   **Berry aneurysm:** Saccular aneurysms in the [[Circle of Willis]], prone to rupture causing [[subarachnoid hemorrhage]].

> [!warning] Diagram Alert
> Angiographic appearance of a saccular aneurysm versus a fusiform aneurysm

### C. Tumors
Angiography helps assess vascularity and preoperative embolization.
*   **Carotid Body Tumor:**
    *   **Lyre Sign:** Widening or splaying of the internal and external carotid arteries by the tumor.
    *   **Tumor Blush:** Intense vascular staining.
*   **Renal Cell Carcinoma:** Hypervascularity, irregular pooling of contrast (laking), and arteriovenous fistulas.

### D. Trauma
*   **Neck Trauma:** Angiography is indicated for penetrating injuries in **Zone I** and **Zone III** of the neck to rule out vascular injury.
*   **Extremity Trauma:** To diagnose pseudoaneurysm, AV fistula, or transection. "Hard signs" of vascular injury mandate exploration; "soft signs" may indicate angiography.

---

## 3. Therapeutic Interventions (Interventional Radiology)

Angiography is not just diagnostic; it allows for immediate treatment via the catheter.

1.  **Angioplasty and Stenting:** Balloon dilation of stenotic segments (e.g., iliac or femoral arteries) followed by stent placement.
2.  **Embolization:**
    *   **Hemorrhage:** GI bleeding, hemobilia, or severe epistaxis (e.g., Juvenile Angiofibroma).
    *   **Tumors:** Preoperative embolization of renal cell carcinoma to reduce vascularity.
3.  **Thrombolysis:** Direct injection of agents like streptokinase or urokinase into a clot.
4.  **Endovascular Aneurysm Repair (EVAR):** Deployment of a stent-graft within an aneurysm.

---

## 4. Complications of Angiography

Though generally safe, complications can arise from the access site, catheter manipulation, or the contrast agent.

| Category | Complications |
| :--- | :--- |
| **Access Site** | [[Haematoma]] formation (most common), bleeding, pseudoaneurysm, arteriovenous fistula. |
| **Vascular** | Dissection of vessel wall, [[thrombosis]], distal embolization (e.g., blue toe syndrome due to athero-embolism). |
| **Contrast-Related** | Contrast-induced nephropathy (nephrotoxicity), anaphylaxis/hypersensitivity reactions, osmolarity discomfort (pain/heat sensation). |

**Mnemonic for Complications:** **D**-**H**-**A**-**T**
*   **D**issection
*   **H**ematoma
*   **A**llery/Anaphylaxis
*   **T**hrombosis

---

## 5. Important Anatomical Landmarks

*   **Femoral Access:** The femoral artery is accessed at the level of the femoral head.
*   **Mickey Mouse Sign:** On ultrasound, the common femoral artery (face), femoral vein (ear), and great saphenous vein (ear) form this sign. Note: Profunda femoris is *not* part of this sign.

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
