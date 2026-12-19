---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 213
---

# Types of Porsthetic valves for heart

# Prosthetic Heart Valves

Prosthetic heart valves are artificial devices used to replace damaged or diseased native heart valves (most commonly the aortic valve and mitral valve) that are stenotic or regurgitant. They are broadly classified into two main categories: **Mechanical Valves** and **Bioprosthetic (Tissue) Valves**.

> [!warning] Diagram Alert
> Classification chart of prosthetic heart valves branching into Mechanical (Caged Ball, Tilting Disc, Bileaflet) and Biological (Xenograft, Homograft, Autograft)

---

### 1. Mechanical Heart Valves

These are manufactured from synthetic, durable materials (such as titanium or carbon). They are designed to last a lifetime but require lifelong medical management to prevent complications.

#### Types of Mechanical Valves
1.  **Caged Ball Valve (e.g., Starr-Edwards):**
    *   The earliest design. Consists of a silicone ball inside a metal cage.
    *   *Hemodynamics:* Blood flows around the ball (peripheral flow), causing higher turbulence.
2.  **Tilting Disc Valve (e.g., Medtronic-Hall, Bjork-Shiley):**
    *   A single circular disc tilts to open and close.
    *   *Hemodynamics:* Improved flow compared to caged ball but still has some stasis behind the disc.
3.  **Bileaflet Valve (e.g., St. Jude Medical):**
    *   Currently the most commonly used mechanical valve.
    *   Consists of two semicircular leaflets that open centrally.
    *   *Hemodynamics:* Provides excellent central flow profile and minimal turbulence.

#### Advantages
*   **Durability:** They are extremely durable and typically last for the patient's entire life without structural degeneration.
*   **Reliability:** Low rate of mechanical failure.

#### Disadvantages
*   **Thrombogenicity:** High risk of thrombus formation on the valve surface.
*   **Anticoagulation Requirement:** Patients require **lifelong** systemic anticoagulation, usually with [[Warfarin Sodium|warfarin]] (Vitamin K Antagonists). This introduces risks of bleeding (e.g., intracerebral hemorrhage, gastrointestinal bleed).
    *   *Target INR:* Generally 2.5–3.5 for mitral valves and 2.0–3.0 for aortic valves, depending on risk factors.
*   **Audible Click:** Some patients are disturbed by the clicking sound of the valve closing.

---

### 2. Bioprosthetic (Biological) Valves

These valves are fashioned from biological tissues. They mimic the natural anatomy of native valves, usually having three semilunar leaflets with central flow, which decreases pressure gradients and minimizes turbulence.

#### Types of Biological Valves

**A. Heterografts (Xenografts)**
*   Derived from animal tissues.
*   **Porcine Valves:** Modified pig aortic valves mounted on a stent.
*   **Bovine Pericardial Valves:** Valve leaflets fashioned from cow pericardium stitched onto a frame.
*   *Note:* These are the most commonly used bioprostheses.

**B. Homografts (Allografts)**
*   **Cadaveric valves:** Aortic or pulmonary valves harvested from human donors (cadavers).
*   Preserved and sterilized (cryopreserved).
*   *Indications:* Excellent for [[infective endocarditis]] (especially aortic root abscess) as they resist infection better than synthetic materials.

**C. Autografts**
*   **Ross Procedure:** The patient’s own pulmonary valve is moved to the aortic position (autograft). A homograft is then placed in the pulmonary position.
*   *Advantage:* The autograft can grow with the patient (ideal for children).

#### Advantages
*   **Low Thrombogenicity:** Do not require lifelong anticoagulation. Usually, [[aspirin]] alone is sufficient unless there are other indications (e.g., [[atrial fibrillation]]).
*   **Hemodynamics:** Central flow mimics normal physiology.

#### Disadvantages
*   **Structural Valve Deterioration (SVD):** The tissue calcifies and degrades over time.
*   **Limited Lifespan:** They typically last 10–15 years. Failure occurs earlier in younger patients due to higher calcium turnover.

---

### Comparison: Mechanical vs. Bioprosthetic Valves

| Feature | Mechanical Valve | Bioprosthetic (Tissue) Valve |
| :--- | :--- | :--- |
| **Durability** | Excellent (Lifetime) | Limited (10–15 years) |
| **Thrombogenicity** | High | Low |
| **Anticoagulation** | **Mandatory Lifelong** (Warfarin) | None or Short-term (3 months) |
| **Bleeding Risk** | High (due to anticoagulation) | Low |
| **Re-operation Risk** | Low | High (due to degeneration) |
| **Age Group** | Preferred for Young (<60-65 yrs) | Preferred for Elderly (>65-70 yrs) |
| **Failure Mode** | Thrombosis, Pannus | Calcification, Tear |

> [!warning] Diagram Alert
> Drawing comparing the flow dynamics. Mechanical Bileaflet valve showing two leaflets opening with central flow. Bioprosthetic valve showing three tissue leaflets mimicking natural anatomy

---

### Selection Criteria for Valve Type

The choice between a mechanical and a bioprosthetic valve involves shared decision-making, considering the following factors:

1.  **Age of Patient:**
    *   *Younger patients:* Mechanical valves are preferred to avoid re-operation.
    *   *Older patients (>65 years):* Bioprosthetic valves are preferred as their durability usually exceeds the patient's life expectancy, and they avoid anticoagulation risks.

2.  **Anticoagulation Status:**
    *   If the patient cannot take warfarin (e.g., high bleeding risk, non-compliance, occupation risks), a bioprosthetic valve is chosen.
    *   If the patient already requires warfarin (e.g., for atrial fibrillation), a mechanical valve may be reasonable.

3.  **Pregnancy:**
    *   Warfarin is teratogenic (crosses the placenta).
    *   Women of childbearing age planning pregnancy often choose **bioprosthetic valves** to avoid warfarin, despite the risk of needing re-operation later.

4.  **Specific Conditions:**
    *   **Infective Endocarditis:** Homografts are preferred for aortic root reconstruction.
    *   **Renal Failure:** Hyperparathyroidism accelerates tissue valve calcification; mechanical valves may be preferred.

---

### Mnemonic

**M**echanical = **M**andatory anticoagulation / **M**ore durable / **M**en (Young).
**B**iological = **B**reaks down (degrades) / **B**abys (pregnancy safe) / **B**etter hemodynamics / **B**leeding risk low.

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
