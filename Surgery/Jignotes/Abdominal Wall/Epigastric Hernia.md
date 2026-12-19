---
status: pending
tags: []
subject: Surgery
topic: Abdominal Wall
up: 272
---
# Epigastric Hernia

An epigastric hernia occurs through the linea alba anywhere between the xiphoid process and the umbilicus. It is a protrusion of extraperitoneal fat or a small piece of omentum through a defect in the decussating fibers of the linea alba.

### Surgical Anatomy and Pathophysiology

*   **Site of Defect:** The linea alba is formed by the fusion of the aponeuroses of the abdominal muscles. In the epigastrium, the decussating fibers (criss-crossing) can leave small gaps.
*   **Mechanism:** Small blood vessels and nerves pierce the linea alba to reach the skin. These piercing points create potential weak spots.
*   **Contents:**
    *   **Fatty Hernia of the Linea Alba:** Initially, only extraperitoneal fat protrudes through the defect. This is not a true hernia as it lacks a peritoneal sac.
    *   **True Hernia:** As the fat protrusion enlarges, it drags a funnel of peritoneum with it, forming a sac. This sac may contain omentum or rarely, small intestine.
*   **Incarceration:** The defect is usually small and rigid. The protruding fat becomes swollen and incarcerated, causing severe local pain due to ischemia of the fat.

> [!warning] Diagram Alert
> anatomy of linea alba showing decussation of fibers and protrusion of extraperitoneal fat through a vascular foramen

### Clinical Features

**Epidemiology**
*   More common in men (manual workers) than women.
*   Age group: Usually young adults (20–40 years).
*   Risk factors: Obesity, chronic cough, heavy lifting.

**Symptoms**
*   **Asymptomatic:** Many are discovered incidentally.
*   **Pain:** The most common symptom. It is localized to the epigastrium.
    *   Pain may be aggravated by coughing, straining, or eating.
    *   **Mimicry:** Pain can simulate [[peptic ulcer disease]] (PUD), gallbladder disease, or [[Acute Pancreatitis|pancreatitis]].
*   **Nausea and Vomiting:** Occasional, reflex-induced by traction on the falciform ligament or peritoneum.

**Physical Signs**
*   **Inspection:** A small, smooth swelling in the midline of the epigastrium. It may be difficult to see in obese patients.
*   **Palpation:**
    *   **Tenderness:** The lump is often exquisitely tender (due to strangulated fat).
    *   **Consistency:** Soft or firm (doughy if omentum; firm if incarcerated fat).
    *   **Reducibility:** Often irreducible due to the narrow neck of the defect.
    *   **Impulse on Cough:** May be absent if the defect is plugged tight with fat.
    *   **Palpable Defect:** Once reduced (if possible), a small, sharp-edged ring or defect in the linea alba can be felt.

### Differential Diagnosis

| Condition | Differentiating Features |
| :--- | :--- |
| **[[Lipoma]]** | Soft, lobulated, mobile, in subcutaneous plane (not deep to fascia), no cough impulse. |
| **Paraumbilical Hernia** | Defect is around the umbilicus, not strictly in the linea alba above it. |
| **Diastasis Recti (Divarication)** | Generalized separation of rectus abdominis muscles; becomes prominent on raising head; no distinct ring defect; usually painless. |
| **[[Peptic Ulcer Disease\|Peptic Ulcer]]** | Pain is periodic, relieved by antacids/food. Endoscopy is diagnostic. *Note: An epigastric hernia can coexist with a peptic ulcer.* |
| **Sebaceous Cyst** | Punctum present, skin attached to swelling. |

### Classification

**European Hernia Society Classification for Primary Ventral Hernias:**
*   **Epigastric:** Midline hernia located between the xiphoid process and 3 cm above the umbilicus.
*   **Umbilical:** Hernia located from 3 cm above to 3 cm below the umbilicus.

### Investigations

*   **Clinical Examination:** Usually sufficient for diagnosis.
*   **Ultrasound Abdomen (USG):**
    *   Confirms the defect in the linea alba.
    *   Differentiates from lipoma.
    *   Identifies contents (fat vs bowel).
*   **CT Scan Abdomen:** Used in obese patients or to rule out intra-abdominal pathology if symptoms are disproportionate to the hernia size.

### Management

Treatment is almost always surgical because these hernias rarely resolve spontaneously and cause significant pain/discomfort.

**Indications for Surgery:**
1.  Pain/Symptoms.
2.  Risk of strangulation (low for bowel, high for fat necrosis).
3.  Cosmesis.

**Surgical Techniques**

1.  **Simple Suture Repair (Herniorrhaphy):**
    *   Suitable for small defects (< 1 cm).
    *   Incision: Transverse or vertical midline.
    *   The protruding extraperitoneal fat is dissected. If necrotic, it is excised; if viable, it is reduced.
    *   The defect in the linea alba is closed with non-absorbable interrupted sutures (e.g., Polypropylene/Prolene).
    *   **Crucial Step:** The surgeon must palpate the linea alba proximally and distally to look for **multiple defects** (Swiss-cheese appearance). Failure to close missed defects leads to recurrence.

2.  **Mesh Repair (Hernioplasty):**
    *   Indicated for defects > 2 cm, recurrent hernias, or multiple defects.
    *   **Open:** Mesh is placed in the preperitoneal or retromuscular (sublay) plane.
    *   **Laparoscopic:** Intraperitoneal Onlay Mesh (IPOM) is used for larger defects or obese patients.

> [!warning] Diagram Alert
> cross section of abdominal wall showing mesh placement in retro-rectus position vs onlay position

### Complications

*   **Incarceration/Strangulation:** Usually of the fat, causing fat necrosis.
*   **Recurrence:** Common if multiple small defects are missed during the primary repair.
*   **Post-operative Pain:** Due to nerve entrapment during suture placement.

---
**Mnemonic for Complications of Hernia:**
**S** - Strangulation
**O** - Obstruction
**I** - Incarceration
**L** - Loss of domain (rare in small epigastric hernias)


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
