---
status: pending
tags: []
subject: Forensic Medicine
topic: Asphyxia
up: 145
---

# Hyoid Bone Fracture analysis

### Hyoid Bone Fracture Analysis in Asphyxial Deaths

The **hyoid bone** is a U-shaped bone situated at the root of the tongue, suspended by ligaments and muscles. It is of immense medicolegal significance in cases of mechanical asphyxia, particularly to differentiate between hanging, ligature strangulation, and manual strangulation (throttling).

---

### 1. Classification of Hyoid Bone Fractures

The fracture pattern depends on the direction of the force applied. This is the **most critical** aspect for reconstructing the crime.

#### A. Inward Compression Fracture (Adduction Fracture)
*   **Mechanism:** Direct lateral compression squeezes the greater horns *towards* each other.
*   **Causation:** Highly characteristic of **Throttling** (Manual Strangulation). The assailant's fingers/thumb compress the throat.
*   **Bone Displacement:** The distal fragment of the greater horn is displaced **inwards**.
*   **Periosteum Tear:** The periosteum is torn on the **outer side** of the bone.
*   **Check:** If the body of the bone is held, the distal fragment can be easily bent inwards but limited outwards.

#### B. Anteroposterior Compression Fracture (Abduction Fracture)
*   **Mechanism:** The hyoid bone is forced directly backwards against the vertebral column. This increases the divergence of the greater horns, forcing them to spread out.
*   **Causation:** Commonly seen in **[[Hanging]]** or occasionally in ligature strangulation.
*   **Bone Displacement:** The distal fragment is displaced **outwards**.
*   **Periosteum Tear:** The periosteum is torn on the **inner side** of the fracture.

#### C. Avulsion Fracture (Traction Fracture)
*   **Mechanism:** Due to violent lateral or downward movement of the thyroid cartilage or muscular overactivity. No direct impact on the bone.
*   **Causation:** Struggle, sudden neck movements, or during the mechanics of hanging/strangulation where muscles pull excessively on the bone.

> **Mnemonic for Periosteum Tear:**
> **T-I-P**: **T**hrottling causes **I**nward fracture, periosteum torn on **P**eriphery (Outer side).
> **H-O-I**: **H**anging causes **O**utward fracture, periosteum torn on **I**nside.

---

### 2. Predisposing Factors for Fracture

*   **Age:** This is the most important factor.
    *   **Young (<40 years):** Fracture is **rare** because the bone is cartilaginous, elastic, and mobile. The joints between the body and greater cornua are not fused.
    *   **Elderly (>40 years):** Fracture is **common** (30-50% in throttling) because the bone undergoes ossification and ankylosis (fusion), making it rigid and brittle.
*   **Type of Violence:**
    *   **Throttling:** Highest incidence of fracture due to direct, focused squeeze.
    *   **Hanging:** Fracture occurs in only 15–20% of cases. It is more likely if the knot is low, the drop is long, or the ligature is hard.

---

### 3. Autopsy Examination and Dissection Technique

To avoid **artefacts**, a specific dissection protocol must be followed:

1.  **Bloodless Field:** Dissect the neck **last** (after cranial, thoracic, and abdominal cavities are emptied). This drains the blood and prevents false bruising.
2.  **Incision:** Make a V-shaped incision or reflect the skin from the midline incision up to the mandible.
3.  **In-Situ Inspection:** Palpate the hyoid bone *before* removal. Look for haemorrhage in the surrounding muscles (sternocleidomastoid, strap muscles).
4.  **Removal:** Carefully dissect the hyoid bone along with the thyroid cartilage. Do not use toothed forceps near the bone to avoid creating artificial crushing marks.
5.  **Verification:**
    *   Check for mobility of the greater horns.
    *   Look for **extravasation of blood** (haematoma) at the fracture site. This is the gold standard for proving **antemortem injury**.
    *   Histopathology may be required if gross haemorrhage is not obvious.

> [!warning] Diagram Alert
> Drawing showing the Hyoid bone anatomy and the mechanism of Inward vs Outward displacement of fragments

---

### 4. Differential Diagnosis (Pitfalls)

*   **Anatomical Variations:** Incomplete ossification or non-union of the greater cornua with the body can mimic a fracture. *Differentiation:* True fractures show jagged edges and haemorrhage; anatomical gaps show smooth, corticated margins.
*   **Triticeous Cartilages:** Small nodules in the lateral thyrohyoid ligament can be mistaken for detached bone fragments.
*   **Iatrogenic/Postmortem Artifacts:** Rough handling during autopsy (e.g., tight gripping of the neck to remove tongue/organs) can snap the hyoid. *Differentiation:* Postmortem fractures lack vital reaction (haemorrhage/oedema).

---

### 5. Medicolegal Significance

| Feature | Hanging | Throttling (Manual Strangulation) | Ligature Strangulation |
| :--- | :--- | :--- | :--- |
| **Incidence of Fracture** | Less Common (15-20%) | **Very Common** (30-50%) | Variable (Uncommon) |
| **Type of Fracture** | **Outward** (Abduction) | **Inward** (Adduction) | Usually Inward |
| **Mechanism** | A-P Compression against spine | Lateral Squeezing | Direct Compression |
| **Location** | Usually at the junction of inner 2/3 and outer 1/3 of greater horn | Variable, often unilateral | Variable |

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
