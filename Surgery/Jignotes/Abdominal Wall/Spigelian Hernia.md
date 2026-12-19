---
status: pending
tags: []
subject: Surgery
topic: Abdominal Wall
up: 273
---
# Spigelian Hernia

### Overview and Definition
A **Spigelian Hernia** (also known as a lateral ventral hernia) is a rare variety of abdominal wall hernia where the protrusion of a peritoneal sac occurs through a defect in the **Spigelian fascia**.

*   **Incidence:** Rare (accounts for <2% of all abdominal wall hernias).
*   **Nature:** It is often an **interparietal hernia** (or interstitial hernia), meaning the hernial sac lies between the muscle layers of the abdominal wall (usually deep to the external oblique aponeurosis and superficial to the transversus abdominis/internal oblique). This makes clinical diagnosis difficult as the swelling may not be obvious.

### Surgical Anatomy
To understand the pathology, one must understand the specific anatomical landmarks of the anterior abdominal wall.

| Anatomical Landmark | Description | Significance |
| :--- | :--- | :--- |
| **Linea Semilunaris** (Line of Spigel) | A curved line extending from the pubic tubercle to the tip of the 9th costal cartilage. | Marks the lateral border of the rectus sheath (lateral margin of rectus abdominis). |
| **Spigelian Fascia** | The aponeurosis of the transversus abdominis muscle situated between the lateral border of the rectus abdominis and the muscular fibers of the internal oblique. | This is the zone of weakness where the hernia occurs. |
| **Arcuate Line** (Fold of Douglas) | The lower limit of the posterior layer of the rectus sheath, located roughly halfway between the umbilicus and the pubic symphysis. | **Most Spigelian hernias occur at or below this level.** |

**Pathogenesis:**
Below the **arcuate line**, the posterior rectus sheath is absent. The rectus abdominis muscle is supported posteriorly only by the transversalis fascia and peritoneum. The interlacing fibers of the aponeuroses of the internal oblique and transversus abdominis are somewhat looser here, creating a potential weakness in the **Spigelian fascia**, specifically at the **Spigelian hernia belt** (a transverse strip of the fascia).

> [!warning] Diagram Alert
> Anatomy of the anterior abdominal wall showing the rectus abdominis, linea semilunaris, arcuate line, and the site of Spigelian hernia protrusion

### Etiology and Risk Factors
These hernias can be congenital or acquired.

*   **Congenital:** Weakness in the fusion of the aponeuroses.
*   **Acquired:** Associated with increased intra-abdominal pressure and weakening of the fascial layers.
    *   **Obesity** (common association)
    *   **Chronic cough** ([[Chronic Bronchitis|COPD]])
    *   **Multiple pregnancies**
    *   **Previous surgery** or laparoscopy
    *   **Rapid weight loss**
    *   **Heavy lifting/straining**

### Clinical Features
Diagnosis is often delayed because the hernia is usually small and masked by the overlying **external oblique aponeurosis**.

*   **Symptoms:**
    *   **Localised Pain:** Dull ache or sharp pain located lateral to the rectus muscle, often aggravated by standing, straining, or coughing.
    *   **Lump:** The patient may notice a lump that appears and disappears (reducible).
    *   **Gastrointestinal symptoms:** Nausea or vomiting if obstruction is present.

*   **Signs:**
    *   **Palpable Mass:** A soft, tender swelling may be felt at the lateral edge of the rectus muscle, usually below the umbilicus.
    *   **Reducibility:** May reduce when the patient lies supine.
    *   **Cough Impulse:** May be present but is often difficult to elicit due to the tight neck and overlying aponeurosis.
    *   **Point Tenderness:** Tenderness over the **Spigelian point** (junction of the linea semilunaris and the arcuate line).

### Complications
Due to the narrow fibrous neck of the defect, Spigelian hernias have a high risk of complications:
*   **Incarceration** (Irreducibility)
*   **[[Strangulation]]** (Compromised blood supply to the bowel)
*   **Bowel Obstruction** (Richter's hernia is possible—where only part of the bowel wall herniates)

### Differential Diagnosis
*   **Appendicitis** (if right-sided pain)
*   **Diverticulitis** (if left-sided pain)
*   **Rectus sheath hematoma**
*   **Abdominal wall tumor** (e.g., [[lipoma]], sarcoma)
*   **Urinary tract infection** or ureteric colic
*   **Ovarian cyst** pathology

### Investigations
Since clinical examination is often inconclusive (50% diagnostic rate), imaging is crucial.

1.  **Ultrasound Scan (USG):**
    *   Often the first-line investigation.
    *   Can demonstrate the defect in the Spigelian fascia and the hernial sac.
    *   Operator dependent.

2.  **[[Computed Tomographyscan|Computed Tomography]] (CT Scan):**
    *   **Gold Standard** for diagnosis.
    *   Highly sensitive and specific.
    *   Delineates the anatomy, size of the defect, and contents of the sac (bowel vs. omentum).
    *   Helps rule out other intra-abdominal pathology.

3.  **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI):**
    *   Useful in difficult cases or if radiation exposure is a concern.

### Management
Due to the high risk of incarceration and strangulation, **surgical repair is recommended** for all diagnosed Spigelian hernias.

#### 1. Open Repair
*   **Incision:** Transverse incision (gridiron or skin crease) made directly over the swelling.
*   **Dissection:** The **external oblique aponeurosis** is opened (as the hernia lies deep to it).
*   **Sac Management:** The sac is identified, dissected, opened, and contents are reduced (or resected if gangrenous). The sac is then ligated and excised.
*   **Defect Closure:**
    *   **Primary Suture:** For small defects, the transversus abdominis and internal oblique aponeuroses are approximated with non-absorbable sutures.
    *   **Mesh Repair:** For larger defects, a **polypropylene mesh** is placed (usually in the preperitoneal or sublay plane) to reinforce the weak fascia.

#### 2. Laparoscopic Repair
Increasingly the preferred method due to lower morbidity and faster recovery. It also allows the surgeon to inspect the contralateral side for occult hernias.

*   **Approaches:**
    *   **IPOM (Intraperitoneal Onlay Mesh):** Mesh is placed inside the peritoneal cavity covering the defect and fixed. Special composite mesh (to prevent bowel adhesion) is used.
    *   **TAPP (Transabdominal Preperitoneal):** Peritoneum is incised, mesh is placed in the preperitoneal space, and peritoneum is closed over it.
    *   **TEP (Totally Extraperitoneal):** Access is created within the layers of the abdominal wall without entering the peritoneal cavity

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
